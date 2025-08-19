from django.db import models

# Create your models here.
from django.db import models
from django.urls import reverse

class SiteSetting(models.Model):
    church_name = models.CharField(max_length=200, default="Mountain View SDA Church, Kantafu")
    location_text = models.TextField(blank=True, default="Kantafu, Kenya")
    gps_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    gps_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    paybill_number = models.CharField(max_length=50, blank=True, default="")
    paybill_name = models.CharField(max_length=100, blank=True, default="")
    treasurer_contact = models.CharField(max_length=100, blank=True, default="")
    transfer_guide = models.TextField(blank=True, default=(
        "1) Request a transfer letter from your current church clerk.\n"
        "2) The church board reviews and votes on the transfer.\n"
        "3) First reading and second reading are done in the new church.\n"
        "4) Upon approval, records are updated and member is welcomed."
    ))

    def __str__(self):
        return "Site Settings"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_solo(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class Member(models.Model):
    GENDER_CHOICES = [('M','Male'),('F','Female')]
    STATUS_CHOICES = [('ACTIVE','Active'),('TRANSFERRED','Transferred'),('DISCIPLINE','Under Discipline'),('VISITOR','Visitor')]
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    residence = models.CharField(max_length=200, blank=True)
    baptized = models.BooleanField(default=False)
    baptism_date = models.DateField(null=True, blank=True)
    join_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    photo = models.ImageField(upload_to='members/', null=True, blank=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse('member_detail', args=[str(self.id)])

class Department(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    head = models.ForeignKey(Member, null=True, blank=True, on_delete=models.SET_NULL, related_name='headed_departments')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('department_detail', args=[str(self.id)])

class Council(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    leader = models.ForeignKey(Member, null=True, blank=True, on_delete=models.SET_NULL, related_name='leading_councils')
    members = models.ManyToManyField(Member, blank=True, related_name='councils')

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('council_detail', args=[str(self.id)])

class Project(models.Model):
    STATUS_CHOICES = [('PLANNED','Planned'),('ONGOING','Ongoing'),('COMPLETED','Completed')]
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_date = models.DateField(null=True, blank=True)
    target_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    amount_raised = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PLANNED')
    cover_image = models.ImageField(upload_to='projects/', null=True, blank=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('project_detail', args=[str(self.id)])

class Donation(models.Model):
    METHOD_CHOICES = [('MPESA','M-Pesa'),('BANK','Bank'),('CASH','Cash')]
    donor_name = models.CharField(max_length=150, blank=True)
    donor_email = models.EmailField(blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    method = models.CharField(max_length=10, choices=METHOD_CHOICES, default='MPESA')
    reference = models.CharField(max_length=100, blank=True)
    date = models.DateField(auto_now_add=True)
    project = models.ForeignKey(Project, null=True, blank=True, on_delete=models.SET_NULL, related_name='donations')

    def __str__(self):
        return f"{self.donor_name or 'Anonymous'} - {self.amount}"

    def get_absolute_url(self):
        return reverse('donation_detail', args=[str(self.id)])

class Photo(models.Model):
    image = models.ImageField(upload_to='gallery/')
    caption = models.CharField(max_length=200, blank=True)
    taken_on = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.caption or self.image.name

    def get_absolute_url(self):
        return reverse('photo_detail', args=[str(self.id)])
