import sqlite3
from weather_agent import get_weather

def schedule_meeting(city):
    weather = get_weather(city)

    if "rain" in weather["condition"]:
        return "Weather bad ❌ Meeting not scheduled"

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS meetings (day TEXT)")
    cur.execute("INSERT INTO meetings VALUES ('tomorrow')")
    conn.commit()
    conn.close()

    return "Weather good ✅ Meeting scheduled"
