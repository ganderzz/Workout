from django.contrib import admin

from workout.models import Workout


class WorkoutAdmin(admin.ModelAdmin):
    fields = (
        "name",
        "category",
        "link",
    )
    list_display = (
        "name",
        "category",
    )

    def get_queryset(self, request):
        return super().get_queryset(request).order_by("category", "created_at")


admin.site.register(Workout, WorkoutAdmin)
