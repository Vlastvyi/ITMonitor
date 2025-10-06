from django.db import models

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