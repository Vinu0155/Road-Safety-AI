# -*- coding: utf-8 -*-
"""
Small SQLite layer. Every finished detection run from the Live demo page is
stored here, so the site can show a run history and totals.
(The report names MySQL; SQLite keeps this project zero-setup.)
"""

import os
import sqlite3
import threading
import time

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "data")
DB_PATH = os.path.join(DATA_DIR, "history.db")
_lock = threading.Lock()


def _connect():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init():
    os.makedirs(DATA_DIR, exist_ok=True)
    with _lock, _connect() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS detections (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   job_id TEXT NOT NULL,
                   module TEXT NOT NULL,
                   filename TEXT,
                   state TEXT NOT NULL,
                   frames INTEGER NOT NULL DEFAULT 0,
                   flagged INTEGER NOT NULL DEFAULT 0,
                   events INTEGER NOT NULL DEFAULT 0,
                   seconds REAL NOT NULL DEFAULT 0,
                   created_at TEXT NOT NULL
               )"""
        )


def record(job):
    """Save one finished job (called from detectors via a hook)."""
    if job.frame <= 0 and job.state != "error":
        return
    seconds = (job.finished or time.time()) - job.created
    with _lock, _connect() as conn:
        conn.execute(
            "INSERT INTO detections (job_id, module, filename, state, frames, flagged, events, seconds, created_at)"
            " VALUES (?,?,?,?,?,?,?,?,?)",
            (job.id, job.module_id, job.original_name, job.state, job.frame, job.hits,
             len(job.events), round(seconds, 1), time.strftime("%Y-%m-%d %H:%M:%S")),
        )


def recent(limit=12):
    with _lock, _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM detections ORDER BY id DESC LIMIT ?", (int(limit),)
        ).fetchall()
    return [dict(r) for r in rows]


def stats():
    with _lock, _connect() as conn:
        total = conn.execute(
            "SELECT COUNT(*) AS runs, COALESCE(SUM(frames),0) AS frames,"
            " COALESCE(SUM(flagged),0) AS flagged, COALESCE(SUM(events),0) AS events FROM detections"
        ).fetchone()
        per = conn.execute(
            "SELECT module, COUNT(*) AS runs, COALESCE(SUM(events),0) AS events"
            " FROM detections GROUP BY module"
        ).fetchall()
    return {
        "runs": total["runs"], "frames": total["frames"],
        "flagged": total["flagged"], "events": total["events"],
        "modules": {r["module"]: {"runs": r["runs"], "events": r["events"]} for r in per},
    }


def clear():
    with _lock, _connect() as conn:
        conn.execute("DELETE FROM detections")
