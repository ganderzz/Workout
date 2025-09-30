from django import forms

from workout.models import WorkoutCategories, Workout, Routine


class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ("name", "category", "link", "image")

    name = forms.CharField(
        empty_value="Enter the workout name", min_length=4, label="Name"
    )
    category = forms.ChoiceField(choices=WorkoutCategories.choices, label="Category")
    image = forms.ImageField(label="Image", required=False)
    link = forms.CharField(
        empty_value="Enter link to the workout video",
        label="Link",
        required=False,
    )


class RoutineForm(forms.ModelForm):
    class Meta:
        model = Routine
        fields = ("name", "workouts", "start_date", "repeat_every")

    name = forms.CharField(
        empty_value="Enter the routine name", min_length=4, label="Name"
    )
    workouts = forms.ModelMultipleChoiceField(
        queryset=Workout.objects.none(),
        widget=forms.CheckboxSelectMultiple,
        label="Workouts",
        required=False,
    )
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"}), label="Start Date"
    )
    repeat_every = forms.IntegerField(
        min_value=1,
        max_value=365,
        label="Repeat Every (days)",
        help_text="How many days between routine repetitions",
    )

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        if user:
            self.fields["workouts"].queryset = Workout.objects.filter(user=user)
