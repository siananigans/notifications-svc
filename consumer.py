import pika
from sqlalchemy import insert, select
from appointment_reminder import appointment_reminder_email_task


queues = (
    "appointment.create",
    "appointment.update",
)


def process_create_appointment_message(message: dict): # message should be an object (pydantic) but using dict
    settings = ("APPOINTMENT_CREATION", "APPOINTMENT_REMINDER")
    user_id = message.get("user_id")
    # Create Notifications to send
    notification_pref = select(NotificationPreferenece).where(
        notification_setting_id.in_(settings), user_id=user_id, enabled=True
    )
    for notification_pref in notification_pref:
        send_time = message.get("appointment_time") if notification_pref.setting == "APPOINTMENT_REMINDER" else None
        notification = (insert(Notification).values(
            user_id=user_id,
            status="INITIAL", # enum
            user_preference_id=notification_pref.id,
            send_time=send_time
        ))
        if notification_pref.setting == "APPOINTMENT_REMINDER":
            if notification_pref.channel == "EMAIL":
                appointment_reminder_email_task.apply_async(args=(notification.id, message.get("appointment_id")), eta=send_time)


def listen():
    # Establish a connection to RabbitMQ
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()

    for queue in queues:
        channel.queue_declare(queue=queue, durable=True) # Durable makes the queue survive RabbitMQ restarts
        channel.basic_consume(queue=queue, on_message_callback=process_create_appointment_message)

    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        print("Stopping consumer...")
        channel.stop_consuming()
    finally:
        connection.close()