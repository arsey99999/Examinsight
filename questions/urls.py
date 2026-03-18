from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import QuestionViewSet, HomeView

router = DefaultRouter()
router.register(r'', QuestionViewSet, basename='question')

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('api/', include(router.urls)),
]
