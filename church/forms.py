from django import forms
from .models import Member, Department, Council, Project, Donation, Photo

class DateInput(forms.DateInput):
    input_type = 'date'

class MemberForm(forms.ModelForm):
    class Meta:
        model = Member
        fields = '__all__'
        widgets = {'date_of_birth': DateInput(), 'baptism_date': DateInput(), 'join_date': DateInput()}

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = '__all__'

class CouncilForm(forms.ModelForm):
    class Meta:
        model = Council
        fields = '__all__'

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = '__all__'
        widgets = {'start_date': DateInput()}

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = '__all__'

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = '__all__'
