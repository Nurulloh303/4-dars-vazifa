from django.urls import path
from .views import home, janr_by_books, book_detail, author_detail

urlpatterns = [
    path('', home, name='home'),
    path('janr/<int:janr_id>/', janr_by_books, name='by_janr'),
    path('book/<int:pk>/', book_detail, name='by_book'),
    path('author/<int:pk>/', author_detail, name='author_detail'),

]