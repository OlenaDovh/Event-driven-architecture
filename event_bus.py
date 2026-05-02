import json


class EventBus:
    """Шина подій для підписки, публікації та повторного відтворення подій.

    Attributes:
        listeners: Словник підписників для різних подій.
        event_log: Журнал опублікованих подій.
    """

    def __init__(self) -> None:
        """Ініціалізує шину подій.

        Returns:
            None.
        """

        self.listeners = {}
        self.event_log = []

    def subscribe(self, event_name, callback) -> None:
        """Підписує callback-функцію на подію.

        Args:
            event_name: Назва події або шаблон події.
            callback: Функція, яка буде викликана під час події.

        Returns:
            None.
        """

        if event_name not in self.listeners:
            self.listeners[event_name] = []

        if callback not in self.listeners[event_name]:
            self.listeners[event_name].append(callback)

    def unsubscribe(self, event_name, callback) -> None:
        """Відписує callback-функцію від події.

        Args:
            event_name: Назва події або шаблон події.
            callback: Функція, яку потрібно відписати.

        Returns:
            None.
        """

        if event_name in self.listeners:
            if callback in self.listeners[event_name]:
                self.listeners[event_name].remove(callback)

            if len(self.listeners[event_name]) == 0:
                del self.listeners[event_name]

    def emit(self, event_name, data) -> None:
        """Публікує подію, зберігає її у файл і викликає підписників.

        Args:
            event_name: Назва події.
            data: Дані події.

        Returns:
            None.
        """

        event = {
            "event_name": event_name,
            "data": data
        }

        self.event_log.append(event)
        self.save_event_to_file(event)

        for listener_event, callbacks in self.listeners.items():
            if self._matches(listener_event, event_name):
                for callback in callbacks:
                    try:
                        callback(event_name, data)
                    except Exception as error:
                        print(f"Помилка listener-а для події {event_name}: {error}")

    def emit_without_saving(self, event_name, data) -> None:
        """Публікує подію без збереження у файл.

        Args:
            event_name: Назва події.
            data: Дані події.

        Returns:
            None.
        """

        self.event_log.append({
            "event_name": event_name,
            "data": data
        })

        for listener_event, callbacks in self.listeners.items():
            if self._matches(listener_event, event_name):
                for callback in callbacks:
                    try:
                        callback(event_name, data)
                    except Exception as error:
                        print(f"Помилка listener-а для події {event_name}: {error}")

    def save_event_to_file(self, event) -> None:
        """Зберігає подію у файл журналу.

        Args:
            event: Подія для збереження.

        Returns:
            None.
        """

        with open("events.log", "a", encoding="utf-8") as file:
            file.write(json.dumps(event, ensure_ascii=False) + "\n")

    def replay_from_file(self, filename) -> None:
        """Відтворює події з файлу журналу.

        Args:
            filename: Назва файлу журналу подій.

        Returns:
            None.
        """

        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                event = json.loads(line)
                self.emit_without_saving(event["event_name"], event["data"])

    def _matches(self, listener_event, emitted_event) -> bool:
        """Перевіряє, чи відповідає подія підписці.

        Args:
            listener_event: Назва події або шаблон підписки.
            emitted_event: Назва опублікованої події.

        Returns:
            True, якщо подія відповідає підписці, інакше False.
        """

        if listener_event == emitted_event:
            return True

        if listener_event.endswith("*"):
            prefix = listener_event[:-1]
            return emitted_event.startswith(prefix)

        return False

    def get_event_log(self):
        """Повертає журнал подій.

        Returns:
            Журнал опублікованих подій.
        """

        return self.event_log
