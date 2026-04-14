from kafka import KafkaConsumer
import json
import psycopg2

consumer = KafkaConsumer(
    'epidemie',
    bootstrap_servers='kafka:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

conn = psycopg2.connect(
    dbname="epidemiologie",
    user="postgres",
    password="password",
    host="postgres"
)

cur = conn.cursor()

for message in consumer:
    data = message.value
    
    cur.execute("""
        INSERT INTO cas_epidemio(date, region, cas, deces, gueris)
        VALUES (NOW(), %s, %s, %s, %s)
    """, (
        data.get("region"),
        data.get("cas"),
        data.get("deces", 0),
        data.get("gueris", 0)
    ))
    
    conn.commit()
    print("Inserted:", data)
