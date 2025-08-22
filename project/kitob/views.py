from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from .models import Janr, Books


def home(request: HttpRequest):
    janres = Janr.objects.all()
    books = Books.objects.all()

    context = {
        'janres': janres,
        'books': books
    }

    return render(request, 'kitob/index.html', context)

def janr_by_books(request, janr_id: int):
    books = Books.objects.filter(janr_id=janr_id)
    janres = Janr.objects.all()


    context = {
        'books': books,
        'janres': janres
    }

    return render(request, 'kitob/index.html', context)