import json
from rabbit_base import create_consumer

registered_users_count = 0


def callback(ch, method, properties, body) -> None:
    """Обробляє повідомлення з черги та підраховує кількість зареєстрованих користувачів.

    Args:
        ch: Канал RabbitMQ.
        method: Метадані доставки повідомлення.
        properties: Властивості повідомлення.
        body: Тіло повідомлення у форматі JSON.

    Returns:
        None.
    """

    global registered_users_count

    try:
        event = json.loads(body)

        if event["event_name"] == "user.registered":
            registered_users_count += 1
            data = event["data"]
            print(f"Analytics worker: зареєстровано користувача {data['name']}")
            print(f"Analytics worker: всього реєстрацій = {registered_users_count}")

        ch.basic_ack(delivery_tag=method.delivery_tag)
    except Exception as error:
        print(f"Analytics worker помилка: {error}")
        ch.basic_ack(delivery_tag=method.delivery_tag)


channel = create_consumer(callback)

print("Analytics worker слухає подію user.registered")

channel.start_consuming()
