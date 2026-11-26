# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

"""SQLite experiment for retrieving a social feed with and without an index."""
import sqlite3
import time
import random
from pathlib import Path

def run():
    db = Path("outputs/reports/feed_experiment.sqlite")
    db.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.executescript("""
    DROP TABLE IF EXISTS posts;
    DROP TABLE IF EXISTS follows;
    CREATE TABLE posts(post_id INTEGER PRIMARY KEY, author_id INTEGER, created_at INTEGER, body TEXT);
    CREATE TABLE follows(user_id INTEGER, author_id INTEGER);
    """)
    random.seed(7)
    cur.executemany("INSERT INTO follows VALUES (?, ?)",
                    [(1, author) for author in range(2, 102)])
    rows = [(i, random.randint(2, 10001), i, f"post {i}") for i in range(1, 150001)]
    cur.executemany("INSERT INTO posts VALUES (?, ?, ?, ?)", rows)
    conn.commit()
    query = """
    SELECT p.post_id, p.author_id, p.created_at
    FROM posts p JOIN follows f ON p.author_id = f.author_id
    WHERE f.user_id = ?
    ORDER BY p.created_at DESC LIMIT 20
    """
    cur.execute("DROP INDEX IF EXISTS idx_posts_author_created")
    start = time.perf_counter()
    for _ in range(20):
        cur.execute(query, (1,)).fetchall()
    no_index_ms = (time.perf_counter() - start) * 1000
    plan_no_index = cur.execute("EXPLAIN QUERY PLAN " + query, (1,)).fetchall()

    cur.execute("CREATE INDEX idx_posts_author_created ON posts(author_id, created_at DESC)")
    conn.commit()
    start = time.perf_counter()
    for _ in range(20):
        cur.execute(query, (1,)).fetchall()
    index_ms = (time.perf_counter() - start) * 1000
    plan_index = cur.execute("EXPLAIN QUERY PLAN " + query, (1,)).fetchall()

    out = Path("outputs/reports/feed_experiment.txt")
    out.write_text(
        f"20 query runs, no index: {no_index_ms:.3f} ms\\n"
        f"Plan without index: {plan_no_index}\\n\\n"
        f"20 query runs, with index: {index_ms:.3f} ms\\n"
        f"Plan with index: {plan_index}\\n",
        encoding="utf-8"
    )
    print(out.read_text(encoding="utf-8"))
    conn.close()

if __name__ == "__main__":
    run()
