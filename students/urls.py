from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, ClassViewSet, CourseViewSet

# Router automatically creates routes for your ViewSets
router = DefaultRouter()

# Register each ViewSet with a URL prefix
router.register(r'students', StudentViewSet, basename='student')
router.register(r'classes', ClassViewSet, basename='class')
router.register(r'courses', CourseViewSet, basename='course')

urlpatterns = [
    # Include all router-generated URLs
    path('', include(router.urls)),
]