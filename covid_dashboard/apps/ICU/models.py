from django.db import models
from ..general.models import RegistryRegion, RegistryProvince
from django.utils.translation import gettext_lazy
from django.utils.timezone import now

# Create your models here.


class ICULogs(models.Model):
    type = models.CharField(max_length=100)
    creation_date = models.DateTimeField(auto_now_add=True)
    status = models.BooleanField(default=True)
    comment = models.CharField(max_length=500, null=True, blank=True)


class Hospital(models.Model):
    name = models.CharField(max_length=500)
    code = models.IntegerField()
    type = models.CharField(max_length=100)
    geo_location = models.CharField(max_length=10, blank=True, default='')
    region = models.ForeignKey(RegistryRegion, on_delete=models.DO_NOTHING, related_name='hospital')
    province = models.ForeignKey(RegistryProvince, on_delete=models.DO_NOTHING, related_name='hospital')
    log = models.ForeignKey(ICULogs, on_delete=models.DO_NOTHING, related_name='hospital_log', null=True)

    def __str__(self):
        return self.name + " " + str(self.region) + " - " + str(self.province)


class HospitalData(models.Model):
    registry_date = models.DateField()
    hospital = models.ForeignKey(Hospital, on_delete=models.DO_NOTHING, related_name='hospital_data')
    cz_available = models.IntegerField()
    cz_used = models.IntegerField()
    ncz_available = models.IntegerField()
    ncz_used = models.IntegerField()
    log = models.ForeignKey(ICULogs, on_delete=models.DO_NOTHING, related_name='hospitaldata_log', null=True)

    def __str__(self):
        return str(self.hospital) + " " + str(self.registry_date)
