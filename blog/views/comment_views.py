from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from ..models import Comment


def comment_get_all(request: HttpRequest) -> HttpResponse:
    """View function for comments page of site."""
    comments = get_object_or_404(Comment).order_by("-date_added")
    context = {"comments": comments}
    return render(request, "example_blog/comments.html", context)


def comment_get(request: HttpRequest, comment_id: int) -> HttpResponse:
    """View function for a single comment and its comments."""
    comment = get_object_or_404(Comment, id=comment_id)
    return render(request, "example_blog/comment.html", {"comment": comment})


@login_required
def comment_create(request: HttpRequest) -> HttpResponse:
    pass


@login_required
def comment_edit(request: HttpRequest, comment_id: int) -> HttpResponse:
    pass


@login_required
def comment_delete(request: HttpRequest, comment_id: int) -> HttpResponse:
    pass
