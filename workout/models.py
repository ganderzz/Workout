from django.db import models
from django.contrib.auth import get_user_model

from workout.services import WorkoutManager


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    is_archived = models.BooleanField(
        default=False, help_text="Disables the model", db_index=True
    )

    class Meta:
        abstract = True


class WorkoutCategories(models.TextChoices):
    TRICEPS = ("TRICEPS",)
    BICEPS = ("BICEPS",)
    CHEST = ("CHEST",)
    ABS = ("ABS",)
    CALVES = ("CALVES",)
    QUADS = ("QUADS",)


class Workout(BaseModel):
    objects = WorkoutManager()

    name = models.CharField(max_length=50)
    category = models.CharField(choices=WorkoutCategories.choices, db_index=True)
    link = models.CharField(blank=True)
    image = models.ImageField(blank=True, upload_to="workout_images/")
    user = models.ForeignKey(
        to=get_user_model(),
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f"{self.name} ({self.category})"

    class Meta:
        unique_together = (
            "name",
            "category",
        )


class Routine(BaseModel):
    name = models.CharField(max_length=50)
    workouts = models.ManyToManyField(to=Workout)
    user = models.ForeignKey(to=get_user_model(), on_delete=models.CASCADE)
    start_date = models.DateField()
    repeat_every = models.IntegerField(
        default=7,
        help_text="Sets how many days from the start date the routine will repeat.",
    )

    def __str__(self):
        return f"{self.name}"
