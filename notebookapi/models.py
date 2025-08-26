from django.db import models

# Create your models here.
class Notebook(models.Model):
    model = models.CharField(max_length=100)
    color = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    price = models.FloatField()


    def str(self):
        return self.model
