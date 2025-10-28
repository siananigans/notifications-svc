from worker import app
from sqlalchemy import select, update
from email_helpers import send_appointment_reminder_email
from sms_helpers import send_appointment_reminder_sms

setting = "APPOINTMENT_REMINDER"

@app.task
def appointment_reminder_email_task(notification_id: int, appointment_id: int):
    # Do the work to send the notification
    notification = select(Notification).filter(id=notification_id)
    send_appointment_reminder_email(notification, appointment_id)


@app.task
def appointment_reminder_sms_task(notification_id: int, appointment_id: int):
    # Do the work to send the notification
    notification = select(Notification).filter(id=notification_id)
    send_appointment_reminder_sms(notification, appointment_id)