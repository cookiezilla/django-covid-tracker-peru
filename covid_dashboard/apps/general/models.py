from django.db import models

# Create your models here.


class RegistryRegion(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class RegistryProvince(models.Model):

    name = models.CharField(max_length=100)
    region = models.ForeignKey(RegistryRegion, on_delete=models.DO_NOTHING, related_name='province')

    def __str__(self):
        return self.name


class QueryDateRegistry(models.Model):

    date = models.DateField(auto_now=True)
    count = models.PositiveIntegerField()

    def __str__(self):
        return str(self.date) + "=" + str(self.count)
