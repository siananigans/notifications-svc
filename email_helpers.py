import logging

appointment_email = """
<html>
  <head></head>
  <body>
    <p>Hello {first_name}</p>
    <p>Reminder that you have an appointment coming up at {appointment_time}. 
    </p>
  </body>
</html>
"""


def send_appointment_reminder_email(notification, appointment_id: int):
    # Call user service to get user information for the email
    user = UserService.get(user_id=notification.user_id)
    # Call Appointment service to get appointment data
    appointment = AppointmentService.get(appoitnment_id=appointment_id)
    # Get template and add the user information
    email = appointment_email.format(user.first_name, appointment.time) # Would need headers etc too
    # Send email (sendgrid for ex)
    try:
        sendgridclient.send(address=user.address, email=email)
    except Exception as e:
        logging.log(level=1, msg=f"Cannot send email to user_id: {user.id}")
        stmt = (update(Notification).values(status="FAILED").where(id=notification_id))
    stmt = (update(Notification).values(status="SENT").where(id=notification_id))
    stmt.execute()