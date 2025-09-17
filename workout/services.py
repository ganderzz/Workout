from django.db import models


class WorkoutManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_archived=False).order_by("category")
