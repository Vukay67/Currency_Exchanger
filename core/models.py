from django.db import models

class Currency(models.Model):
    code = models.CharField("Код валюты", max_length=3)
    name = models.CharField("Называние валюты", max_length=100)
    rate_to_som = models.FloatField("Курс к сому", default=0.0)
    image = models.ImageField("Иконка валюты", upload_to="currency_images/")

    def __str__(self):
        return f"{self.code} ({self.name}). Курс к сому {self.rate_to_som}"
    
