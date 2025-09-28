from django.shortcuts import render
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import HospitalSerializer, HospitalDataSerializer
from .models import HospitalData, Hospital
from apps.general.models import QueryDateRegistry
from django.utils.timezone import datetime, timedelta
from django.utils.dateparse import parse_date

from django.core.exceptions import ObjectDoesNotExist

# Create your views here.


class HospitalCreateView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data
        serializer = HospitalSerializer(data=data, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_200_OK)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class HospitalViewSet(ReadOnlyModelViewSet):
    serializer_class = HospitalSerializer

    def get_queryset(self):
        return Hospital.objects.all()


class HospitalDataViewSet(ReadOnlyModelViewSet):
    serializer_class = HospitalDataSerializer

    def get_queryset(self):

        try:
            query_date = QueryDateRegistry.objects.get(date=datetime.now())
            query_date.count = query_date.count + 1
            query_date.save()
        except QueryDateRegistry.DoesNotExist:
            QueryDateRegistry.objects.create(count=1)

        region = self.request.query_params['region']
        province = self.request.query_params['province']

        if 'date' in self.request.query_params:
            query_date = self.request.query_params['date']
        else:
            query_date = datetime.today()

        verified_date = parse_date(query_date)
        query_count = HospitalData.objects.filter(registry_date=verified_date).count()

        if query_count == 0:
            verified_date = verified_date - timedelta(days=1)
            query_count = HospitalData.objects.filter(registry_date=verified_date).count()

            if query_count == 0:
                verified_date = verified_date - timedelta(days=1)
                query_count = HospitalData.objects.filter(registry_date=verified_date).count()

                if query_count == 0:
                    return HospitalData.objects.filter(registry_date=verified_date)

        if int(province) == 0:
            return HospitalData.objects.select_related('hospital').filter(hospital__region=region,
                                                                          registry_date=verified_date).order_by('-cz_available', '-ncz_available')
        else:
            return HospitalData.objects.select_related('hospital').filter(hospital__region=region,
                                                                          hospital__province=province,
                                                                          registry_date=verified_date).order_by('-cz_available', '-ncz_available')