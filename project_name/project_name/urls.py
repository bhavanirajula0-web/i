from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('clickme/',views.shopping_page),
    path('home/',views.home_page),
    path('index/',views.fun_name)
]