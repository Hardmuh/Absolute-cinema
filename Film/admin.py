from django.contrib import admin
from .models import *

@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ['title','year','description']
    list_filter = ['title','year','genres','description','price']
    search_fields = ['title','description','price']

@admin.register(genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']
    lsit_filter = ['name']