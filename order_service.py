class OrderService:
    """Сервіс для роботи із замовленнями та генерації подій.

    Attributes:
        event_bus: Шина подій для публікації подій.
    """

    def __init__(self, event_bus) -> None:
        """Ініціалізує сервіс замовлень.

        Args:
            event_bus: Шина подій для відправки подій.

        Returns:
            None.
        """

        self.event_bus = event_bus

    def create_order_data(self, order_id, user_email, user_phone, total) -> dict:
        """Формує словник даних замовлення.

        Args:
            order_id: Ідентифікатор замовлення.
            user_email: Email користувача.
            user_phone: Телефон користувача.
            total: Загальна сума замовлення.

        Returns:
            Дані замовлення у вигляді словника.
        """

        return {
            "order_id": order_id,
            "user_email": user_email,
            "user_phone": user_phone,
            "total": total
        }

    def create_order(self, order_id, user_email, user_phone, total) -> None:
        """Створює замовлення та генерує відповідну подію.

        Args:
            order_id: Ідентифікатор замовлення.
            user_email: Email користувача.
            user_phone: Телефон користувача.
            total: Загальна сума замовлення.

        Returns:
            None.
        """

        order_data = self.create_order_data(order_id, user_email, user_phone, total)

        print(f"Створено замовлення #{order_id}")

        self.event_bus.emit("order.created", order_data)

    def pay_order(self, order_id, user_email, user_phone, total) -> None:
        """Обробляє оплату замовлення та генерує подію оплати.

        Args:
            order_id: Ідентифікатор замовлення.
            user_email: Email користувача.
            user_phone: Телефон користувача.
            total: Загальна сума замовлення.

        Returns:
            None.
        """

        payment_data = self.create_order_data(order_id, user_email, user_phone, total)

        print(f"Оплачено замовлення #{order_id}")

        self.event_bus.emit("order.paid", payment_data)
