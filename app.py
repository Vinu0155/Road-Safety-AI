# -*- coding: utf-8 -*-
"""
Abnormal Behavior Detection for Road Safety - website and backend (Flask).

Run:   python app.py
Open:  http://127.0.0.1:5000

Pages (server-rendered from content.py)
    /            Home
    /project     Introduction, objectives, literature survey, requirements
    /design      Architecture, algorithms, diagrams, tools
    /modules     The four detection modules and their results
    /demo        Live detection (upload a video, watch the stream)
    /testing     Project plan, risk management, testing
    /team        Team, guide, conclusion, future scope, references

API
    GET  /api/health               Python / OpenCV / TensorFlow status
    GET  /api/modules              The 4 modules and whether their files exist
    POST /api/jobs                 Upload a video (form: module, video) -> job
    GET  /api/jobs/<id>            Live status, counts and detection events
    GET  /api/jobs/<id>/stream     Annotated video as an MJPEG stream
    GET  /api/jobs/<id>/frame.jpg  Last annotated frame
    POST /api/jobs/<id>/stop       Stop a running job
    POST /api/traffic/start|stop   Launch / close detect_sign.py
    GET  /api/traffic/status       Running / closed / error
    GET  /api/history              Recent finished runs (SQLite)
    GET  /api/stats                Totals across all runs
"""

import os
import threading
import webbrowser

from flask import (Flask, Response, jsonify, render_template, request)

import content as C
import db
import detectors as D

BASE = os.path.dirname(os.path.abspath(__file__))
ALLOWED_EXT = (".mp4", ".avi", ".mkv", ".mov", ".m4v", ".webm")

app = Flask(__name__, static_folder=os.path.join(BASE, "static"),
            template_folder=os.path.join(BASE, "templates"))
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024 * 1024  # 1 GB upload limit
app.config["TEMPLATES_AUTO_RELOAD"] = True

db.init()
D.JOB_DONE_HOOKS.append(db.record)


def err(message, code=400):
    return jsonify({"error": message}), code


# ------------------------------------------------------------- templates ---
@app.context_processor
def inject_globals():
    return {"site": C.SITE, "nav": C.NAV, "current": request.path}


@app.after_request
def add_headers(resp):
    resp.headers.setdefault("X-Content-Type-Options", "nosniff")
    resp.headers.setdefault("Referrer-Policy", "same-origin")
    if request.path.startswith("/api/"):
        resp.headers["Cache-Control"] = "no-store"
    return resp


# ----------------------------------------------------------------- pages ---
@app.get("/")
def home():
    return render_template("home.html", c=C, page="home")


@app.get("/project")
def project():
    return render_template("project.html", c=C, page="project")


@app.get("/design")
def design():
    return render_template("design.html", c=C, page="design")


@app.get("/modules")
def modules():
    return render_template("modules.html", c=C, page="modules")


@app.get("/demo")
def demo():
    return render_template("demo.html", c=C, page="demo")


@app.get("/testing")
def testing():
    passed_cnn = sum(1 for _, ok in C.TESTS_CNN if ok)
    passed_yolo = sum(1 for _, ok in C.TESTS_YOLO if ok)
    return render_template("testing.html", c=C, page="testing",
                           passed_cnn=passed_cnn, passed_yolo=passed_yolo)


@app.get("/team")
def team():
    return render_template("team.html", c=C, page="team")


@app.errorhandler(404)
def not_found(e):
    if request.path.startswith("/api/"):
        return err("Not found.", 404)
    return render_template("notfound.html", c=C, page="404"), 404


@app.errorhandler(413)
def too_large(_):
    return err("The video is too large. The limit is 1 GB.", 413)


@app.errorhandler(500)
def server_error(_):
    if request.path.startswith("/api/"):
        return err("Something went wrong on the server. See error_log.txt.", 500)
    return "Something went wrong on the server. See error_log.txt.", 500


# ------------------------------------------------------------------- API ---
@app.get("/api/health")
def api_health():
    return jsonify(D.health())


@app.get("/api/modules")
def api_modules():
    return jsonify([D.module_public(m) for m in D.MODULES.values()])


@app.post("/api/jobs")
def api_create_job():
    module_id = request.form.get("module", "")
    mod = D.MODULES.get(module_id)
    if mod is None or mod["kind"] != "model":
        return err("Unknown module.")

    miss = D.missing_for(mod)
    if miss:
        return err("Missing file: %s. Put it in the project folder." % ", ".join(miss))

    tf = D.tf_state()
    if tf["state"] == "error":
        return err("TensorFlow is not working: %s" % tf["error"])

    video = request.files.get("video")
    if video is None or not video.filename:
        return err("Choose a video file first.")
    ext = os.path.splitext(video.filename)[1].lower()
    if ext not in ALLOWED_EXT:
        return err("Unsupported file type. Use %s." % ", ".join(ALLOWED_EXT))

    path = os.path.join(D.UPLOAD_DIR, "%s%s" % (os.urandom(8).hex(), ext))
    video.save(path)
    job = D.create_job(module_id, path, video.filename)
    return jsonify(job.to_dict())


@app.get("/api/jobs/<job_id>")
def api_job(job_id):
    job = D.JOBS.get(job_id)
    if job is None:
        return err("Job not found.", 404)
    return jsonify(job.to_dict())


@app.get("/api/jobs/<job_id>/stream")
def api_stream(job_id):
    job = D.JOBS.get(job_id)
    if job is None:
        return err("Job not found.", 404)
    if job.state != "queued":
        return err("This job has already been started.", 409)
    resp = Response(D.stream_job(job), mimetype="multipart/x-mixed-replace; boundary=frame")
    resp.headers["X-Accel-Buffering"] = "no"
    return resp


@app.get("/api/jobs/<job_id>/frame.jpg")
def api_frame(job_id):
    job = D.JOBS.get(job_id)
    if job is None or job.last_jpeg is None:
        return err("No frame yet.", 404)
    return Response(job.last_jpeg, mimetype="image/jpeg")


@app.post("/api/jobs/<job_id>/stop")
def api_stop(job_id):
    job = D.JOBS.get(job_id)
    if job is None:
        return err("Job not found.", 404)
    job.stop = True
    return jsonify(job.to_dict())


@app.post("/api/traffic/start")
def api_traffic_start():
    try:
        D.traffic_start()
    except FileNotFoundError as e:
        return err(str(e))
    except Exception as e:
        D.log_error("Traffic start failed: %r" % e)
        return err("Could not start the detector. See error_log.txt.")
    return jsonify(D.traffic_status())


@app.post("/api/traffic/stop")
def api_traffic_stop():
    D.traffic_stop()
    return jsonify(D.traffic_status())


@app.get("/api/traffic/status")
def api_traffic_status():
    return jsonify(D.traffic_status())


@app.get("/api/history")
def api_history():
    return jsonify(db.recent(12))


@app.get("/api/stats")
def api_stats():
    return jsonify(db.stats())


# ------------------------------------------------------------------ main ---
if __name__ == "__main__":
    host, port = "127.0.0.1", 8080
    D.cleanup_uploads()
    D.start_tf_check()  # checks TensorFlow in the background
    print("\nRoad Safety website running at http://%s:%d\n" % (host, port))
    threading.Timer(1.2, lambda: webbrowser.open("http://%s:%d" % (host, port))).start()
    app.run(host=host, port=port, threaded=True, debug=False)
