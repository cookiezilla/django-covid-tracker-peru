from django.shortcuts import render
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.generics import CreateAPIView, ListCreateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import RegistryRegion
from .serializers import RegionSerializer, RegionCreateSerializer, ProvinceCreateSerializer

# Create your views here.


class ProvinceAPIView(APIView):

    def post(self, request):

        provinces = request.data
        serializer = ProvinceCreateSerializer(data=provinces, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_200_OK)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class RegionMultiCreateAPIView(APIView):

    def post(self, request):

        regions = request.data
        serializer = RegionCreateSerializer(data=regions, many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(status=status.HTTP_200_OK)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class RegionCreateAPIView(ListCreateAPIView):
    serializer_class = RegionCreateSerializer
    queryset = RegistryRegion.objects.all()


class RegionViewSet(ReadOnlyModelViewSet):
    serializer_class = RegionSerializer

    def get_queryset(self):
        return RegistryRegion.objects.all()