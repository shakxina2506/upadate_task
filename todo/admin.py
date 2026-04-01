from django.contrib import admin

from .forms import TodoForm
from .models import Todo
@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    form = TodoForm
    list_display = ['task', 'task_description','is_active']