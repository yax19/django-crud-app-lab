from django.db import models
from django.contrib.auth.models import User

class PrimaryModel(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class SecondaryModel(models.Model):
    primary_model = models.ForeignKey(PrimaryModel, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class TertiaryModel(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    primary_models = models.ManyToManyField(PrimaryModel)

    def __str__(self):
        return self.name
