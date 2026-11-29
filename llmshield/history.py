import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path


def connect():
    path = Path(os.getenv("LLMSHIELD_DB", str(Path.home()/".llmshield/history.sqlite3")))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS scans(id TEXT PRIMARY KEY, report TEXT NOT NULL)")
    return db


def save(report):
    with closing(connect()) as db, db:
        db.execute("INSERT INTO scans VALUES (?,?)", (report["id"], json.dumps(report)))
    return report


def recent():
    with closing(connect()) as db:
        return [json.loads(row[0]) for row in db.execute("SELECT report FROM scans ORDER BY rowid DESC LIMIT 50")]


def get(scan_id):
    with closing(connect()) as db:
        row = db.execute("SELECT report FROM scans WHERE id=?", (scan_id,)).fetchone()
        return json.loads(row[0]) if row else None
