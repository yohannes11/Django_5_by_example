from django.contrib import admin
from .models import Subject, Course, Module, Video, Text, Image, File
@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug']
    prepopulated_fields = {'slug': ('title',)}
class ModuleInline(admin.StackedInline):
    model = Module
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'subject', 'created']
    list_filter = ['created', 'subject']
    search_fields = ['title', 'overview']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ModuleInline]

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'created', 'url']
    list_filter = ['created']
    search_fields = ['title', 'url']

@admin.register(Text)
class TextAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'created']
    list_filter = ['created']
    search_fields = ['title']

@admin.register(Image)
class ImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'created']
    list_filter = ['created']
    search_fields = ['title']

@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'created']
    list_filter = ['created']
    search_fields = ['title']