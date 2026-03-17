from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from django.http import HttpResponse

from .models import Officer, Tour
from .serializers import OfficerSerializer, TourSerializer

from .services.template_engine import generate_report_text
from .utils.doc_generator import create_docx_report


class OfficerViewSet(viewsets.ModelViewSet):

    queryset = Officer.objects.all()
    serializer_class = OfficerSerializer


class TourViewSet(viewsets.ModelViewSet):

    queryset = Tour.objects.all()
    serializer_class = TourSerializer

    @action(detail=True, methods=["get"])
    def generate_report(self, request, pk=None):

        tour = self.get_object()
        officer = tour.officer

        # Generate official report text
        report_text = generate_report_text(tour)

        # Create DOCX file
        file_path = create_docx_report(officer, report_text)

        with open(file_path, "rb") as file:

            response = HttpResponse(
                file.read(),
                content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

            response['Content-Disposition'] = 'attachment; filename="tour_report.docx"'

            return response
def generate_report(request, tour_id):
  
    tour = Tour.objects.get(id=tour_id)
    officer = tour.officer

    report_text = generate_report_text(tour)

    file_path = create_docx_report(officer, report_text)

    with open(file_path, "rb") as file:

        response = HttpResponse(
            file.read(),
            content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

        response["Content-Disposition"] = 'attachment; filename="tour_report.docx"'

        return response