
from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda x: json.dumps(x).encode("utf-8")
)

while True:
    data = {
        "sensor_id": 1,
        "temperature": round(random.uniform(20, 40), 2),
        "code":"hey buddy light weight!!!"
    }

    producer.send("sensor-data", data)

    print("Sent:", data)

    time.sleep(1)
