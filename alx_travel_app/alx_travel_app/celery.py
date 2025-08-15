from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_payment_confirmation(email, booking_ref):
    send_mail(
        "Payment Confirmation",
        f"Your booking {booking_ref} has been successfully paid.",
        "noreply@travelapp.com",
        [email],
        fail_silently=False,
    )
