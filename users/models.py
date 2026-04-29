from django.db import models


class User (models.Model):
    name = models.CharField(max_length=250)
    user_name = models.CharField(max_length=50)
