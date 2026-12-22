from django.test import TestCase
from django.urls import reverse
from .models import Note


class NoteModelTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title='Test Note',
            content='This is a test sticky note.',
        )

    def test_note_has_title(self):
        self.assertEqual(self.note.title, 'Test Note')

    def test_note_has_content(self):
        self.assertEqual(self.note.content, 'This is a test sticky note.')

    def test_note_str_representation(self):
        self.assertEqual(str(self.note), 'Test Note')

    def test_note_timestamps_are_set(self):
        self.assertIsNotNone(self.note.created_at)
        self.assertIsNotNone(self.note.updated_at)


class NoteViewTest(TestCase):
    def setUp(self):
        self.note = Note.objects.create(
            title='Sample Note',
            content='Sample content for testing views.',
        )

    def test_note_list_view(self):
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Sample Note')

    def test_note_detail_view(self):
        response = self.client.get(
            reverse('note_detail', args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Sample Note')
        self.assertContains(response, 'Sample content for testing views.')

    def test_note_create_view_get(self):
        response = self.client.get(reverse('note_create'))
        self.assertEqual(response.status_code, 200)

    def test_note_create_view_post(self):
        response = self.client.post(
            reverse('note_create'),
            {'title': 'New Note', 'content': 'Created by unit test.'},
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Note.objects.filter(title='New Note').exists())

    def test_note_update_view_post(self):
        response = self.client.post(
            reverse('note_update', args=[self.note.pk]),
            {'title': 'Updated Note', 'content': 'Updated content.'},
        )
        self.assertEqual(response.status_code, 302)
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, 'Updated Note')
        self.assertEqual(self.note.content, 'Updated content.')

    def test_note_delete_view_post(self):
        response = self.client.post(
            reverse('note_delete', args=[self.note.pk])
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())
