from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'users', views.UserViewSet, basename='user')
router.register(r'audio-files', views.AudioFileViewSet, basename='audiofile')

urlpatterns = [
    path('', views.index, name='index'),
    path('user/<int:user_id>/', views.user_detail, name='user_detail'),
    path('api-test/', views.api_test, name='api_test'),
    
    path('', include(router.urls)),
]
