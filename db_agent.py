import sqlite3

def query_meetings(day):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM meetings WHERE day=?", (day,))
    data = cur.fetchall()
    conn.close()

    if data:
        return f"Meetings found for {day}"
    return "No meetings found"
