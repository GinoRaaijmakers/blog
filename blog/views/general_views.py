from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def index(request: HttpRequest) -> HttpResponse:
    """View function for home page of site."""
    return render(request, "example_blog/index.html")
