from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from ..forms import TopicForm
from ..models import Topic


def topic_get_all(request: HttpRequest) -> HttpResponse:
    """View function for topics page of site."""
    topics = Topic.objects.order_by("date_added")
    context = {"topics": topics}
    return render(request, "example_blog/topics.html", context)


def topic_get(request: HttpRequest, topic_id: int) -> HttpResponse:
    """View function for a single topic and its entries."""
    topic = get_object_or_404(Topic, id=topic_id)
    entries = topic.entry_set.order_by("-date_added")
    context = {"topic": topic, "entries": entries}
    return render(request, "example_blog/topic.html", context)


@login_required
def topic_get_my_topics(request: HttpRequest) -> HttpResponse:
    """View function for topics page of site."""
    topics = Topic.objects.filter(owner=request.user).order_by("date_added")
    context = {"topics": topics}
    return render(request, "example_blog/my_topics.html", context)


@login_required
def topic_create(request: HttpRequest) -> HttpResponse:
    """View function for creating a new topic."""
    if request.method != "POST":
        form = TopicForm()
    else:
        form = TopicForm(data=request.POST)
        if form.is_valid():
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            messages.success(request, "Topic created successfully.")
            return redirect("blog:my_topics")
        else:
            messages.error(request, "Please correct the error below.")

    context = {"form": form}
    return render(request, "example_blog/topic_create.html", context)


@login_required
def topic_edit(request: HttpRequest, topic_id: int) -> HttpResponse:
    """View function for editing an existing topic."""

    topic = get_object_or_404(Topic, id=topic_id)

    if topic.owner != request.user:
        messages.error(request, "You do not have permission to edit this topic.")
        return redirect("blog:my_topics")

    if request.method != "POST":
        form = TopicForm(instance=topic)
    else:
        form = TopicForm(instance=topic, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Topic updated successfully.")
            return redirect("blog:my_topics")
        else:
            messages.error(request, "Please correct the error below.")

    context = {"topic": topic, "form": form}
    return render(request, "example_blog/topic_edit.html", context)


@login_required
def topic_delete(request: HttpRequest, topic_id: int) -> HttpResponse:
    pass
