from rest_framework.serializers import ModelSerializer
from .models import RegistryRegion, RegistryProvince


class ProvinceCreateSerializer(ModelSerializer):

    class Meta:
        model = RegistryProvince
        fields = '__all__'


class RegionCreateSerializer(ModelSerializer):

    class Meta:
        model = RegistryRegion
        fields = '__all__'


class RegionSerializer(ModelSerializer):

    class ProvinceSerializer(ModelSerializer):

        class Meta:
            model = RegistryProvince
            fields = ('id', 'name')

    province = ProvinceSerializer(many=True, read_only=True)

    class Meta:
        model = RegistryRegion
        fields = ('id', 'name', 'province')
