from django.shortcuts import render

from rest_framework.generics import CreateAPIView

from rest_framework.permissions import AllowAny

from rest_framework.response import Response

from rest_framework import status

from .models import User

from .serializers import RegistrationSerializer

# Create your views here.

class RegistrationAPIView(CreateAPIView):

    queryset = User.objects.all()

    serializer_class = RegistrationSerializer

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            User.objects.create_user(
                username=serializer.validated_data['username'],
                email=serializer.validated_data['email'],
                password=serializer.validated_data['password']
            )


            data = {"msg" : "User registration successfull"}

            return Response(data,status=200)

        return Response(serializer.errors,status=400)