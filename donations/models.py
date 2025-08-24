from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator
from django.utils import timezone

User = get_user_model()

class Collect(models.Model):
    OCCASION_CHOICES = [
        ('birthday', 'День рождения'),
        ('wedding', 'Свадьба'),
        ('medical', 'Медицинское лечение'),
        ('charity', 'Благотворительность'),
        ('other', 'Другое'),
    ]

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='collects',
        verbose_name='Автор'
    )
    title = models.CharField(max_length=200, verbose_name='Название')
    occasion = models.CharField(
        max_length=20,
        choices=OCCASION_CHOICES,
        verbose_name='Повод'
    )
    description = models.TextField(verbose_name='Описание')
    target_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
        verbose_name='Целевая сумма'
    )
    current_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        verbose_name='Собранная сумма'
    )
    cover_image = models.ImageField(
        upload_to='covers/',
        null=True,
        blank=True,
        verbose_name='Обложка'
    )
    end_datetime = models.DateTimeField(verbose_name='Дата завершения')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создан')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлен')

    class Meta:
        verbose_name = 'Сбор'
        verbose_name_plural = 'Сборы'
        ordering = ['-created_at']

    @property
    def is_unlimited(self):
        return self.target_amount is None

    @property
    def is_active(self):
        return self.end_datetime > timezone.now()

    def __str__(self):
        return self.title

class Payment(models.Model):
    collect = models.ForeignKey(
        Collect,
        on_delete=models.CASCADE,
        related_name='payments',
        verbose_name='Сбор'
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='payments',
        verbose_name='Пользователь'
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        verbose_name='Сумма'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создан')
    is_paid = models.BooleanField(default=False, verbose_name='Оплачен')

    class Meta:
        verbose_name = 'Платеж'
        verbose_name_plural = 'Платежи'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if self.is_paid and self.pk:
            old_payment = Payment.objects.filter(pk=self.pk).first()
            if old_payment and not old_payment.is_paid:
                self.collect.current_amount += self.amount
                self.collect.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.amount}"