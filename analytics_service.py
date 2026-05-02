class AnalyticsService:
    """Сервіс аналітики для підрахунку подій замовлень та оплат.

    Attributes:
        event_bus: Шина подій для підписки на події.
        orders_count: Кількість створених замовлень.
        payments_count: Кількість оплачених замовлень.
    """

    def __init__(self, event_bus) -> None:
        """Ініціалізує сервіс аналітики та підписується на події.

        Args:
            event_bus: Шина подій для отримання повідомлень.

        Returns:
            None.
        """

        self.event_bus = event_bus
        self.orders_count = 0
        self.payments_count = 0

        self.event_bus.subscribe("order.created", self.count_orders)
        self.event_bus.subscribe("order.paid", self.count_payments)

    def count_orders(self, event_name, data) -> None:
        """Обробляє подію створення замовлення.

        Args:
            event_name: Назва події.
            data: Дані події.

        Returns:
            None.
        """

        self.orders_count += 1
        print(f"Analytics: кількість створених замовлень = {self.orders_count}")

    def count_payments(self, event_name, data) -> None:
        """Обробляє подію оплати замовлення.

        Args:
            event_name: Назва події.
            data: Дані події.

        Returns:
            None.
        """

        self.payments_count += 1
        print(f"Analytics: кількість оплат = {self.payments_count}")

    def show_statistics(self) -> None:
        """Виводить статистику замовлень та оплат.

        Returns:
            None.
        """

        print("Статистика:")
        print(f"Створено замовлень: {self.orders_count}")
        print(f"Оплачено замовлень: {self.payments_count}")
