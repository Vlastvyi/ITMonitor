from django.db import models
from django.core.exceptions import ValidationError

class Station(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Имя станции")
    ip_address = models.GenericIPAddressField(verbose_name="IP-адрес", blank=True, null=True)
    station_type = models.CharField(
        max_length=20,
        choices=[
            ('workstation', 'Рабочая станция'),
            ('server', 'Сервер разработки'),
            ('cloud', 'Облачный инстанс'),
        ],
        default='workstation',
        verbose_name="Тип"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.get_station_type_display()})"

    class Meta:
        verbose_name = "Станция"
        verbose_name_plural = "Станции"


class Metric(models.Model):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, verbose_name="Станция")
    cpu = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="CPU (%)", default=0.0)
    ram = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="RAM (ГБ)", default=0.0)
    traffic = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Трафик (МБ/с)", default=0.0)
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Время сбора")
    weight = models.IntegerField(
        choices=[(i, str(i)) for i in range(1, 11)],
        default=5,
        verbose_name="Приоритет (вес)"
    )

    def save(self, *args, **kwargs):
        # Проверка: не более 3 метрик на станцию
        if Metric.objects.filter(station=self.station).count() >= 3:
            raise ValidationError(f"У станции '{self.station.name}' уже 3 метрики. Удалите одну, чтобы добавить новую.")
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Метрика"
        verbose_name_plural = "Метрики"
        unique_together = ('station', 'timestamp')  # Запрещаем дубликаты

    def __str__(self):
        return f"{self.station.name} — CPU: {self.cpu}% | RAM: {self.ram} ГБ | {self.timestamp}"