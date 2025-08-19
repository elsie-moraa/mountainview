from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import SiteSetting, Member, Department, Council, Project, Donation, Photo

@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ("church_name","paybill_number","treasurer_contact")

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("first_name","last_name","status","baptized")
    list_filter = ("status","baptized","gender")
    search_fields = ("first_name","last_name","phone","email")

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name","head")
    search_fields = ("name",)

@admin.register(Council)
class CouncilAdmin(admin.ModelAdmin):
    list_display = ("name","leader")
    filter_horizontal = ("members",)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name","status","target_amount","amount_raised")
    list_filter = ("status",)

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("donor_name","amount","method","date","project")

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ("caption","taken_on")
