from django.urls import path, include
from django.contrib.auth import views as auth_views

from workout.views import HomeView, WorkoutView, CreateWorkoutView, logout_view

urlpatterns = [
    path("", HomeView.as_view(), name="homepage"),
    path("workouts/", WorkoutView.as_view(), name="workouts"),
    path("workouts/<int:workout_id>/", WorkoutView.as_view(), name="workout"),
    path("workouts/create/", CreateWorkoutView.as_view(), name="create-workout"),
    path("logout/", logout_view, name="logout"),
    path("accounts/", include("django.contrib.auth.urls"), name="accounts"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
]
