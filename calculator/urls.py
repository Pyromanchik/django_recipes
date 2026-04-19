from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='omlet/')),  # ← редирект с / на /omlet/
    path('<str:dish>/', include('calculator.urls')),
]