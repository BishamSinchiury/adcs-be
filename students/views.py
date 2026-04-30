from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Student, Class, Course
from .serializers import StudentSerializer, ClassSerializer, CourseSerializer


class CourseViewSet(viewsets.ModelViewSet):
    # Queryset tells what data to fetch
    queryset = Course.objects.all()

    # Serializer to convert data
    serializer_class = CourseSerializer

    # Only logged-in users can access
    permission_classes = [IsAuthenticated]


class ClassViewSet(viewsets.ModelViewSet):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer
    permission_classes = [IsAuthenticated]


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]