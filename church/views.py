from django.shortcuts import render

# Create your views here.
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView

from .models import Member, Department, Council, Project, Donation, Photo, SiteSetting
from .forms import MemberForm, DepartmentForm, CouncilForm, ProjectForm, DonationForm, PhotoForm

class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['projects'] = Project.objects.order_by('-id')[:3]
        ctx['photos'] = Photo.objects.order_by('-id')[:6]
        ctx['members_count'] = Member.objects.count()
        return ctx

class AboutView(TemplateView):
    template_name = 'about.html'

class TransferGuideView(TemplateView):
    template_name = 'transfer_guide.html'

class LoginViewCustom(LoginView):
    template_name = 'registration/login.html'

class LogoutViewCustom(LogoutView):
    next_page = '/'

# Members CRUD
class MemberList(ListView): model = Member
class MemberDetail(DetailView): model = Member
class MemberCreate(LoginRequiredMixin, CreateView):
    model = Member; form_class = MemberForm; success_url = reverse_lazy('member_list')
class MemberUpdate(LoginRequiredMixin, UpdateView):
    model = Member; form_class = MemberForm; success_url = reverse_lazy('member_list')
class MemberDelete(LoginRequiredMixin, DeleteView):
    model = Member; success_url = reverse_lazy('member_list')

# Department CRUD
class DepartmentList(ListView): model = Department
class DepartmentDetail(DetailView): model = Department
class DepartmentCreate(LoginRequiredMixin, CreateView):
    model = Department; form_class = DepartmentForm; success_url = reverse_lazy('department_list')
class DepartmentUpdate(LoginRequiredMixin, UpdateView):
    model = Department; form_class = DepartmentForm; success_url = reverse_lazy('department_list')
class DepartmentDelete(LoginRequiredMixin, DeleteView):
    model = Department; success_url = reverse_lazy('department_list')

# Council CRUD
class CouncilList(ListView): model = Council
class CouncilDetail(DetailView): model = Council
class CouncilCreate(LoginRequiredMixin, CreateView):
    model = Council; form_class = CouncilForm; success_url = reverse_lazy('council_list')
class CouncilUpdate(LoginRequiredMixin, UpdateView):
    model = Council; form_class = CouncilForm; success_url = reverse_lazy('council_list')
class CouncilDelete(LoginRequiredMixin, DeleteView):
    model = Council; success_url = reverse_lazy('council_list')

# Project CRUD
class ProjectList(ListView): model = Project
class ProjectDetail(DetailView): model = Project
class ProjectCreate(LoginRequiredMixin, CreateView):
    model = Project; form_class = ProjectForm; success_url = reverse_lazy('project_list')
class ProjectUpdate(LoginRequiredMixin, UpdateView):
    model = Project; form_class = ProjectForm; success_url = reverse_lazy('project_list')
class ProjectDelete(LoginRequiredMixin, DeleteView):
    model = Project; success_url = reverse_lazy('project_list')

# Donation CRUD
class DonationList(ListView): model = Donation
class DonationDetail(DetailView): model = Donation
class DonationCreate(LoginRequiredMixin, CreateView):
    model = Donation; form_class = DonationForm; success_url = reverse_lazy('donation_list')
class DonationUpdate(LoginRequiredMixin, UpdateView):
    model = Donation; form_class = DonationForm; success_url = reverse_lazy('donation_list')
class DonationDelete(LoginRequiredMixin, DeleteView):
    model = Donation; success_url = reverse_lazy('donation_list')

# Photo CRUD
class PhotoList(ListView): model = Photo
class PhotoDetail(DetailView): model = Photo
class PhotoCreate(LoginRequiredMixin, CreateView):
    model = Photo; form_class = PhotoForm; success_url = reverse_lazy('photo_list')
class PhotoUpdate(LoginRequiredMixin, UpdateView):
    model = Photo; form_class = PhotoForm; success_url = reverse_lazy('photo_list')
class PhotoDelete(LoginRequiredMixin, DeleteView):
    model = Photo; success_url = reverse_lazy('photo_list')
