from django.urls import path
from .views import home,task,task_add,task_delete,task_detail,task_update
urlpatterns = [
    path('', home, name='home'),
    path('task/', task, name='task'),
    path('task_add/', task_add, name='task_add'),
    path('task/<int:pk>/', task_detail, name='task_detail'),
    path('task/<int:pk>/update/', task_update, name='task_update'),
    path('task/<int:pk>/delete/', task_delete, name='task_delete'),
]