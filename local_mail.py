#prog 8
ss -ltn | grep -E ":1025|:8025"

#local_mail.py
import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg["From"] = "Accounts Team <accounts@example.invalid>"
msg["To"] = "student@example.invalid"
msg["Subject"] = "Local spoofing demonstration"
msg.set_content("Classroom-only message captured by "
                "the local mail sandbox.")

with smtplib.SMTP("127.0.0.1", 1025, timeout=5) as s:
    s.send_message(msg)

print("Sent to local mail sandbox only")
