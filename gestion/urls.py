from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    path('', views.ProyectoListView.as_view(), name='home'),
    path('proyecto/nuevo/', views.ProyectoCreateView.as_view(), name='proyecto_create'),
    path('proyecto/<int:pk>/', views.ProyectoDetailView.as_view(), name='proyecto_detail'),
    path('proyecto/<int:pk>/editar/', views.ProyectoUpdateView.as_view(), name='proyecto_update'),
    path('proyecto/<int:pk>/eliminar/', views.ProyectoDeleteView.as_view(), name='proyecto_delete'),
    
    path('proyecto/<int:proyecto_id>/tarea/nueva/', views.TareaCreateView.as_view(), name='tarea_create'),
    path('tarea/<int:pk>/editar/', views.TareaUpdateView.as_view(), name='tarea_update'),
    path('tarea/<int:pk>/eliminar/', views.TareaDeleteView.as_view(), name='tarea_delete'),
]
