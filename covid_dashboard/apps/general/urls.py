from .views import RegionViewSet, RegionCreateAPIView, RegionMultiCreateAPIView, ProvinceAPIView
from rest_framework.routers import DefaultRouter
from django.urls import path

router = DefaultRouter()
router.register(r'region', RegionViewSet, basename='region')

#comment this urls while no token auth is active
urlpatterns = [
    #path('provinces/create/multiple/', ProvinceAPIView.as_view()),
    #path('region/list-create/', RegionCreateAPIView.as_view()),
    #path('region/create/multiple', RegionMultiCreateAPIView.as_view())
]

urlpatterns += router.urls