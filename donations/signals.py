from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from .models import Collect, Payment

@receiver(post_save, sender=Collect)
def collect_created(sender, instance, created, **kwargs):
    if created:
        subject = 'Ваш сбор успешно создан!'
        html_message = render_to_string('email/collect_created.html', {
            'collect': instance
        })
        send_mail(
            subject,
            '',
            settings.DEFAULT_FROM_EMAIL,
            [instance.author.email],
            html_message=html_message,
            fail_silently=False
        )

@receiver(post_save, sender=Payment)
def payment_created(sender, instance, created, **kwargs):
    if created and instance.is_paid:
        subject = 'Спасибо за ваше пожертвование!'
        html_message = render_to_string('email/payment_created.html', {
            'payment': instance
        })
        send_mail(
            subject,
            '',
            settings.DEFAULT_FROM_EMAIL,
            [instance.user.email],
            html_message=html_message,
            fail_silently=False
        )