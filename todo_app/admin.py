from django.contrib import admin
from .models import Task, Category, Profile

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title','user','priority','completed','due_date','category','created_at')
    list_filter = ('priority','completed','category')
    search_fields = ('title','description','user__username')

admin.site.register(Category)
admin.site.register(Profile)
