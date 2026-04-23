from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from .forms import TaskForm
from .models import Task


class TaskListView(ListView):
    model = Task
    template_name = 'houses/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.GET.get('status')
        valid_statuses = {choice[0] for choice in Task.Status.choices}

        if status in valid_statuses:
            queryset = queryset.filter(status=status)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status'] = self.request.GET.get('status', '')
        context['status_choices'] = Task.Status.choices
        return context


class TaskDetailView(DetailView):
    model = Task
    template_name = 'houses/task_detail.html'
    context_object_name = 'task'


class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'houses/task_form.html'
    success_url = reverse_lazy('houses:task_list')


class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'houses/task_form.html'

    def get_success_url(self):
        return reverse_lazy('houses:task_detail', kwargs={'pk': self.object.pk})


class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'houses/task_confirm_delete.html'
    success_url = reverse_lazy('houses:task_list')

