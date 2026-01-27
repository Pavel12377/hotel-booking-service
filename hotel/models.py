from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError


class HotelRoom(models.Model):
    """
    Модель номера отеля
    """
    description = models.TextField(verbose_name="Описание номера")
    price_per_night = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Цена за ночь"
    )
    created_at = models.DateTimeField(
        default=timezone.now,
        verbose_name="Дата создания"
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Номер отеля"
        verbose_name_plural = "Номера отелей"

    def __str__(self):
        return f"Room #{self.id} - ${self.price_per_night}/night"


class Booking(models.Model):
    """
    Модель бронирования номера
    """
    room = models.ForeignKey(
        HotelRoom,
        on_delete=models.CASCADE,
        related_name='bookings',
        verbose_name="Номер отеля"
    )
    date_start = models.DateField(verbose_name="Дата начала бронирования")
    date_end = models.DateField(verbose_name="Дата окончания бронирования")
    created_at = models.DateTimeField(
        default=timezone.now,
        verbose_name="Дата создания брони"
    )

    class Meta:
        ordering = ['date_start']
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"

    def clean(self):
        """
        Валидация дат бронирования
        """
        if self.date_start >= self.date_end:
            raise ValidationError({
                'date_end': 'Дата окончания должна быть позже даты начала'
            })

        if self.date_start < timezone.now().date():
            raise ValidationError({
                'date_start': 'Нельзя бронировать на прошедшие даты'
            })

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Booking #{self.id} for Room #{self.room_id}"
