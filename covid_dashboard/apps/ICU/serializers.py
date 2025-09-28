from rest_framework.serializers import ModelSerializer
from .models import Hospital, HospitalData


class HospitalSerializer(ModelSerializer):

    class Meta:
        model = Hospital
        fields = '__all__'


class HospitalDataSerializer(ModelSerializer):

    class HospitalSerializer(ModelSerializer):
        class Meta:
            model = Hospital
            fields = ('id', 'name', 'type', 'code')

    hospital = HospitalSerializer(read_only=True)

    class Meta:
        model = HospitalData
        fields = '__all__'