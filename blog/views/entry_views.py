from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from ..models import Entry


def entry_get_all(request: HttpRequest) -> HttpResponse:
    """View function for entries page of site."""
    entries = get_object_or_404(Entry).order_by("-date_added")
    context = {"entries": entries}
    return render(request, "example_blog/entries.html", context)


def entry_get(request: HttpRequest, entry_id: int) -> HttpResponse:
    """View function for a single entry and its comments."""
    entry = get_object_or_404(Entry, id=entry_id)
    comments = entry.comment_set.order_by("-date_added")
    context = {"entry": entry, "comments": comments}
    return render(request, "example_blog/entry.html", context)


@login_required
def entry_create(request: HttpRequest) -> HttpResponse:
    pass


@login_required
def entry_edit(request: HttpRequest, entry_id: int) -> HttpResponse:
    pass


@login_required
def entry_delete(request: HttpRequest, entry_id: int) -> HttpResponse:
    pass
