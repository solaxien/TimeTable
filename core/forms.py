from django import forms


class TemplateGenerationForm(forms.Form):
    department = forms.CharField(
        label="Department / School",
        max_length=120,
        initial="SoCSE",
    )
    academic_year = forms.CharField(max_length=20, initial="2026-27")
    semester = forms.ChoiceField(choices=[(str(i), str(i)) for i in range(1, 9)])
    blank_rows = forms.IntegerField(
        label="Number of blank rows to generate",
        min_value=10,
        max_value=500,
        initial=100,
    )
    include_work_hours = forms.BooleanField(
        label="Include Work Hours sheet",
        required=False,
        initial=True,
    )
