Abnormal Behavior Detection for Road Safety - project website

A Flask website (backend) that presents the whole project report and runs the
detection models on uploaded video (live demo).

Folder layout (put your own files next to app.py):
  app.py             website + API
  detectors.py       model loading, detection, alerts
  db.py              SQLite history of detection runs (data/history.db)
  content.py         ALL website text (edit here to change wording or people)
  templates/         HTML pages
  static/            CSS, JavaScript, images from the report
  abnormalevent.h5   accident model
  Model2.h5          crowd model
  model.h5           speed breaker model
  detect_sign.py     traffic sign detector (opens its own window)
  mail.py            optional, crowd mail alert

Run (Windows): double-click setup_and_run.bat   (first time installs everything)
Run (manual) : pip install -r requirements.txt
               python app.py
Open         : http://127.0.0.1:5000   (opens by itself)

Pages: /  /project  /design  /modules  /demo  /testing  /team

Accident SMS (optional, keep keys out of the code):
  setx FAST2SMS_KEY "your_key"
  setx FAST2SMS_NUMBER "your_number"
  (then open a new terminal)

Use Python 3.8 to 3.12. TensorFlow does not support newer versions.
If something fails, check error_log.txt in this folder.
