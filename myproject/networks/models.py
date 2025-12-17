from django.db import models

class PowerLine(models.Model):
    VOLTAGE_CHOICES = [
        (110, '110 кВ'),
        (220, '220 кВ'),
        (500, '500 кВ'),
    ]

    CONDITION_CHOICES = [
        ('good', 'Хорошее'),
        ('warning', 'Удовлетворительное'),
        ('bad', 'Плохое'),
    ]

    name = models.CharField(max_length=100)
    voltage = models.IntegerField(choices=VOLTAGE_CHOICES)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    last_service = models.DateField()
    # Координаты линии в формате [[lat, lon], [lat, lon], ...]
    coordinates = models.JSONField()

    def __str__(self):
        return self.name
