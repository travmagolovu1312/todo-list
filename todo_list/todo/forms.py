from django import forms
from todo.models import Task

DATETIME_FORMAT = "%Y-%m-%dT%H:%M"


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["content", "deadline", "tags"]
        widgets = {
            "content": forms.Textarea(attrs={"rows": 3, "class": "form-control"}),
            "deadline": forms.DateTimeInput(
                attrs={"type": "datetime-local", "class": "form-control"},
                format=DATETIME_FORMAT,
            ),
            "tags": forms.CheckboxSelectMultiple,
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["deadline"].input_formats = [DATETIME_FORMAT]
