from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Author, Book, Category

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "bio")

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "price", "author")
    list_filter = ("author", "categories")
    search_fields = ("title", "author__name")

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
