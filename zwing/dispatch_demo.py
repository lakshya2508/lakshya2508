"""Independent SQLite model of two ride-booking rules. Run with Python 3.9+."""
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier


def book(db, rider, token):
    with db:
        db.execute(
            "INSERT INTO rides(rider, token) VALUES (?, ?) "
            "ON CONFLICT(rider, token) DO NOTHING", (rider, token)
        )
        return db.execute(
            "SELECT id FROM rides WHERE rider=? AND token=?", (rider, token)
        ).fetchone()[0]


def race(path, ride):
    start = Barrier(2, timeout=5)

    def claim(driver):
        with closing(sqlite3.connect(path)) as db:
            start.wait()
            with db:
                changed = db.execute(
                    "UPDATE rides SET driver=? WHERE id=? AND driver IS NULL",
                    (driver, ride),
                ).rowcount
            return driver if changed else None

    with ThreadPoolExecutor(max_workers=2) as pool:
        return [name for name in pool.map(claim, ("A", "B")) if name]


def run(path, rounds=100):
    with closing(sqlite3.connect(path)) as db:
        db.execute("""CREATE TABLE rides (
            id INTEGER PRIMARY KEY, rider TEXT NOT NULL, token TEXT NOT NULL,
            driver TEXT, UNIQUE(rider, token))""")
        for i in range(rounds):
            token = str(i)
            ride = book(db, "rider-1", token)
            if book(db, "rider-1", token) != ride or book(db, "rider-2", token) == ride:
                raise AssertionError("Retry or rider isolation failed")
            winners = race(path, ride)
            saved = db.execute("SELECT driver FROM rides WHERE id=?", (ride,)).fetchone()
            if winners != [saved[0]] or saved[0] is None:
                raise AssertionError((i, winners, saved))
        if db.execute("SELECT COUNT(*) FROM rides").fetchone()[0] != 2 * rounds:
            raise AssertionError("Unexpected booking count")
    print(f"PASS {rounds} rounds of retries, rider isolation and single assignment")


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        run(Path(folder) / "rides.db")
