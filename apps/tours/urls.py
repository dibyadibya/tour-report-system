from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OfficerViewSet, TourViewSet, generate_report

router = DefaultRouter()

router.register("officers", OfficerViewSet)
router.register("tours", TourViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("download-report/<int:tour_id>/", generate_report, name="download_report"),
]