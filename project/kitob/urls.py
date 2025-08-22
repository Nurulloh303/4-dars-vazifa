from django.urls import path
from .views import home, janr_by_books

urlpatterns = [
    path('', home, name='home'),
    path('janr/<int:janr_id>/', janr_by_books, name='by_janr'),
]