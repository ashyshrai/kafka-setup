import json
import random
import time
from datetime import datetime
from confluent_kafka import Producer

# Kafka config
producer = Producer({"bootstrap.servers": "localhost:9094"})

# Example users and base locations
USERS = [
    {"id": "Ashish", "name": "Ashish", "base": (40.7128, -74.0060)},   # NYC
    {"id": "Saranya", "name": "Saranya", "base": (34.0522, -118.2437)},   # LA
    {"id": "Cookie", "name": "Cookie", "base": (51.5074, -0.1278)}, # London
]

def generate_coordinate(lat, lon):
    """Simulate small random movement around base location"""
    return lat + random.uniform(-0.01, 0.01), lon + random.uniform(-0.01, 0.01)

def delivery_report(err, msg):
    if err is not None:
        print(f"❌ Delivery failed for record {msg.key()}: {err}")
    else:
        print(f"✅ Message produced to {msg.topic()} [{msg.partition()}] @ offset {msg.offset()}")

def run():
    while True:
        for user in USERS:
            lat, lon = generate_coordinate(*user["base"])
            now = datetime.utcnow().isoformat()

            # Coordinates event
            coord_event = {
                "user_id": user["id"],
                "session_id": "s1",  # you could randomize sessions
                "lat": lat,
                "lon": lon,
                "timestamp": now
            }
            producer.produce(
                "coordinates",
                key=user["id"],
                value=json.dumps(coord_event),
                callback=delivery_report
            )

            # Occasionally emit a location event
            if random.random() < 0.1:
                loc_event = {
                    "user_id": user["id"],
                    "session_id": "s1",
                    "location": random.choice(["Park", "Trailhead", "Downtown", "Beach"]),
                    "lat": lat,
                    "lon": lon,
                    "timestamp": now
                }
                producer.produce(
                    "locations",
                    key=user["id"],
                    value=json.dumps(loc_event),
                    callback=delivery_report
                )

            producer.poll(0)  # Trigger callbacks

        time.sleep(5)  # 1-second interval

if __name__ == "__main__":
    print("🚴 GPS generator started... (Ctrl+C to stop)")
    run()
