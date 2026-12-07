import smtplib
import os

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    user_name = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASSWORD")

    receiver = os.getenv("EMAIL_RECEIVER", user_name)

    with smtplib.SMTP_SSL(host, port) as server:
        server.login(user_name, password)
        server.sendmail(user_name, receiver, message)

