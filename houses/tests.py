from django.test import TestCase
from django.core.exceptions import ValidationError
from django.urls import reverse
from .models import Task


class TaskModelTest(TestCase):
    def test_task_title_cannot_be_empty(self):
        task = Task(title='   ', description='Описание', status=Task.Status.NEW)

        with self.assertRaises(ValidationError):
            task.full_clean()


class TaskViewTest(TestCase):
    def setUp(self):
        self.task_new = Task.objects.create(
            title='Первая задача',
            description='Описание 1',
            status=Task.Status.NEW,
        )
        self.task_done = Task.objects.create(
            title='Вторая задача',
            description='Описание 2',
            status=Task.Status.DONE,
        )

    def test_task_list_page_opens(self):
        response = self.client.get(reverse('houses:task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Первая задача')
        self.assertContains(response, 'Вторая задача')

    def test_task_list_filter_by_status(self):
        response = self.client.get(reverse('houses:task_list'), {'status': Task.Status.DONE})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Вторая задача')
        self.assertNotContains(response, 'Первая задача')

    def test_create_task(self):
        response = self.client.post(
            reverse('houses:task_create'),
            {
                'title': 'Новая задача',
                'description': 'Текст',
                'status': Task.Status.IN_PROGRESS,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Task.objects.filter(title='Новая задача').exists())

