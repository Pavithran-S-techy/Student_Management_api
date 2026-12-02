from django.urls import path

from .views import RegistrationAPIView

from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('register/', RegistrationAPIView.as_view()),
    path('login/', obtain_auth_token),
]