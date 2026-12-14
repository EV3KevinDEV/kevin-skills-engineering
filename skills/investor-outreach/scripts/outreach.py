"""Private outreach ledger. No network access, email transport or scheduling."""
import argparse
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from datetime import datetime, timezone


SCHEMA = """
CREATE TABLE contacts (
    firm TEXT PRIMARY KEY, email TEXT UNIQUE NOT NULL, source TEXT NOT NULL, checked TEXT,
    state TEXT NOT NULL DEFAULT 'ready', first_id TEXT, follow_id TEXT, due TEXT
);
CREATE TABLE blocked (
    firm TEXT NOT NULL, email TEXT NOT NULL, reason TEXT NOT NULL,
    PRIMARY KEY(firm, email)
);
CREATE TABLE receipts (id TEXT PRIMARY KEY);
"""


def field(item, key):
    value = item.get(key)
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError(f"Expected nonempty single-line {key}")
    return value.strip()


def identity(item):
    firm = field(item, "firm").lower()
    address = field(item, "email").lower()
    if not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+", firm):
        raise ValueError("Use the canonical firm domain")
    if not re.fullmatch(r"[a-z0-9_+%.-]+@[a-z0-9.-]+\.[a-z]{2,}", address):
        raise ValueError("Expected one simple business email address")
    return firm, address


def apply(db, action, item, today):
    if not isinstance(item, dict):
        raise ValueError("Each row must be an object")
    pair = identity(item)
    match = "firm = ? OR email = ?"
    if action == "stop":
        reason = field(item, "reason")
        db.execute("INSERT OR REPLACE INTO blocked VALUES (?, ?, ?)", (*pair, reason))
        db.execute(f"UPDATE contacts SET state='stopped', due=NULL WHERE {match}", pair)
        return
    if db.execute(f"SELECT 1 FROM blocked WHERE {match}", pair).fetchone():
        raise ValueError("Firm or email is suppressed")
    row = db.execute("SELECT * FROM contacts WHERE firm=? AND email=?", pair).fetchone()
    if action == "add":
        source = field(item, "source")
        if row:
            return
        checked = item.get("checked")
        if checked is not None:
            if not isinstance(checked, str) or datetime.strptime(checked, "%Y-%m-%d").date().isoformat() != checked or checked > today:
                raise ValueError("Use the actual source verification date in YYYY-MM-DD format")
        db.execute("INSERT INTO contacts(firm,email,source,checked) VALUES(?,?,?,?)",
                   (*pair, source, checked))
        return
    if not row:
        raise ValueError("No exact registered firm and email pair")
    state = row["state"]
    due = row["due"]
    if action == "reserve":
        if state == "ready":
            target = "pending"
        elif state == "sent" and due and due <= today:
            target = "follow_pending"
        else:
            raise ValueError("Unresolved send, stopped, complete or no follow-up due")
        db.execute("UPDATE contacts SET state=? WHERE firm=?", (target, pair[0]))
    elif action == "confirm":
        if state not in ("pending", "follow_pending"):
            raise ValueError("Expected an outstanding reservation")
        message = field(item, "message_id")
        db.execute("INSERT INTO receipts VALUES (?)", (message,))
        if state == "pending":
            due = item.get("due")
            if due is not None:
                if not isinstance(due, str) or datetime.strptime(due, "%Y-%m-%d").date().isoformat() != due or due <= today:
                    raise ValueError("Choose a future UTC date in YYYY-MM-DD format or omit due")
            db.execute("UPDATE contacts SET state='sent', first_id=?, due=? WHERE firm=?",
                       (message, due, pair[0]))
        else:
            if item.get("due") is not None:
                raise ValueError("One follow-up maximum")
            db.execute("UPDATE contacts SET state='complete', follow_id=?, due=NULL WHERE firm=?",
                       (message, pair[0]))


def run(path, action, items, today):
    path = path.expanduser().absolute()
    if action == "init":
        # Exclusive creation avoids resetting a prior ledger by accident.
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        os.close(fd)
    db = sqlite3.connect(path.as_uri() + "?mode=rw", uri=True)
    db.row_factory = sqlite3.Row
    try:
        if action == "init":
            db.executescript("BEGIN IMMEDIATE;\n" + SCHEMA + "COMMIT;")
            return {"created": True}
        if action == "blocked":
            return [dict(r) for r in db.execute("SELECT * FROM blocked ORDER BY firm, email")]
        if action in ("list", "due"):
            query = "SELECT * FROM contacts"
            params = ()
            if action == "due":
                query += " WHERE state='sent' AND due<=?"
                params = (today,)
            return [dict(r) for r in db.execute(query + " ORDER BY firm", params)]
        if action not in ("add", "stop", "reserve", "confirm"):
            raise ValueError("Unknown operation")
        if not isinstance(items, list) or not items:
            raise ValueError("Expected a nonempty JSON array")
        if action in ("reserve", "confirm") and len(items) != 1:
            raise ValueError("Process each send individually")
        with db:
            db.execute("BEGIN IMMEDIATE")
            for item in items:
                apply(db, action, item, today)
        return {"action": action, "processed": len(items)}
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("action", choices=["init", "add", "list", "reserve", "confirm", "stop", "blocked", "due"])
    parser.add_argument("input", type=Path, nargs="?", help="JSON array file, or read stdin")
    args = parser.parse_args()
    try:
        items = None
        if args.action not in ("list", "blocked", "due", "init"):
            raw = args.input.read_bytes() if args.input else sys.stdin.buffer.read()
            items = json.loads(raw.decode("utf-8-sig"))
        elif args.input:
            parser.error("Unexpected input file")
        print(json.dumps(run(args.database, args.action, items,
                             datetime.now(timezone.utc).date().isoformat()), indent=2))
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
