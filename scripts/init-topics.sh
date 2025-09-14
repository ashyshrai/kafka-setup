#!/bin/bash
set -e

echo "Staring creating topics."


kafka-topics.sh --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --replication-factor 1 \
  --partitions 1 \
  --topic users

kafka-topics.sh --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --replication-factor 1 \
  --partitions 1 \
  --topic locations

kafka-topics.sh --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --replication-factor 1 \
  --partitions 1 \
  --topic coordinates


echo "Kafka topics created successfully."
