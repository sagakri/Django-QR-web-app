from django.db import models
from django.utils import timezone
import os


def qr_image_path(instance, filename):
    # все картинки будут лежать в media/history/
    ext = filename.split('.')[-1]
    # имя файла: qr_YYYYmmdd_HHMMSS.png
    filename = f"qr_{timezone.now().strftime('%Y%m%d_%H%M%S')}.{ext}"
    return os.path.join('history', filename)


class QRHistory(models.Model):
    text = models.CharField(
        max_length=255,
        verbose_name='Текст / ссылка',
        help_text='Данные, которые были закодированы в QR'
    )
    fg_color = models.CharField(
        max_length=7,
        default='#000000',
        verbose_name='Цвет точек (foreground)'
    )
    bg_color = models.CharField(
        max_length=7,
        default='#ffffff',
        verbose_name='Цвет фона (background)'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата и время создания'
    )
    image = models.ImageField(
        upload_to=qr_image_path,
        verbose_name='QR-код'
    )

    class Meta:
        verbose_name = 'История QR-кодов'
        verbose_name_plural = 'История QR-кодов'
        ordering = ['-created_at']

    def __str__(self):
        return f"QR от {self.created_at:%d.%m.%Y %H:%M} - {self.text[:30]}"
