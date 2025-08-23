from django.contrib import admin

from .models import Janr, Books, Author

admin.site.register(Janr)
admin.site.register(Books)
admin.site.register(Author)