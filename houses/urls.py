from django.urls import path
from .views import TaskCreateView, TaskDeleteView, TaskDetailView, TaskListView, TaskUpdateView

app_name = 'houses'

urlpatterns = [
    path('', TaskListView.as_view(), name='task_list'),
    path('tasks/create/', TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/', TaskDetailView.as_view(), name='task_detail'),
    path('tasks/<int:pk>/edit/', TaskUpdateView.as_view(), name='task_update'),
    path('tasks/<int:pk>/delete/', TaskDeleteView.as_view(), name='task_delete'),
]
