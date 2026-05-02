from event_bus import EventBus
from order_service import OrderService
from notification_service import NotificationService
from analytics_service import AnalyticsService

bus = EventBus()

order_service = OrderService(bus)
notification_service = NotificationService(bus)
analytics_service = AnalyticsService(bus)

order_service.create_order(1, "olena@example.com", "+380501112233", 2500)
print()

order_service.pay_order(1, "olena@example.com", "+380501112233", 2500)
print()

order_service.create_order(2, "ivan@example.com", "+380672223344", 1200)
print()

analytics_service.show_statistics()
print()

print("Журнал усіх подій:")
print(bus.get_event_log())
