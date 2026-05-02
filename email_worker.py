import json
from rabbit_base import create_consumer


def callback(ch, method, properties, body) -> None:
    """Обробляє повідомлення та імітує відправку email користувачу.

    Args:
        ch: Канал RabbitMQ.
        method: Метадані доставки повідомлення.
        properties: Властивості повідомлення.
        body: Тіло повідомлення у форматі JSON.

    Returns:
        None.
    """

    try:
        event = json.loads(body)

        if event["event_name"] == "user.registered":
            data = event["data"]
            print(f"Email worker: лист відправлено на {data['email']} для користувача {data['name']}")

        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as error:
        print(f"Email worker помилка: {error}")
        ch.basic_ack(delivery_tag=method.delivery_tag)


channel = create_consumer(callback)

print("Email worker слухає подію user.registered")

channel.start_consuming()
