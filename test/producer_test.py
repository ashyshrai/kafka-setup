from confluent_kafka import Producer
import json

conf = {"bootstrap.servers": "localhost:9094"}
producer = Producer(conf)

producer.produce("coordinates", json.dumps({
    "user_id": "u1",
    "session_id": "s1",
    "lat": 52.5,
    "lon": 13.4,
    "timestamp": "2025-09-14T10:00:00Z"
}).encode("utf-8"))

producer.produce("locations", json.dumps({
    "user_id": "u1",
    "session_id": "s1",
    "location": "Berlin",
    "lat": 52.5,
    "lon": 13.4,
    "timestamp": "2025-09-14T10:00:00Z"
}).encode("utf-8"))

producer.flush()
print("✅ Sent test messages")
