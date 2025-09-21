from django import forms

from ..models import Topic


class TopicForm(forms.ModelForm):
    """Form for creating and updating topics."""

    class Meta:
        model = Topic
        fields = ["text"]
        labels = {"text": "Topic Name"}
        widgets = {"text": forms.TextInput(attrs={"placeholder": "Enter topic name", "class": "form-control"})}
