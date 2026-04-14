from django.test import TestCase
from django.contrib.auth.models import User
from .models import Proyecto, Tarea
from django.urls import reverse

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.proyecto = Proyecto.objects.create(nombre='Proyecto 1', descripcion='Desc 1', creador=self.user)
        self.tarea = Tarea.objects.create(nombre='Tarea 1', proyecto=self.proyecto)

    def test_proyecto_creation(self):
        self.assertEqual(self.proyecto.nombre, 'Proyecto 1')
        self.assertEqual(self.proyecto.creador, self.user)
        self.assertEqual(str(self.proyecto), 'Proyecto 1')

    def test_tarea_creation(self):
        self.assertEqual(self.tarea.nombre, 'Tarea 1')
        self.assertEqual(self.tarea.estado, 'Pendiente')
        self.assertEqual(self.tarea.proyecto, self.proyecto)
        self.assertTrue('Tarea 1' in str(self.tarea))

class ViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.proyecto = Proyecto.objects.create(nombre='Proyecto Test', descripcion='Desc', creador=self.user)
        self.client.login(username='testuser', password='testpassword')

    def test_home_view_authenticated(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Proyecto Test')

    def test_home_view_unauthenticated(self):
        self.client.logout()
        response = self.client.get(reverse('home'))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('home')}")

    def test_create_proyecto(self):
        response = self.client.post(reverse('proyecto_create'), {'nombre': 'Nuevo Proy', 'descripcion': 'Desc'})
        self.assertRedirects(response, reverse('home'))
        self.assertEqual(Proyecto.objects.count(), 2)

    def test_unauthorized_access_to_project(self):
        other_user = User.objects.create_user(username='other', password='password')
        self.client.login(username='other', password='password')
        response = self.client.get(reverse('proyecto_detail', args=[self.proyecto.id]))
        # Should return 403 Forbidden due to UserPassesTestMixin
        self.assertEqual(response.status_code, 403)
