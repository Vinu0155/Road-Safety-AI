# -*- coding: utf-8 -*-
"""
Backend logic for the Road Safety Monitoring System.

Modules
    accident  -> abnormalevent.h5   (video, Keras model)
    crowd     -> Model2.h5          (video, Keras model)
    speed     -> model.h5           (video, Keras model)
    traffic   -> detect_sign.py     (runs as its own desktop window)

No web code lives here; app.py exposes these functions as an HTTP API.
"""

import os
import sys
import time
import uuid
import threading
import traceback
import subprocess
import importlib.util

import cv2
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE, "uploads")
LOG_FILE = os.path.join(BASE, "error_log.txt")
ALERT_COOLDOWN_SEC = 30
STREAM_MAX_WIDTH = 960

os.makedirs(UPLOAD_DIR, exist_ok=True)


# ----------------------------------------------------------- utilities -----
def log_error(text):
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write("[%s]\n%s\n\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), text))
    except Exception:
        pass


def has_module(name):
    try:
        return importlib.util.find_spec(name) is not None
    except Exception:
        return False


def last_line(text):
    lines = [l for l in (text or "").strip().splitlines() if l.strip()]
    return lines[-1] if lines else ""


def cleanup_uploads(max_age_hours=24):
    """Delete old uploaded videos."""
    cutoff = time.time() - max_age_hours * 3600
    for name in os.listdir(UPLOAD_DIR):
        path = os.path.join(UPLOAD_DIR, name)
        try:
            if os.path.isfile(path) and os.path.getmtime(path) < cutoff:
                os.remove(path)
        except Exception:
            pass


# ------------------------------------------------------------- alerts ------
_last_alert = {}


def _cooldown_ok(key):
    now = time.time()
    if now - _last_alert.get(key, 0) >= ALERT_COOLDOWN_SEC:
        _last_alert[key] = now
        return True
    return False


def alert_accident():
    """SMS through Fast2SMS. Keys come from environment variables only."""
    if not _cooldown_ok("accident"):
        return
    key = os.environ.get("FAST2SMS_KEY")
    number = os.environ.get("FAST2SMS_NUMBER")
    if not key or not number:
        print("[alert] SMS is not configured (set FAST2SMS_KEY / FAST2SMS_NUMBER).")
        return

    def _send():
        try:
            import requests
            requests.get(
                "https://www.fast2sms.com/dev/bulk",
                params={"authorization": key, "sender_id": "SMSINI",
                        "message": "Accident detected", "language": "english",
                        "route": "p", "numbers": number},
                timeout=10,
            )
        except Exception:
            log_error("SMS send failed:\n" + traceback.format_exc())

    threading.Thread(target=_send, daemon=True).start()


def alert_crowd():
    if not _cooldown_ok("crowd"):
        return
    mail_script = os.path.join(BASE, "mail.py")
    if not os.path.exists(mail_script):
        print("[alert] mail.py not found, skipping mail.")
        return
    try:
        subprocess.Popen([sys.executable, mail_script], cwd=BASE)
    except Exception:
        log_error("mail.py launch failed:\n" + traceback.format_exc())


def alert_none():
    pass


# ----------------------------------------------------- detection rules ------
def rule_second_class(p):
    """Accident: detected when class 1 score >= 0.5."""
    return (p[1] if len(p) > 1 else p[0]) >= 0.5


def rule_first_low(p):
    """Crowd / Speed breaker: detected when class 0 score < 0.5."""
    return p[0] < 0.5


def score_second_class(p):
    return float(p[1] if len(p) > 1 else p[0])


def score_first_low(p):
    return float(1.0 - p[0])


MODULES = {
    "accident": {
        "id": "accident", "title": "Accident detection",
        "description": "Finds accidents and abnormal events in road video and sends an SMS alert.",
        "kind": "model", "model": "abnormalevent.h5",
        "rule": rule_second_class, "score": score_second_class,
        "positive": "Accident detected", "negative": "No accident detected",
        "alert": alert_accident,
    },
    "crowd": {
        "id": "crowd", "title": "Crowd detection",
        "description": "Spots crowds and abnormal gatherings and sends a mail alert.",
        "kind": "model", "model": "Model2.h5",
        "rule": rule_first_low, "score": score_first_low,
        "positive": "Crowd detected", "negative": "Normal activity",
        "alert": alert_crowd,
    },
    "speed": {
        "id": "speed", "title": "Speed breaker detection",
        "description": "Identifies speed breakers on the road ahead.",
        "kind": "model", "model": "model.h5",
        "rule": rule_first_low, "score": score_first_low,
        "positive": "Speed breaker detected", "negative": "No speed breaker",
        "alert": alert_none,
    },
    "traffic": {
        "id": "traffic", "title": "Traffic sign detection",
        "description": "Recognizes traffic signs. Opens in its own window.",
        "kind": "script", "script": "detect_sign.py",
    },
}


def required_file(mod):
    return mod["model"] if mod["kind"] == "model" else mod["script"]


def missing_for(mod):
    missing = []
    if not os.path.exists(os.path.join(BASE, required_file(mod))):
        missing.append(required_file(mod))
    return missing


def module_public(mod):
    miss = missing_for(mod)
    return {
        "id": mod["id"], "title": mod["title"], "description": mod["description"],
        "kind": mod["kind"], "file": required_file(mod),
        "ready": not miss, "missing": miss,
    }


# ------------------------------------------------------- TensorFlow health -
_tf = {"state": "checking", "version": None, "error": None, "hint": None}


def _tf_check():
    try:
        import tensorflow as tf  # noqa
        _tf.update(state="ok", version=tf.__version__, error=None, hint=None)
    except Exception:
        tb = traceback.format_exc()
        log_error("TensorFlow import failed:\n" + tb)
        # Fall back to standalone keras if it can load models.
        try:
            import keras  # noqa
            _tf.update(state="ok", version="keras " + keras.__version__, error=None, hint=None)
            return
        except Exception:
            pass
        msg = last_line(tb)
        hint = ("Use Python 3.9 to 3.12 (64-bit), install the Microsoft Visual C++ "
                "Redistributable (x64), restart the PC, then run: pip install tensorflow")
        _tf.update(state="error", error=msg, hint=hint)


def start_tf_check():
    threading.Thread(target=_tf_check, daemon=True).start()


def health():
    return {
        "python": sys.version.split()[0],
        "opencv": cv2.__version__,
        "tensorflow": dict(_tf),
    }


def tf_state():
    return dict(_tf)


# -------------------------------------------------------------- models -----
_models = {}
_model_lock = threading.Lock()
_predict_lock = threading.Lock()


def load_model_cached(path):
    with _model_lock:
        if path not in _models:
            try:
                from tensorflow.keras.models import load_model
            except Exception:
                from keras.models import load_model
            _models[path] = load_model(path, compile=False)
        return _models[path]


def model_input_spec(model):
    shp = model.input_shape
    if isinstance(shp, list):
        shp = shp[0]
    try:
        return int(shp[1]), int(shp[2]), int(shp[3])
    except Exception:
        return 64, 64, 1


def preprocess(frame, model):
    h, w, c = model_input_spec(model)
    img = cv2.resize(frame, (w, h), interpolation=cv2.INTER_CUBIC)
    if c == 1:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return np.asarray(img.reshape(1, h, w, c).astype("float32") / 255.0)


def predict(model, x):
    with _predict_lock:
        try:
            out = model(x, training=False)
        except Exception:
            out = model.predict(x, verbose=0)
        return np.asarray(out).reshape(-1)


# ---------------------------------------------------------------- jobs -----
JOBS = {}
FINAL_STATES = ("finished", "stopped", "error")
JOB_DONE_HOOKS = []  # functions called with the Job when it ends (used for history)


class Job:
    def __init__(self, module_id, video_path, original_name):
        self.id = uuid.uuid4().hex[:12]
        self.module_id = module_id
        self.video_path = video_path
        self.original_name = original_name
        self.state = "queued"   # queued, loading, running, finished, stopped, error
        self.stop = False
        self.frame = 0
        self.total = 0
        self.fps = 25.0
        self.hits = 0
        self.label = ""
        self.positive = False
        self.score = 0.0
        self.error = None
        self.events = []
        self.last_jpeg = None
        self.created = time.time()
        self.finished = None

    def to_dict(self):
        return {
            "id": self.id, "module": self.module_id, "file": self.original_name,
            "state": self.state, "frame": self.frame, "total": self.total,
            "hits": self.hits, "label": self.label, "positive": self.positive,
            "score": round(self.score, 3), "error": self.error,
            "events": self.events[-100:],
        }


def create_job(module_id, video_path, original_name):
    job = Job(module_id, video_path, original_name)
    JOBS[job.id] = job
    # keep memory small
    if len(JOBS) > 30:
        for jid in sorted(JOBS, key=lambda k: JOBS[k].created)[:10]:
            if JOBS[jid].state in FINAL_STATES:
                JOBS.pop(jid, None)
    return job


def stream_job(job):
    """Generator that yields an MJPEG stream of annotated frames."""
    mod = MODULES[job.module_id]
    cap = None
    try:
        job.state = "loading"
        model = load_model_cached(os.path.join(BASE, mod["model"]))

        cap = cv2.VideoCapture(job.video_path)
        if not cap.isOpened():
            raise RuntimeError("Could not open the video file. Try an .mp4 file.")
        fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
        job.fps = fps if 1 < fps <= 120 else 25.0
        job.total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        frame_time = 1.0 / job.fps

        job.state = "running"
        was_positive = False
        while not job.stop:
            t0 = time.time()
            ok, frame = cap.read()
            if not ok:
                job.state = "finished"
                break
            job.frame += 1

            p = predict(model, preprocess(frame, model))
            positive = bool(mod["rule"](p))
            score = mod["score"](p)
            job.positive, job.score = positive, score
            job.label = mod["positive"] if positive else mod["negative"]

            if positive:
                job.hits += 1
                mod["alert"]()
                if not was_positive:  # new detection starts
                    job.events.append({
                        "frame": job.frame,
                        "time": round(job.frame / job.fps, 1),
                        "label": mod["positive"],
                        "score": round(score, 3),
                    })
            was_positive = positive

            # annotate and stream
            h, w = frame.shape[:2]
            if w > STREAM_MAX_WIDTH:
                s = STREAM_MAX_WIDTH / float(w)
                frame = cv2.resize(frame, (STREAM_MAX_WIDTH, int(h * s)))
            color = (0, 0, 255) if positive else (0, 200, 0)
            fs = max(0.45, min(0.9, frame.shape[1] / 1000.0))  # text scales with video size
            th = 2 if fs >= 0.6 else 1
            y1, y2 = int(34 * fs), int(34 * fs) + int(32 * fs)
            cv2.putText(frame, "Frame: %d" % job.frame, (8, y1),
                        cv2.FONT_HERSHEY_SIMPLEX, fs, color, th, cv2.LINE_AA)
            cv2.putText(frame, "Label: %s" % job.label, (8, y2),
                        cv2.FONT_HERSHEY_SIMPLEX, fs, color, th, cv2.LINE_AA)
            if positive:
                cv2.rectangle(frame, (1, 1), (frame.shape[1] - 2, frame.shape[0] - 2), color,
                              4 if fs >= 0.6 else 2)

            ok, buf = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
            if not ok:
                continue
            data = buf.tobytes()
            job.last_jpeg = data
            yield (b"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: "
                   + str(len(data)).encode() + b"\r\n\r\n" + data + b"\r\n")

            wait = frame_time - (time.time() - t0)
            if wait > 0:
                time.sleep(wait)

        if job.stop and job.state == "running":
            job.state = "stopped"
    except GeneratorExit:
        if job.state in ("loading", "running"):
            job.state = "stopped"
        raise
    except Exception:
        tb = traceback.format_exc()
        log_error("%s job failed:\n%s" % (mod["title"], tb))
        job.state = "error"
        job.error = last_line(tb)
    finally:
        if cap is not None:
            cap.release()
        if job.state in ("loading", "running"):
            job.state = "stopped"
        job.finished = time.time()
        for hook in JOB_DONE_HOOKS:
            try:
                hook(job)
            except Exception:
                log_error("Job hook failed:\n" + traceback.format_exc())


# ------------------------------------------------------ traffic (script) ---
_traffic = {"proc": None, "err_file": None, "started": None}


def traffic_start():
    mod = MODULES["traffic"]
    path = os.path.join(BASE, mod["script"])
    if not os.path.exists(path):
        raise FileNotFoundError("%s was not found in the project folder." % mod["script"])
    proc = _traffic["proc"]
    if proc is not None and proc.poll() is None:
        return
    err_path = os.path.join(BASE, "traffic_stderr.txt")
    err_f = open(err_path, "w", encoding="utf-8")
    _traffic.update(
        proc=subprocess.Popen([sys.executable, path], cwd=BASE, stderr=err_f),
        err_file=err_f, started=time.time(),
    )


def traffic_stop():
    proc = _traffic["proc"]
    if proc is not None and proc.poll() is None:
        proc.terminate()


def traffic_status():
    proc = _traffic["proc"]
    if proc is None:
        return {"state": "idle", "error": None}
    code = proc.poll()
    if code is None:
        return {"state": "running", "error": None}
    err = None
    try:
        _traffic["err_file"].close()
    except Exception:
        pass
    if code != 0:
        try:
            with open(os.path.join(BASE, "traffic_stderr.txt"), encoding="utf-8",
                      errors="ignore") as f:
                err = last_line(f.read()) or "The detector exited with code %s." % code
        except Exception:
            err = "The detector exited with code %s." % code
        return {"state": "error", "error": err}
    return {"state": "closed", "error": None}
