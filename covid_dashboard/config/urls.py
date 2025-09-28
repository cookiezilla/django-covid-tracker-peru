"""config URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
#import sys
#sys.path.append("..")   # Adds higher directory to python modules path.


from django.contrib import admin
from django.urls import path, include
from apps.general import urls as general_urls
from apps.ICU import urls as icu_urls

urlpatterns = [
    path('random_admin_url_covid/', admin.site.urls),
    path('api/general/', include(general_urls.urlpatterns)),
    path('api/icu/', include(icu_urls.urlpatterns))
]
