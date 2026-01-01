from django.contrib import admin
from base.models import Activites

# Register your models here.
class ActivitesAdmin(admin.ModelAdmin):
    list_display=["Task","is_completed","Created_at"]

admin.site.register(Activites,ActivitesAdmin)