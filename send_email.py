from flask import Flask
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

app = Flask(__name__)

@app.route("/")
def send_email():
    sender = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")
    to = ["tech@themedius.ai"]
    cc = ["hr@themedius.ai"]
    subject = "Python (Selenium) Assignment - Neel Lokhandwala"

    body = """Dear Team,

Please find my assignment submission below:

1. Screenshot of the form filled via code (attached)
2. Source code (GitHub repository)
3. Brief documentation
4. My resume
5. Project links
6. Availability: Full-time (10 AM - 7 PM), next 3–6 months

Best Regards,
Neel Lokhandwala
"""

    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = ", ".join(to)
    msg["Cc"] = ", ".join(cc)
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    attachments = ["form_confirmation.png", "resume.pdf"]
    for file in attachments:
        with open(file, "rb") as f:
            part = MIMEApplication(f.read(), Name=file)
            part["Content-Disposition"] = f'attachment; filename="{file}"'
            msg.attach(part)

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender, password)
        server.send_message(msg)

    return "✅ Email sent successfully!"

if __name__ == "__main__":
    app.run(debug=True)
