from app import settings
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.conf.urls.static import static

from workout.views import (
    HomeView,
    RoutineView,
    WorkoutView,
    CreateWorkoutView,
    CreateRoutineView,
    logout_view,
)

urlpatterns = [
    path("", HomeView.as_view(), name="homepage"),
    path("workouts/", WorkoutView.as_view(), name="workouts"),
    path("workouts/<int:workout_id>/", WorkoutView.as_view(), name="workout"),
    path("workouts/create/", CreateWorkoutView.as_view(), name="create-workout"),
    path("routines/", RoutineView.as_view(), name="routines"),
    path("routines/<int:routine_id>/", RoutineView.as_view(), name="routine"),
    path("routines/create/", CreateRoutineView.as_view(), name="create-routine"),
    path("logout/", logout_view, name="logout"),
    path("accounts/", include("django.contrib.auth.urls"), name="accounts"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
