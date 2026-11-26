import smtplib
import ssl
from getpass import getpass


def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "cdameron101@gmail.com"
    password = getpass("Enter Gmail app password: ").replace(" ", "")

    receiver = "cdameron101@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)

    print("Email sent successfully!")


