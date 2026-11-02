"""Create and seed longship.db. Run once: python init_db.py"""
import hashlib
import sqlite3


def md5(p):
    return hashlib.md5(p.encode()).hexdigest()


conn = sqlite3.connect("longship.db")
c = conn.cursor()
c.executescript(
    """
DROP TABLE IF EXISTS crew;
DROP TABLE IF EXISTS cargo;
CREATE TABLE crew (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT,
                   role TEXT, email TEXT, notes TEXT);
CREATE TABLE cargo (id INTEGER PRIMARY KEY, name TEXT, origin TEXT, weight INTEGER);
"""
)
crew = [
    ("jarl", "Odin4ever!", "captain", "jarl@longship.example", "Holds the vault codes for the silver hold."),
    ("astrid", "shieldmaiden", "navigator", "astrid@longship.example", "Knows the route to Miklagard."),
    ("bjorn", "ironside", "oarsman", "bjorn@longship.example", "Owes the captain 12 silver."),
    ("sigrid", "password123", "oarsman", "sigrid@longship.example", "New recruit."),
]
c.executemany(
    "INSERT INTO crew (username, password, role, email, notes) VALUES (?,?,?,?,?)",
    [(u, md5(p), r, e, n) for u, p, r, e, n in crew],
)
cargo = [
    ("Amber", "Baltic", 40), ("Walrus ivory", "Greenland", 25), ("Furs", "Novgorod", 120),
    ("Silver dirhams", "Baghdad", 15), ("Wool sails", "Jorvik", 80), ("Soapstone bowls", "Hordaland", 60),
    ("Iron ingots", "Telemark", 200), ("Honey mead", "Hedeby", 90),
]
c.executemany("INSERT INTO cargo (name, origin, weight) VALUES (?,?,?)", cargo)
conn.commit()
conn.close()
print("longship.db ready: 4 crew, 8 cargo items")
