from django.db import models


class User (models.Model):
    name = models.CharField(max_length=250)
    user_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} {self.user_name}"
