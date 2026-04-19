from django.contrib import admin
from django.urls import path
from calculator.views import home_view, recipe_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('<str:dish>/', recipe_view, name='recipe'),
]