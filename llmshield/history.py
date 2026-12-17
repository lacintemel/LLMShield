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


PAGE_SIZE = 50


def history_page(before=None):
    query = "SELECT report FROM scans"
    params = []
    with closing(connect()) as db:
        if before is not None:
            cursor = db.execute("SELECT rowid FROM scans WHERE id=?", (before,)).fetchone()
            if cursor is None:
                raise ValueError("Unknown history cursor.")
            query += " WHERE rowid < ?"
            params.append(cursor[0])
        rows = db.execute(query + " ORDER BY rowid DESC LIMIT ?", (*params, PAGE_SIZE + 1)).fetchall()
    return [json.loads(row[0]) for row in rows[:PAGE_SIZE]], len(rows) > PAGE_SIZE


def recent(before=None):
    return history_page(before)[0]


def get(scan_id):
    with closing(connect()) as db:
        row = db.execute("SELECT report FROM scans WHERE id=?", (scan_id,)).fetchone()
        return json.loads(row[0]) if row else None
