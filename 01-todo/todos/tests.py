from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Todo


class TodoViewsTests(TestCase):
    def setUp(self):
        self.todo = Todo.objects.create(
            title="Sample",
            description="Test item",
            due_date=date.today(),
        )

    def test_list_view(self):
        response = self.client.get(reverse("todos:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Sample")

    def test_add_todo(self):
        response = self.client.post(
            reverse("todos:add"),
            {"title": "New", "description": "Desc", "due_date": "", "resolved": ""},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Todo.objects.filter(title="New").exists())

    def test_toggle_resolved(self):
        self.assertFalse(self.todo.resolved)
        response = self.client.post(reverse("todos:toggle", args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertTrue(self.todo.resolved)

    def test_edit_todo(self):
        response = self.client.post(
            reverse("todos:edit", args=[self.todo.pk]),
            {"title": "Updated", "description": "Updated desc", "due_date": "", "resolved": "on"},
        )
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, "Updated")
        self.assertTrue(self.todo.resolved)

    def test_delete_todo(self):
        response = self.client.post(reverse("todos:delete", args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Todo.objects.filter(pk=self.todo.pk).exists())
