# Здесь можно зарегистрировать модели в панели администратора.
from django.contrib import admin

from .models import Category, Location, Post, Comment

admin.site.empty_value_display = 'Не задано'


class PostInline(admin.TabularInline):
    model = Post
    extra = 0


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0


class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'description',
        'is_published'
    )
    list_editable = (
        'is_published',
    )
    list_filter = ('is_published',)
    search_fields = ('title',)
    inlines = [
        PostInline,
    ]


class PostAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'author',
        'title',
        'text',
        'is_published',
        'category',
        'location',
        'pub_date'
    )
    list_editable = (
        'is_published',
        'location',
        'category',
    )
    search_fields = ('title',)
    list_filter = ('is_published',)
    list_display_links = ('title', 'id')
    inlines = [
        CommentInline,
    ]


class CommentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'author',
        'text',
        'is_published',
        'created_at'
    )
    list_editable = (
        'is_published',
    )
    search_fields = ('text',)
    list_filter = ('is_published',)


class LocationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'is_published'
    )
    list_editable = (
        'is_published',
    )
    search_fields = ('name',)
    inlines = [
        PostInline,
    ]


admin.site.register(Post, PostAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Location, LocationAdmin)
