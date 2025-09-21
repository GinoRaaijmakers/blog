# type: ignore
"""Models for blog application."""

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import models


def validate_topic_length(value: str) -> None:
    """Validate the length of the text."""
    if len(value.strip()) < 3:
        raise ValidationError("Text is too short. Minimum length is 3 characters.")


def validate_text_length(value: str) -> None:
    """Validate the length of the text."""
    if len(value.strip()) < 3:
        raise ValidationError("Text is too short. Minimum length is 3 characters.")
    if len(value.strip()) > 10_000:
        raise ValidationError("Text is too long. Maximum length is 1000 characters.")


def validate_text_characters(value: str) -> None:
    """Validate that text contains only printable characters and spaces."""
    if not all(c.isprintable() or c.isspace() for c in value):
        raise ValidationError("Text can only contain printable characters and spaces.")


class Topic(models.Model):
    """A topic the user wants to learn about."""

    text = models.CharField(
        max_length=200,
        unique=True,
        validators=[validate_topic_length, validate_text_characters],
        help_text="Enter a topic (max 200 characters).",
    )
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="topics")

    class Meta:
        verbose_name_plural = "topics"

    def clean(self) -> None:
        super().clean()
        if self.text:
            self.text = self.text.strip().title()

    def __str__(self) -> str:
        return str(self.text)


class Entry(models.Model):
    """Something specific learned about a topic."""

    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="entries")
    text = models.TextField(
        validators=[validate_text_length, validate_text_characters],
        help_text="Enter your entry text.",
    )
    date_added = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="entries")

    class Meta:
        verbose_name_plural = "entries"
        ordering = ["-date_added"]

    def clean(self) -> None:
        super().clean()
        if self.topic and self.author and self.topic.owner != self.author:
            raise ValidationError("The author must be the owner of the topic.")

    def __str__(self) -> str:
        txt = str(self.text)
        return f"{txt[:50]}..." if len(txt) > 50 else txt


class Comment(models.Model):
    """A comment made on an entry."""

    entry = models.ForeignKey(Entry, on_delete=models.CASCADE, related_name="comments")
    text = models.TextField(
        validators=[validate_text_length, validate_text_characters],
        help_text="Enter your comment text.",
    )
    date_added = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")

    class Meta:
        verbose_name_plural = "comments"
        ordering = ["-date_added"]

    def __str__(self) -> str:
        txt = str(self.text)
        return f"{txt[:50]}..." if len(txt) > 50 else txt
