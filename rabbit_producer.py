import json
import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host="localhost")
)

channel = connection.channel()

channel.exchange_declare(
    exchange="user_events",
    exchange_type="fanout"
)

event = {
    "event_name": "user.registered",
    "data": {
        "id": 1,
        "name": "Олена",
        "email": "olena@example.com"
    }
}

channel.basic_publish(
    exchange="user_events",
    routing_key="",
    body=json.dumps(event, ensure_ascii=False)
)

print("Producer відправив подію user.registered в RabbitMQ")

connection.close()
