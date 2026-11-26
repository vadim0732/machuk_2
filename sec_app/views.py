from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Request, Service
from .forms import RequestForm, MyRegistrationForm

def main_view(request):
    return render(request, 'base.html')

class ServicesListView(ListView):
    model = Service
    template_name = 'services.html'
    context_object_name = 'services'
    paginate_by = 3 

class MyRegistrationView(CreateView):
    form_class = MyRegistrationForm
    template_name = "registration.html"
    success_url = reverse_lazy('login')

class ProfileView(LoginRequiredMixin, ListView):
    model = Request
    template_name = 'profile.html'
    context_object_name = 'requests'
    login_url = 'login'

    def get_queryset(self):
        return Request.objects.filter(user=self.request.user)

class CreateRequestView(LoginRequiredMixin, CreateView):
    model = Request
    form_class = RequestForm
    template_name = 'request_form.html'
    success_url = reverse_lazy('profile')
    login_url = 'login'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)