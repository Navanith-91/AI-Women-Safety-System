import smtplib
from email.message import EmailMessage
from location import get_location
from datetime import datetime
from database import log_incident


# 🔐 EMAIL CONFIG
SENDER_EMAIL = "email"
APP_PASSWORD = "password"
RECEIVER_EMAIL = "shalniru18@gmail.com"

def send_alert():
    loc = get_location()
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    msg = EmailMessage()
    msg['Subject'] = "🚨 SOS ALERT - Women Safety System"
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    if loc:
        msg.set_content(
            f"SOS ALERT!\n\n"
            f"Time: {time}\n"
            f"City: {loc['city']}\n"
            f"Location: {loc['maps']}\n\n"
            f"Please respond immediately."
        )
    else:
        msg.set_content(
            f"SOS ALERT!\n\n"
            f"Time: {time}\n"
            f"Location unavailable\n"
        )

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(SENDER_EMAIL, APP_PASSWORD)
        smtp.send_message(msg)

    print("📧 EMAIL ALERT SENT SUCCESSFULLY!")

    if loc:
        log_incident("SOS", loc["maps"])
    else:
        log_incident("SOS", "Location unavailable")

