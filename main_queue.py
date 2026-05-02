from event_bus import EventBus
from event_queue import EventQueue
from notification_service import NotificationService
from analytics_service import AnalyticsService

bus = EventBus()

notification_service = NotificationService(bus)
analytics_service = AnalyticsService(bus)

event_queue = EventQueue(bus)

event_queue.start()

event_queue.produce("order.created", {
    "order_id": 1,
    "user_email": "olena@example.com",
    "user_phone": "+380501112233",
    "total": 2500
})

event_queue.produce("order.paid", {
    "order_id": 1,
    "user_email": "olena@example.com",
    "user_phone": "+380501112233",
    "total": 2500
})

event_queue.produce("order.created", {
    "order_id": 2,
    "user_email": "ivan@example.com",
    "user_phone": "+380672223344",
    "total": 1200
})

event_queue.stop()

print()

analytics_service.show_statistics()
print()

print("Журнал усіх подій:")
print(bus.get_event_log())
