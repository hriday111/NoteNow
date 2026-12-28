from django.contrib import admin

from .models import Category, Note, Tag

admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Note)
