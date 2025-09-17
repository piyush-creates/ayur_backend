from django.core.mail import send_mail
from django.conf import settings

def send_email_notification(to_email, subject, message):
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [to_email],
            fail_silently=False,
        )
        print(f"📧 Email sent to {to_email}")
    except Exception as e:
        print("❌ Email failed:", e)



def send_sms_mock(to_number, message):
    """
    Mock SMS sender for development.
    Instead of sending real SMS, it just prints the message in server logs.
    """
    print("📩 MOCK SMS")
    print(f"To: {to_number}")
    print(f"Message: {message}")
    print("-" * 50)
