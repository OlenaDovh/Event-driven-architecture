from fastapi import FastAPI
from pydantic import BaseModel
from event_bus import EventBus

app = FastAPI()
bus = EventBus()


class OrderWebhook(BaseModel):
    """Схема webhook-запиту для замовлення.

    Attributes:
        order_id: Ідентифікатор замовлення.
        status: Статус замовлення.
    """

    order_id: int
    status: str


def email_listener(event_name, data) -> None:
    """Обробляє подію webhook та імітує відправку email.

    Args:
        event_name: Назва події.
        data: Дані події.

    Returns:
        None.
    """

    print(f"Email: отримано webhook для замовлення #{data['order_id']}")


def log_listener(event_name, data) -> None:
    """Логує події webhook.

    Args:
        event_name: Назва події.
        data: Дані події.

    Returns:
        None.
    """

    print(f"Log: подія {event_name}, дані: {data}")


bus.subscribe("webhook.order.created", email_listener)
bus.subscribe("webhook.order.*", log_listener)


@app.post("/webhook/order")
def order_webhook(order: OrderWebhook) -> dict:
    """Обробляє webhook для замовлення та генерує подію.

    Args:
        order: Дані webhook-запиту.

    Returns:
        Словник із результатом обробки webhook.
    """

    event_name = f"webhook.order.{order.status}"

    bus.emit(event_name, {
        "order_id": order.order_id,
        "status": order.status
    })

    return {
        "message": "Webhook прийнято",
        "event": event_name
    }
