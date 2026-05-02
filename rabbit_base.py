import pika


def create_consumer(callback) -> pika.adapters.blocking_connection.BlockingChannel:
    """Створює та налаштовує споживача RabbitMQ.

    Args:
        callback: Функція-обробник повідомлень.

    Returns:
        Канал RabbitMQ для отримання повідомлень.
    """

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="localhost")
    )

    channel = connection.channel()

    channel.exchange_declare(
        exchange="user_events",
        exchange_type="fanout"
    )

    result = channel.queue_declare(queue="", exclusive=True)
    queue_name = result.method.queue

    channel.queue_bind(
        exchange="user_events",
        queue=queue_name
    )

    channel.basic_consume(
        queue=queue_name,
        on_message_callback=callback
    )

    return channel
