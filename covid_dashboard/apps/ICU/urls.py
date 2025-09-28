from .views import HospitalViewSet, HospitalDataViewSet, HospitalCreateView
from rest_framework.routers import DefaultRouter
from django.urls import path

router = DefaultRouter()
router.register(r'hospital', HospitalViewSet, basename='hospital')
router.register(r'hospital_data', HospitalDataViewSet, basename='hospital_data')

urlpatterns = [
    path('hospital/create/multiple/', HospitalCreateView.as_view()),
]

urlpatterns += router.urls