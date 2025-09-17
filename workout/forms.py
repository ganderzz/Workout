from django import forms

from workout.models import WorkoutCategories, Workout


class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ("name", "category", "link")

    name = forms.CharField(
        empty_value="Enter the workout name", min_length=4, label="Name"
    )
    category = forms.ChoiceField(choices=WorkoutCategories.choices, label="Category")
    link = forms.CharField(
        empty_value="Enter link to the workout video",
        label="Link",
        required=False,
    )
