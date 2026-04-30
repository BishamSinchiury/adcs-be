from django.urls import path
from .views import register_view, login_view, logout_view, get_csrf_token

urlpatterns = [
    path('csrf/', get_csrf_token),      # GET this to receive the csrftoken cookie
    path('register/', register_view),
    path('login/', login_view),
    path('logout/', logout_view),
]