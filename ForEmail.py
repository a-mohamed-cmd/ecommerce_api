import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def send_email(to_email:str , verfiycode :int, usernamelogin :str):
    smtp_server="smtp.gmail.com"
    smtp_port=465 
    username="abhartrender@gmail.com"     # إيميلك
    password="hopa bedc sarh qyep"     # كلمة مرور التطبيق من جوجل
    subject="مرحبًا بك" + 'verfiy code : '+ str(verfiycode)
    body= str(usernamelogin) + ''' أهلاً وسهلاً بك في تطبيقنا 😊 
    verfiy Code : '''+str(verfiycode)
    try:
        # إعداد الرسالة
        msg = MIMEMultipart()
        msg["From"] = username
        msg["To"] = to_email
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        # فتح الاتصال وإرسال الرسالة
        with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
            server.login(username, password)
            server.sendmail(username, to_email, msg.as_string())

        print("✔️ Done Send to Email")

    except Exception as e:
        print(f"❌ Faild to send Email {e}")
