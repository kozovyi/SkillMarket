from django.db import models

class OrderStatus(models.TextChoices):
    planned = "Planned"
    in_process = "In process"
    finished = "Finished"
