from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import PrimaryModel, SecondaryModel, TertiaryModel
from .forms import PrimaryModelForm, SecondaryModelForm, TertiaryModelForm

def home(request):
    return render(request, 'myapp/home.html')

class PrimaryIndexView(LoginRequiredMixin, ListView):
    model = PrimaryModel
    template_name = 'myapp/primary_index.html'
    context_object_name = 'primary_models'

    def get_queryset(self):
        return PrimaryModel.objects.filter(user=self.request.user)

class PrimaryDetailView(LoginRequiredMixin, DetailView):
    model = PrimaryModel
    template_name = 'myapp/primary_detail.html'
    context_object_name = 'primary_model'

class PrimaryCreateView(LoginRequiredMixin, CreateView):
    model = PrimaryModel
    form_class = PrimaryModelForm
    template_name = 'myapp/primary_form.html'
    success_url = '/primary/'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class PrimaryUpdateView(LoginRequiredMixin, UpdateView):
    model = PrimaryModel
    form_class = PrimaryModelForm
    template_name = 'myapp/primary_form.html'
    success_url = '/primary/'

class PrimaryDeleteView(LoginRequiredMixin, DeleteView):
    model = PrimaryModel
    template_name = 'myapp/primary_confirm_delete.html'
    success_url = '/primary/'

class SecondaryIndexView(LoginRequiredMixin, ListView):
    model = SecondaryModel
    template_name = 'myapp/secondary_index.html'
    context_object_name = 'secondary_models'

class SecondaryDetailView(LoginRequiredMixin, DetailView):
    model = SecondaryModel
    template_name = 'myapp/secondary_detail.html'
    context_object_name = 'secondary_model'

class SecondaryCreateView(LoginRequiredMixin, CreateView):
    model = SecondaryModel
    form_class = SecondaryModelForm
    template_name = 'myapp/secondary_form.html'
    success_url = '/secondary/'

class SecondaryUpdateView(LoginRequiredMixin, UpdateView):
    model = SecondaryModel
    form_class = SecondaryModelForm
    template_name = 'myapp/secondary_form.html'
    success_url = '/secondary/'

class SecondaryDeleteView(LoginRequiredMixin, DeleteView):
    model = SecondaryModel
    template_name = 'myapp/secondary_confirm_delete.html'
    success_url = '/secondary/'

class TertiaryIndexView(LoginRequiredMixin, ListView):
    model = TertiaryModel
    template_name = 'myapp/tertiary_index.html'
    context_object_name = 'tertiary_models'

class TertiaryDetailView(LoginRequiredMixin, DetailView):
    model = TertiaryModel
    template_name = 'myapp/tertiary_detail.html'
    context_object_name = 'tertiary_model'

class TertiaryCreateView(LoginRequiredMixin, CreateView):
    model = TertiaryModel
    form_class = TertiaryModelForm
    template_name = 'myapp/tertiary_form.html'
    success_url = '/tertiary/'

class TertiaryUpdateView(LoginRequiredMixin, UpdateView):
    model = TertiaryModel
    form_class = TertiaryModelForm
    template_name = 'myapp/tertiary_form.html'
    success_url = '/tertiary/'

class TertiaryDeleteView(LoginRequiredMixin, DeleteView):
    model = TertiaryModel
    template_name = 'myapp/tertiary_confirm_delete.html'
    success_url = '/tertiary/'
