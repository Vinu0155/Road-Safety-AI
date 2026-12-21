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


# ------------------------------------------------ road on the home board ---
ROAD = """
<style>
.rs-road{position:absolute;right:2%;top:0;width:52%;height:100%;pointer-events:none}
.rs-dash{stroke-dasharray:34 30;animation:rs-drive .9s linear infinite}
@keyframes rs-drive{to{stroke-dashoffset:-64}}
@media (max-width:1100px){.rs-road{display:none}}
@media (prefers-reduced-motion:reduce){.rs-dash{animation:none}}
</style>
<script>
(function(){
  var el = document.querySelector("h1");
  while (el && el !== document.body &&
         getComputedStyle(el).backgroundColor === "rgba(0, 0, 0, 0)") el = el.parentElement;
  if (!el || el === document.body) return;
  if (getComputedStyle(el).position === "static") el.style.position = "relative";
  el.insertAdjacentHTML("beforeend",
    '<svg class="rs-road" viewBox="0 49 500 471" preserveAspectRatio="xMidYMax meet" aria-hidden="true">' +
    '<path d="M460 48L444 49L429 50L413 51L398 52L384 53L369 55L355 57L341 59L327 61L314 63L301 66L288 69L276 72L264 75L253 78L242 82L231 86L221 90L211 94L202 99L193 103L185 108L177 114L169 120L163 126L156 133L151 140L146 148L142 157L139 166L137 176L136 186L137 197L139 207L142 218L146 228L151 239L158 249L165 259L173 268L181 277L187 285L193 293L199 301L205 309L210 317L214 324L219 332L222 339L226 346L229 353L231 360L233 366L235 372L236 378L237 384L237 389L237 395L237 399L236 404L235 408L234 413L232 417L230 421L228 425L226 429L223 433L220 437L217 442L213 446L209 451L205 456L200 462L195 468L189 474L182 481L175 487L167 495L158 502L148 511L312 649L320 636L329 621L338 607L346 593L353 579L359 565L365 551L370 537L374 523L378 509L381 495L383 481L384 468L385 454L385 441L384 428L383 415L381 402L378 390L374 378L370 367L365 356L360 345L354 335L348 326L342 316L335 307L328 299L320 291L313 282L305 275L297 267L289 260L280 252L272 245L263 238L254 231L245 225L236 218L227 212L219 206L213 202L208 197L204 193L200 189L197 186L195 183L193 179L192 176L191 173L190 169L190 165L191 161L192 156L195 151L198 146L202 141L206 135L212 129L218 124L225 119L233 113L241 108L251 103L260 98L271 93L281 89L293 84L305 80L317 76L330 73L343 69L356 66L370 63L385 61L399 58L414 56L429 54L444 53L460 52Z" fill="#231f20"/>' +
    '<path d="M460 48L444 49L429 50L413 51L398 52L384 53L369 55L355 57L341 59L327 61L314 63L301 66L288 69L276 72L264 75L253 78L242 82L231 86L221 90L211 94L202 99L193 103L185 108L177 114L169 120L163 126L156 133L151 140L146 148L142 157L139 166L137 176L136 186L137 197L139 207L142 218L146 228L151 239L158 249L165 259L173 268L181 277L187 285L193 293L199 301L205 309L210 317L214 324L219 332L222 339L226 346L229 353L231 360L233 366L235 372L236 378L237 384L237 389L237 395L237 399L236 404L235 408L234 413L232 417L230 421L228 425L226 429L223 433L220 437L217 442L213 446L209 451L205 456L200 462L195 468L189 474L182 481L175 487L167 495L158 502L148 511 M460 52L444 53L429 54L414 56L399 58L385 61L370 63L356 66L343 69L330 73L317 76L305 80L293 84L281 89L271 93L260 98L251 103L241 108L233 113L225 119L218 124L212 129L206 135L202 141L198 146L195 151L192 156L191 161L190 165L190 169L191 173L192 176L193 179L195 183L197 186L200 189L204 193L208 197L213 202L219 206L227 212L236 218L245 225L254 231L263 238L272 245L280 252L289 260L297 267L305 275L313 282L320 291L328 299L335 307L342 316L348 326L354 335L360 345L365 356L370 367L374 378L378 390L381 402L383 415L384 428L385 441L385 454L384 468L383 481L381 495L378 509L374 523L370 537L365 551L359 565L353 579L346 593L338 607L329 621L320 636L312 649" fill="none" stroke="#fff" stroke-width="3"/>' +
    '<path class="rs-dash" d="M460 50C250 60 90 140 200 240C310 340 360 430 230 580" fill="none" stroke="#f4c000" stroke-width="8"/>' +
    '<g class="rs-car"><animateMotion dur="9s" begin="-0s" repeatCount="indefinite" rotate="auto" path="M189.1 545.5L198.9 535.5L207.5 526.3L215.5 517.3L222.8 508.7L229.5 500.2L235.7 492.1L241.2 484.2L246.2 476.6L250.6 469.1L254.6 462.0L258.0 455.0L261.0 448.2L263.5 441.6L265.7 435.2L267.4 428.8L268.8 422.5L269.7 416.3L270.4 410.1L270.6 403.9L270.5 397.7L270.0 391.3L269.1 384.9L267.9 378.4L266.2 371.8L264.1 365.1L261.6 358.3L258.7 351.4L255.4 344.4L251.7 337.3L247.6 330.1L243.1 322.8L238.2 315.5L233.0 308.1L227.3 300.6L221.4 293.1L215.1 285.5L208.5 277.8L201.5 270.1L194.3 262.3L186.6 254.2L178.8 245.7L171.7 237.0L165.6 228.2L160.5 219.4L156.4 210.6L153.4 201.9L151.4 193.1L150.5 184.5L150.6 176.1L151.7 167.9L153.9 160.0L156.9 152.5L160.7 145.4L165.3 138.6L170.6 132.3L176.5 126.2L183.0 120.5L190.1 115.1L197.7 109.9L205.9 104.9L214.6 100.1L223.9 95.6L233.6 91.3L243.8 87.2L254.5 83.2L265.7 79.5L277.3 76.0L289.3 72.7L301.7 69.5L314.5 66.6L327.7 63.9L341.2 61.4L355.1 59.1L369.3 57.0L383.8 55.1L398.5 53.5L413.5 52.0L428.8 50.8L444.3 49.8L459.9 49.0"/><g><animateTransform attributeName="transform" type="scale" values="1.02;0.94;0.89;0.80;0.70;0.60;0.53;0.46;0.40;0.36;0.31;0.25;0.19;0.15;0.12;0.08;0.06;0.04;0.03;0.02;0.02" dur="9s" begin="-0s" repeatCount="indefinite"/><rect x="-44" y="-26" width="88" height="52" rx="16" fill="#d7352a"/><rect x="-20" y="-20" width="44" height="40" rx="9" fill="#cfe8ff"/><rect x="-10" y="-20" width="24" height="40" fill="#d7352a"/><path d="M41 -17v8M41 9v8" stroke="#fff6b0" stroke-width="5"/><path d="M-42 -17v8M-42 9v8" stroke="#ff3b30" stroke-width="5"/></g></g><g class="rs-car"><animateMotion dur="9s" begin="-4.5s" repeatCount="indefinite" rotate="auto" path="M189.1 545.5L198.9 535.5L207.5 526.3L215.5 517.3L222.8 508.7L229.5 500.2L235.7 492.1L241.2 484.2L246.2 476.6L250.6 469.1L254.6 462.0L258.0 455.0L261.0 448.2L263.5 441.6L265.7 435.2L267.4 428.8L268.8 422.5L269.7 416.3L270.4 410.1L270.6 403.9L270.5 397.7L270.0 391.3L269.1 384.9L267.9 378.4L266.2 371.8L264.1 365.1L261.6 358.3L258.7 351.4L255.4 344.4L251.7 337.3L247.6 330.1L243.1 322.8L238.2 315.5L233.0 308.1L227.3 300.6L221.4 293.1L215.1 285.5L208.5 277.8L201.5 270.1L194.3 262.3L186.6 254.2L178.8 245.7L171.7 237.0L165.6 228.2L160.5 219.4L156.4 210.6L153.4 201.9L151.4 193.1L150.5 184.5L150.6 176.1L151.7 167.9L153.9 160.0L156.9 152.5L160.7 145.4L165.3 138.6L170.6 132.3L176.5 126.2L183.0 120.5L190.1 115.1L197.7 109.9L205.9 104.9L214.6 100.1L223.9 95.6L233.6 91.3L243.8 87.2L254.5 83.2L265.7 79.5L277.3 76.0L289.3 72.7L301.7 69.5L314.5 66.6L327.7 63.9L341.2 61.4L355.1 59.1L369.3 57.0L383.8 55.1L398.5 53.5L413.5 52.0L428.8 50.8L444.3 49.8L459.9 49.0"/><g><animateTransform attributeName="transform" type="scale" values="1.02;0.94;0.89;0.80;0.70;0.60;0.53;0.46;0.40;0.36;0.31;0.25;0.19;0.15;0.12;0.08;0.06;0.04;0.03;0.02;0.02" dur="9s" begin="-4.5s" repeatCount="indefinite"/><rect x="-44" y="-26" width="88" height="52" rx="16" fill="#2a6fd6"/><rect x="-20" y="-20" width="44" height="40" rx="9" fill="#cfe8ff"/><rect x="-10" y="-20" width="24" height="40" fill="#2a6fd6"/><path d="M41 -17v8M41 9v8" stroke="#fff6b0" stroke-width="5"/><path d="M-42 -17v8M-42 9v8" stroke="#ff3b30" stroke-width="5"/></g></g><g class="rs-car"><animateMotion dur="11s" begin="-2s" repeatCount="indefinite" rotate="auto" path="M460.1 51.0L444.4 52.0L429.0 53.2L413.8 54.8L398.9 56.6L384.3 58.7L369.9 61.1L355.9 63.7L342.3 66.6L329.0 69.7L316.1 73.1L303.6 76.6L291.6 80.4L280.0 84.4L268.9 88.6L258.4 93.0L248.3 97.6L238.9 102.4L230.0 107.3L221.7 112.4L214.1 117.6L207.1 122.9L200.9 128.4L195.4 133.8L190.6 139.4L186.5 144.9L183.3 150.3L180.8 155.7L179.0 161.0L178.0 166.2L177.6 171.2L177.9 176.2L178.8 181.1L180.4 186.1L182.6 191.2L185.5 196.4L189.3 201.9L193.8 207.5L199.3 213.3L205.8 219.4L213.4 225.8L221.9 232.7L230.5 239.8L238.9 246.9L247.1 254.1L255.0 261.3L262.8 268.5L270.2 275.8L277.5 283.2L284.4 290.7L291.1 298.3L297.6 306.1L303.7 314.0L309.5 322.1L315.0 330.3L320.1 338.8L324.8 347.5L329.2 356.5L333.1 365.7L336.6 375.1L339.5 384.8L341.9 394.8L343.8 405.0L345.1 415.5L345.8 426.1L345.9 436.9L345.3 447.9L344.1 459.1L342.3 470.4L339.8 481.8L336.7 493.3L332.9 505.0L328.5 516.7L323.5 528.6L317.9 540.5L311.6 552.6L304.6 564.8L297.0 577.1L288.8 589.6L280.0 602.2L270.9 614.5"/><g><animateTransform attributeName="transform" type="scale" values="0.02;0.03;0.04;0.06;0.08;0.11;0.14;0.19;0.28;0.36;0.41;0.47;0.53;0.60;0.67;0.73;0.80;0.86;0.93;0.98;1.02" dur="11s" begin="-2s" repeatCount="indefinite"/><rect x="-44" y="-26" width="88" height="52" rx="16" fill="#f4c000"/><rect x="-20" y="-20" width="44" height="40" rx="9" fill="#cfe8ff"/><rect x="-10" y="-20" width="24" height="40" fill="#f4c000"/><path d="M41 -17v8M41 9v8" stroke="#fff6b0" stroke-width="5"/><path d="M-42 -17v8M-42 9v8" stroke="#ff3b30" stroke-width="5"/></g></g><g class="rs-car"><animateMotion dur="11s" begin="-7.5s" repeatCount="indefinite" rotate="auto" path="M460.1 51.0L444.4 52.0L429.0 53.2L413.8 54.8L398.9 56.6L384.3 58.7L369.9 61.1L355.9 63.7L342.3 66.6L329.0 69.7L316.1 73.1L303.6 76.6L291.6 80.4L280.0 84.4L268.9 88.6L258.4 93.0L248.3 97.6L238.9 102.4L230.0 107.3L221.7 112.4L214.1 117.6L207.1 122.9L200.9 128.4L195.4 133.8L190.6 139.4L186.5 144.9L183.3 150.3L180.8 155.7L179.0 161.0L178.0 166.2L177.6 171.2L177.9 176.2L178.8 181.1L180.4 186.1L182.6 191.2L185.5 196.4L189.3 201.9L193.8 207.5L199.3 213.3L205.8 219.4L213.4 225.8L221.9 232.7L230.5 239.8L238.9 246.9L247.1 254.1L255.0 261.3L262.8 268.5L270.2 275.8L277.5 283.2L284.4 290.7L291.1 298.3L297.6 306.1L303.7 314.0L309.5 322.1L315.0 330.3L320.1 338.8L324.8 347.5L329.2 356.5L333.1 365.7L336.6 375.1L339.5 384.8L341.9 394.8L343.8 405.0L345.1 415.5L345.8 426.1L345.9 436.9L345.3 447.9L344.1 459.1L342.3 470.4L339.8 481.8L336.7 493.3L332.9 505.0L328.5 516.7L323.5 528.6L317.9 540.5L311.6 552.6L304.6 564.8L297.0 577.1L288.8 589.6L280.0 602.2L270.9 614.5"/><g><animateTransform attributeName="transform" type="scale" values="0.02;0.03;0.04;0.06;0.08;0.11;0.14;0.19;0.28;0.36;0.41;0.47;0.53;0.60;0.67;0.73;0.80;0.86;0.93;0.98;1.02" dur="11s" begin="-7.5s" repeatCount="indefinite"/><rect x="-44" y="-26" width="88" height="52" rx="16" fill="#e8ecef"/><rect x="-20" y="-20" width="44" height="40" rx="9" fill="#cfe8ff"/><rect x="-10" y="-20" width="24" height="40" fill="#e8ecef"/><path d="M41 -17v8M41 9v8" stroke="#fff6b0" stroke-width="5"/><path d="M-42 -17v8M-42 9v8" stroke="#ff3b30" stroke-width="5"/></g></g>' +
    '</svg>');
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) el.querySelector(".rs-road").pauseAnimations();
})();
</script>
"""


@app.after_request
def add_road(resp):
    if request.path == "/" and resp.status_code == 200 and resp.mimetype == "text/html":
        html = resp.get_data(as_text=True)
        resp.set_data(html.replace("</body>", ROAD + "</body>"))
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
    host, port = "127.0.0.1", 5050  #8080,8000,8888,3000,9000,5050,7000  
    D.cleanup_uploads()
    D.start_tf_check()  # checks TensorFlow in the background
    print("\nRoad Safety website running at http://%s:%d\n" % (host, port))
    threading.Timer(1.2, lambda: webbrowser.open("http://%s:%d" % (host, port))).start()
    app.run(host=host, port=port, threaded=True, debug=False)