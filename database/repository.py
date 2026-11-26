from __future__ import annotations

import json
import sqlite3
from dataclasses import asdict

from astrology.models import BirthDetails, Chart, Settings
from . import db


class Repository:
    def __init__(self, path):
        self.conn: sqlite3.Connection = db.connect(path)

    # ---- profiles -----------------------------------------------------------
    def save_profile(self, b: BirthDetails) -> int:
        row = self.conn.execute(
            "SELECT id FROM profiles WHERE name=? AND dob=? AND tob=? AND place=?",
            (b.name, b.date, b.time, b.place)).fetchone()
        if row:
            return row["id"]
        cur = self.conn.execute(
            "INSERT INTO profiles (name,dob,tob,place,lat,lon,tz,time_accuracy,gender) VALUES (?,?,?,?,?,?,?,?,?)",
            (b.name, b.date, b.time, b.place, b.lat, b.lon, b.tz, b.time_accuracy, b.gender))
        self.conn.commit()
        return cur.lastrowid

    def list_profiles(self) -> list[tuple[int, BirthDetails]]:
        rows = self.conn.execute("SELECT * FROM profiles ORDER BY created_at DESC, id DESC").fetchall()
        return [(r["id"], self._row_to_birth(r)) for r in rows]

    def get_profile(self, pid: int) -> BirthDetails | None:
        r = self.conn.execute("SELECT * FROM profiles WHERE id=?", (pid,)).fetchone()
        return self._row_to_birth(r) if r else None

    def delete_profile(self, pid: int) -> None:
        self.conn.execute("DELETE FROM notes WHERE profile_id=?", (pid,))
        self.conn.execute("DELETE FROM charts WHERE profile_id=?", (pid,))
        self.conn.execute("DELETE FROM profiles WHERE id=?", (pid,))
        self.conn.commit()

    def delete_all(self) -> None:
        self.conn.execute("DELETE FROM notes")
        self.conn.execute("DELETE FROM charts")
        self.conn.execute("DELETE FROM profiles")
        self.conn.commit()

    @staticmethod
    def _row_to_birth(r) -> BirthDetails:
        return BirthDetails(r["name"], r["dob"], r["tob"], r["place"], r["lat"], r["lon"], r["tz"],
                            r["time_accuracy"], r["gender"])

    # ---- chart cache (saves API credits, enables offline history) -----------
    def cache_chart(self, pid: int, key: str, chart: Chart) -> None:
        self.conn.execute("INSERT OR REPLACE INTO charts (profile_id,cache_key,json) VALUES (?,?,?)",
                          (pid, key, json.dumps(chart.to_dict())))
        self.conn.commit()

    def cached_chart(self, pid: int, key: str) -> Chart | None:
        r = self.conn.execute("SELECT json FROM charts WHERE profile_id=? AND cache_key=?", (pid, key)).fetchone()
        return Chart.from_dict(json.loads(r["json"])) if r else None

    # ---- notes (persisted per profile; session-only when there is no profile) -----------
    _session_notes: list = []

    def add_note(self, profile_id, payload: dict) -> int:
        if profile_id is None:
            self._session_notes.append({"id": len(self._session_notes) + 1, "payload": payload})
            return len(self._session_notes)
        cur = self.conn.execute("INSERT INTO notes (profile_id, payload) VALUES (?, ?)", (profile_id, json.dumps(payload, ensure_ascii=False)))
        self.conn.commit()
        return cur.lastrowid

    def list_notes(self, profile_id) -> list[dict]:
        if profile_id is None:
            return list(self._session_notes)
        rows = self.conn.execute("SELECT id, created_at, payload FROM notes WHERE profile_id=? ORDER BY id", (profile_id,)).fetchall()
        return [{"id": r["id"], "created_at": r["created_at"], "payload": json.loads(r["payload"])} for r in rows]

    def delete_note(self, profile_id, note_id: int) -> None:
        if profile_id is None:
            self._session_notes[:] = [n for n in self._session_notes if n["id"] != note_id]
            return
        self.conn.execute("DELETE FROM notes WHERE id=? AND profile_id=?", (note_id, profile_id))
        self.conn.commit()

    def clear_notes(self, profile_id) -> None:
        if profile_id is None:
            self._session_notes.clear()
            return
        self.conn.execute("DELETE FROM notes WHERE profile_id=?", (profile_id,))
        self.conn.commit()

    # ---- settings -----------------------------------------------------------
    def get_setting(self, key: str, default=None):
        r = self.conn.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return r["value"] if r else default

    def set_setting(self, key: str, value: str) -> None:
        self.conn.execute("INSERT OR REPLACE INTO settings (key,value) VALUES (?,?)", (key, value))
        self.conn.commit()

    def load_settings(self, defaults: dict) -> Settings:
        s = Settings(**defaults)
        for k in asdict(s):
            v = self.get_setting(k)
            if v is not None:
                setattr(s, k, v)
        return s

    def save_settings(self, s: Settings) -> None:
        for k, v in asdict(s).items():
            self.set_setting(k, v)
