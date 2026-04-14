from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Proyecto, Tarea
from .forms import CustomUserCreationForm, ProyectoForm, TareaForm

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registro exitoso. ¡Bienvenido!')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

# -- Proyectos --

class ProyectoListView(LoginRequiredMixin, ListView):
    model = Proyecto
    template_name = 'gestion/proyecto_list.html'
    context_object_name = 'proyectos'
    
    def get_queryset(self):
        return Proyecto.objects.filter(creador=self.request.user).order_by('-fecha_creacion')

class ProyectoDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    model = Proyecto
    template_name = 'gestion/proyecto_detail.html'
    context_object_name = 'proyecto'

    def test_func(self):
        proyecto = self.get_object()
        return proyecto.creador == self.request.user or self.request.user.is_superuser
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tareas'] = self.object.tareas.all().order_by('estado', '-fecha_creacion')
        return context

class ProyectoCreateView(LoginRequiredMixin, CreateView):
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'gestion/proyecto_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        form.instance.creador = self.request.user
        messages.success(self.request, 'Proyecto creado exitosamente.')
        return super().form_valid(form)

class ProyectoUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'gestion/proyecto_form.html'

    def test_func(self):
        return self.get_object().creador == self.request.user

    def get_success_url(self):
        messages.success(self.request, 'Proyecto actualizado exitosamente.')
        return reverse_lazy('proyecto_detail', kwargs={'pk': self.object.pk})

class ProyectoDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Proyecto
    template_name = 'gestion/proyecto_confirm_delete.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.get_object().creador == self.request.user

# -- Tareas --

class TareaCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'gestion/tarea_form.html'

    def test_func(self):
        proyecto = get_object_or_404(Proyecto, pk=self.kwargs['proyecto_id'])
        return proyecto.creador == self.request.user

    def form_valid(self, form):
        proyecto = get_object_or_404(Proyecto, pk=self.kwargs['proyecto_id'])
        form.instance.proyecto = proyecto
        messages.success(self.request, 'Tarea creada exitosamente.')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('proyecto_detail', kwargs={'pk': self.kwargs['proyecto_id']})
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['proyecto'] = get_object_or_404(Proyecto, pk=self.kwargs['proyecto_id'])
        return context

class TareaUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'gestion/tarea_form.html'

    def test_func(self):
        return self.get_object().proyecto.creador == self.request.user

    def get_success_url(self):
        messages.success(self.request, 'Tarea actualizada exitosamente.')
        return reverse_lazy('proyecto_detail', kwargs={'pk': self.object.proyecto.pk})

class TareaDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Tarea
    template_name = 'gestion/tarea_confirm_delete.html'

    def test_func(self):
        return self.get_object().proyecto.creador == self.request.user

    def get_success_url(self):
        messages.success(self.request, 'Tarea eliminada exitosamente.')
        return reverse_lazy('proyecto_detail', kwargs={'pk': self.object.proyecto.pk})
