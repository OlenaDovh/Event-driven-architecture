Event-Driven Architecture Project

Реалізовано власний EventBus з можливостями:

subscribe(event_name, callback)
unsubscribe(event_name, callback)
emit(event_name, data)
логування подій у список event_log
підтримка wildcard підписок (user.*, order.*)

Створено події:

user.registered
user.deleted
order.created

Створено listener-и:

email_sender
logger
analytics

Демонстрація:
python task1.py

Рівень 2 — Середній

Міні-симуляція інтернет-магазину:

order_service.py:

генерує події order.created і order.paid

notification_service.py:

відправка email при order.created
відправка SMS при order.paid

analytics_service.py:

рахує кількість замовлень і оплат

Події передаються через EventBus.

Додано чергу подій:

використано queue.Queue
producer додає події через produce()
worker читає події і викликає EventBus
обробка помилок через try/except

Демонстрація:
python main.py
python main_queue.py

Рівень 3 — Просунутий

Event Replay:

всі події записуються у файл events.log у форматі JSON
реалізовано replay через replay_from_file()

Демонстрація:
python main.py
python main_replay.py

Webhook Listener:

реалізовано сервер на FastAPI
маршрут POST /webhook/order
приймає JSON:
{"order_id": 777, "status": "created"}
створює подію в EventBus
listener-и реагують (email/log)

Запуск:
pip install fastapi uvicorn
uvicorn webhook_server:app --reload

Встановлення залежностей:
pip install pika

RabbitMQ:

використано pika
producer відправляє подію user.registered
два worker-и (email_worker, analytics_worker) слухають подію
використано fanout exchange для доставки події всім worker-ам

Запуск RabbitMQ:
docker compose up -d

Запуск worker-ів:
python email_worker.py
python analytics_worker.py

Запуск producer-а:
python rabbit_producer.py