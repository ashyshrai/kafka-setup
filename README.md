# Garmin Kafka Demo

This project demonstrates a **Kafka pipeline** that ingests simulated GPS data from multiple users, consumes it into a SQLite database, and visualizes user paths with a Streamlit app.

---

## 🚀 Getting Started

### 1. Start services

```bash
docker-compose up -d --build
```

Services started:

- Kafka broker → `localhost:9094` (for host apps)  
- Kafka UI → [http://localhost:8080](http://localhost:8080)  
- Consumer → runs automatically, writing to `/db/garmin.db`  

---

### 2. Run the producer

```bash
python generator.py
```

This streams random GPS-like data for users `u1`, `u2`, and `u3`.

Example output:

```text
✅ Message produced to coordinates [0] @ offset 15
✅ Message produced to locations [0] @ offset 3
```

---

### 3. Verify consumer

Check logs:

```bash
docker logs -f consumer
```

Expected output:

```text
✅ Consumer started, listening to topics: coordinates, locations
📌 Stored coordinate: {...}
📍 Stored location: {...}
```

Inspect DB row counts:

```bash
python test/test.py
```

---

### 4. Launch Streamlit app

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501).

Features:

- Select a user (`u1`, `u2`, `u3`)  
- View their path on a map (based on `coordinates`)  
- See the last updated timestamp  
- Expand to see raw data  

---

## 🗄️ Database Schema

**coordinates**

| id | user_id | session_id | lat | lon | timestamp |
|----|---------|------------|-----|-----|-----------|

**locations**

| id | user_id | session_id | location | lat | lon | timestamp |
|----|---------|------------|----------|-----|-----|-----------|

---

## 🔎 Useful Commands

List Kafka topics:

```bash
docker exec -it kafka kafka-topics.sh --list --bootstrap-server localhost:9092
```

Start only consumer:

```bash
docker-compose up -d consumer
```

Restart consumer:

```bash
docker-compose restart consumer
```

Inspect DB manually:

```bash
sqlite3 db/garmin.db "SELECT * FROM coordinates LIMIT 5;"
```

---

## 🌐 Services Overview

- **Kafka Broker:**  
  - External for host apps → `localhost:9094`  
  - Internal for containers → `kafka:9092`  

- **Kafka UI:**  
  [http://localhost:8080](http://localhost:8080)  

- **Streamlit UI:**  
  [http://localhost:8501](http://localhost:8501)  

---

## 📊 Data Flow

```mermaid
flowchart LR
    A[Generator.py (Producer)] -->|coordinates + locations| B(Kafka Broker)
    B --> C[Consumer.py]
    C --> D[(SQLite DB garmin.db)]
    D --> E[Streamlit App]
```
