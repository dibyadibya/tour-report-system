from django.db import models


class Officer(models.Model):

    name = models.CharField(max_length=200)
    designation = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Tour(models.Model):

    officer = models.ForeignKey(
        Officer,
        on_delete=models.CASCADE,
        related_name="tours"
    )

    date = models.DateField()

    start_location = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)

    purpose = models.TextField()

    kms = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.destination} - {self.date}"