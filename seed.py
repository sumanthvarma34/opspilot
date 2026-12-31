import sqlite3

db = sqlite3.connect("opspilot.db")
db.executescript("""
DROP TABLE IF EXISTS invoices;
CREATE TABLE invoices (id INTEGER PRIMARY KEY, customer TEXT,
                       plan TEXT, amount INTEGER, paid_on TEXT);
INSERT INTO invoices VALUES
 (1, 'ravi@example.com', 'monthly', 999,  '2026-12-01'),
 (2, 'ravi@example.com', 'monthly', 999,  '2026-12-01'),
 (3, 'meena@example.com','annual',  9999, '2026-12-25'),
 (4, 'john@example.com', 'annual',  9999, '2026-11-01'),
 (5, 'priya@example.com','monthly', 999,  '2026-12-01');
""")
db.commit()
print(db.execute("SELECT * FROM invoices").fetchall())