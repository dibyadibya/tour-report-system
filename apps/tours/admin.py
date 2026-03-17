from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse

from .models import Officer, Tour


@admin.register(Officer)
class OfficerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "designation")


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):

    list_display = ("id", "officer", "date", "destination", "kms", "download_report")

    def download_report(self, obj):

        url = reverse("download_report", args=[obj.id])

        return format_html(
            '<a class="button" href="{}">Download</a>',
            url
        )

    download_report.short_description = "Report"