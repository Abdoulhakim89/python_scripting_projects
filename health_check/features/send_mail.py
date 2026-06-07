import smtplib
from dotenv import load_dotenv
import os

load_dotenv()

def send_mail(receiver, failed):
    sender=os.getenv("sender_email")
    

    message=f"""Subject: ⚠️ {len(failed)} Server{"s" if len(failed)> 1 else ""} Currently Down

    Greetings,
    You currently have servers that are not running as expected. You might want to check them:
    Failed servers: {", ".join(failed)}
"""
    try:
        smtppassword=os.getenv("smtpPs")
        server= smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, smtppassword)
        server.sendmail(sender, receiver, message.encode("utf-8"))
        server.quit()
        print("\033[92mEmail sent successfully")
    except:
        print("Something went wrong sending the email")

