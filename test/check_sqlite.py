import sqlite3

DB_FILE = "../db/garmin.db"   # make sure this matches your consumer script

def main():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    tables = ["coordinates", "locations"]


    cursor.execute("SELECT DISTINCT user_id FROM coordinates")
    result = cursor.fetchall()
    print(f"✅ {result}")

    conn.close()

if __name__ == "__main__":
    main()
