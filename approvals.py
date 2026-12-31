import sqlite3, sys

def connect(path="opspilot.db"):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS proposals (
        id INTEGER PRIMARY KEY, action TEXT, invoice_id INTEGER,
        reason TEXT, status TEXT DEFAULT 'pending')""")
    # one approved refund per invoice, enforced by the database
    db.execute("""CREATE UNIQUE INDEX IF NOT EXISTS one_refund ON proposals(invoice_id)
        WHERE action = 'refund' AND status = 'approved'""")
    return db

def save(db, p):
    with db:
        cur = db.execute("INSERT INTO proposals (action, invoice_id, reason) VALUES (?,?,?)",
                         (p["action"], p["invoice_id"], p["reason"]))
    return cur.lastrowid

def decide(db, proposal_id, approve):
    status = "approved" if approve else "rejected"
    try:
        with db:
            cur = db.execute("UPDATE proposals SET status = ? WHERE id = ? AND status = 'pending'",
                             (status, proposal_id))
    except sqlite3.IntegrityError:
        return "This invoice has already been refunded."
    return status if cur.rowcount else "Not found or already decided."

if __name__ == "__main__":
    db = connect()
    for row in db.execute("SELECT * FROM proposals WHERE status = 'pending'").fetchall():
        print(row)
        answer = input("Approve? (y/n, Enter to skip): ").strip().lower()
        if answer in ("y", "n"):
            print(decide(db, row[0], answer == "y"))