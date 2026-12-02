from django.shortcuts import render

# Create your views here.
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView

from . models import Student

from . serializers import StudentSerializer

from rest_framework.permissions import IsAuthenticated

from rest_framework.authentication import TokenAuthentication

class StudentListCreateAPIView(ListCreateAPIView):

    queryset=Student.objects.all()

    serializer_class = StudentSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

class StudentRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):

    queryset = Student.objects.all()

    serializer_class = StudentSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]