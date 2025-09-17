from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.contrib.auth import logout
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from workout.forms import WorkoutForm
from workout.models import Workout


def logout_view(request: HttpRequest):
    logout(request)
    return HttpResponseRedirect(reverse("homepage"))


class HomeView(View):
    def get(self, request: HttpRequest):
        if not self.request.user.is_authenticated:
            return redirect(reverse("login"))
        return render(request, "index.html")


class WorkoutView(View, LoginRequiredMixin):
    query_set = Workout.objects.order_by("category", "created_at")

    def get_queryset(self):
        # Get the default queryset
        queryset = super().get_queryset()

        if self.request.user.is_authenticated:
            queryset = queryset.filter(user=self.request.user)

        return queryset

    def get(self, request: HttpRequest, **kwargs):
        if "workout_id" in kwargs:
            return render(
                request,
                "workout.html",
                {"workout": self.query_set.filter(id=kwargs["workout_id"]).first()},
            )
        return render(request, "workouts.html", {"workouts": self.query_set.all()})

    def post(self, request: HttpRequest):
        name = request.POST.get("name", None)
        category = request.POST.get("category", None)
        link = request.POST.get("link", None)

        if not name:
            raise ValueError("Invalid name.")
        if not category:
            raise ValueError("Invalid category.")

        Workout.objects.create(
            name=name, category=category, link=link, user=request.user
        )
        return redirect(reverse("workouts"))

    def delete(self, request: HttpRequest, workout_id: int):
        self.query_set.filter(id=workout_id).delete()

        return HttpResponse(status=200)


class CreateWorkoutView(LoginRequiredMixin, View):
    def get(self, request: HttpRequest):
        return render(request, "create-workout.html", {"form": WorkoutForm()})
