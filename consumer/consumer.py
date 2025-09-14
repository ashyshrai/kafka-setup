import json
import sqlite3

# --- DB setup ---
conn = sqlite3.connect("/db/garmin.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS coordinates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    session_id TEXT,
    lat REAL,
    lon REAL,
    timestamp TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS locations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT,
    session_id TEXT,
    location TEXT,
    lat REAL,
    lon REAL,
    timestamp TEXT
)
""")

conn.commit()


from confluent_kafka import Consumer, KafkaError
# --- Kafka consumer setup ---
conf = {
    "bootstrap.servers": "kafka:9092",
    "group.id": "garmin-consumer-group",
    "auto.offset.reset": "earliest"
}
#SUBSCRIBE TO A CONSUMER
consumer = Consumer(conf)
consumer.subscribe(["coordinates", "locations"])
print("✅ Consumer started, listening to topics: coordinates, locations")

try:
    while True:
        msg = consumer.poll(1.0)  # wait max 1s
        if msg is None:
            continue
        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                continue  # end of partition event
            else:
                print("❌ Kafka error:", msg.error())
                continue

        topic = msg.topic()
        data = json.loads(msg.value().decode("utf-8"))

        if topic == "coordinates":
            cursor.execute("""
                INSERT INTO coordinates(user_id, session_id, lat, lon, timestamp)
                VALUES (?, ?, ?, ?, ?)
            """, (
                data.get("user_id"),
                data.get("session_id"),
                data.get("lat"),
                data.get("lon"),
                data.get("timestamp"),
            ))
            conn.commit()
            print(f"📌 Stored coordinate: {data}")

        elif topic == "locations":
            cursor.execute("""
                INSERT INTO locations(user_id, session_id, location, lat, lon, timestamp)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                data.get("user_id"),
                data.get("session_id"),
                data.get("location"),
                data.get("lat"),
                data.get("lon"),
                data.get("timestamp"),
            ))
            conn.commit()
            print(f"📍 Stored location: {data}")

except KeyboardInterrupt:
    print("👋 Stopping consumer...")

finally:
    consumer.close()
    conn.close()
