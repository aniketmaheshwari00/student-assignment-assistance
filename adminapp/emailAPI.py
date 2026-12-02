
from django.conf import settings

def sendMail(email, password, subject="", html="", purpose_url=""):
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText

    me = settings.EMAIL_HOST_USER
    you = email

    msg = MIMEMultipart('alternative')
    msg['From'] = me
    msg['To'] = you

    if subject == "":
        msg['Subject'] = "Verification for Registration"
    else:
        msg['Subject'] = subject

    if html == "":
        html = """<html>
        <head></head>
        <body>
            <h1>Welcome to Student Assignment Assistance site</h1>
            <p>You have successfully registered on this site</p>
            <h2>Username: """ + email + """</h2>
        </body>
        </html>"""

    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(settings.EMAIL_HOST_USER, settings.EMAIL_HOST_PASSWORD)

    part2 = MIMEText(html, 'html')
    msg.attach(part2)

    s.sendmail(me, you, str(msg))
    s.quit()

    print("Mail sent successfully")
