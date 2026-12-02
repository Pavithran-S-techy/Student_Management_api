from django.urls import path

from . views import StudentListCreateAPIView,StudentRetrieveUpdateDestroyView

urlpatterns = [

    path('students/',StudentListCreateAPIView.as_view()),
    
    path('students/<int:pk>/',StudentRetrieveUpdateDestroyView.as_view())

]