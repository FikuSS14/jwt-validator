from django.urls import path
from .views import JWTValidateView, IndexView

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('api/validate/', JWTValidateView.as_view(), name='jwt-validate'),
]