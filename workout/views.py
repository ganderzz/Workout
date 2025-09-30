from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.contrib.auth import logout
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views import View
from django.core import serializers
from django.contrib.auth.mixins import LoginRequiredMixin

from workout.forms import WorkoutForm, RoutineForm
from workout.models import Routine, Workout


def logout_view(request: HttpRequest):
    logout(request)
    return HttpResponseRedirect(reverse("homepage"))


class HomeView(View):
    def get(self, request: HttpRequest):
        if not self.request.user.is_authenticated:
            return redirect(reverse("login"))

        return render(
            request,
            "index.html",
            {
                "routines": serializers.serialize(
                    "json",
                    Routine.objects.filter(user=request.user, is_archived=False).all(),
                )
            },
        )


class RoutineView(View, LoginRequiredMixin):
    query_set = Routine.objects.order_by("created_at").prefetch_related("workouts")

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return self.query_set.filter(user=self.request.user)
        return self.query_set.none()

    def get(self, request: HttpRequest, **kwargs):
        if "routine_id" in kwargs:
            routine = self.get_queryset().filter(id=kwargs["routine_id"]).first()
            if not routine:
                return HttpResponse(status=404)
            return render(request, "routine.html", {"routine": routine})

        routines = self.get_queryset()
        return render(request, "routines.html", {"routines": routines})

    def delete(self, request: HttpRequest, routine_id: int):
        routine = self.get_queryset().filter(id=routine_id).first()
        if routine:
            routine.delete()
        return HttpResponse(status=200)


class WorkoutView(View, LoginRequiredMixin):
    query_set = Workout.objects.order_by("category", "created_at")

    def get_queryset(self):
        # Get the default queryset
        queryset = super().get_queryset()

        if self.request.user.is_authenticated:
            queryset = queryset.filter(user=self.request.user)

        return self.query_set.none()

    def get(self, request: HttpRequest, **kwargs):
        if "workout_id" in kwargs:
            return render(
                request,
                "workout.html",
                {"workout": self.query_set.filter(id=kwargs["workout_id"]).first()},
            )
        return render(request, "workouts.html", {"workouts": self.query_set.all()})

    def post(self, request: HttpRequest):
        form = WorkoutForm(request.POST, request.FILES)
        if not form.is_valid():
            return render(request, "create-workout.html", {"form": form})

        instance = form.save(commit=False)
        instance.user = request.user
        instance.save()

        return redirect(reverse("workouts"))

    def delete(self, request: HttpRequest, workout_id: int):
        self.query_set.filter(id=workout_id).delete()

        return HttpResponse(status=200)


class CreateWorkoutView(LoginRequiredMixin, View):
    def get(self, request: HttpRequest):
        return render(
            request,
            "create-workout.html",
            {"form": WorkoutForm(initial={"user": request.user, "link": "https://"})},
        )


class CreateRoutineView(LoginRequiredMixin, View):
    def get(self, request: HttpRequest):
        return render(
            request,
            "create-routine.html",
            {"form": RoutineForm(user=request.user, initial={"repeat_every": 7})},
        )

    def post(self, request: HttpRequest):
        form = RoutineForm(request.POST, user=request.user)
        if not form.is_valid():
            return render(request, "create-routine.html", {"form": form})

        instance = form.save(commit=False)
        instance.user = request.user
        instance.save()
        form.save_m2m()  # Save many-to-many relationships

        return redirect(reverse("routines"))
