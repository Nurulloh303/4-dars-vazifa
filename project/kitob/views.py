from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from .models import Janr, Books, Author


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

def book_detail(request, pk: int):
    book = Books.objects.get(pk=pk)
    janres = Janr.objects.all()

    context = {
        'book': book,
        'janres': janres
    }

    return render(request, 'kitob/detail.html', context)


def author_detail(request, pk: int):
    author = Author.objects.get(pk=pk)
    books = Books.objects.filter(author=author)
    janres = Janr.objects.all()

    context = {
        'author': author,
        'books': books,
        'janres': janres
    }
    return render(request, 'kitob/author_detail.html', context)