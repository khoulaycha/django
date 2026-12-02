from django.contrib import admin
from .models import Appointment
from django.utils import timezone
from datetime import timedelta

# Register your models here.
#admin.site.register(Appointment)



class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'date du rendezvous'
    parameter_name = 'appointment_date'

    def lookups(self, request, model_admin):
            return (
                ('today', 'Today'),
                ('upcoming', 'Upcoming app'),
                ('week', 'This week'),
            )
    
    
    def queryset(self, request, queryset):
        today=timezone.now()
        if self.value() == 'today':
            return queryset.filter(appointment_date_=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=today)
        if self.value() == 'week':
            start=today-timedelta(days=today.weekday())
            end=start+timedelta(days=6)
            return queryset.filter(appointment_date__range=(start, end))
        return queryset

    

@admin.action(description="make them confirmed")
def confirm_appointment(model, request, queryset):
    queryset.update(status='CONFIRMED')   

@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = ('reason', 'status', 'duration_minutes', 'appointment_date')
    list_filter = ('status', 'appointment_date', DateAppointmentFilter)
    list_editable=('status',)
    search_fields=("reason", "status")
    ordering=("-appointment_date",)
    fieldsets = (
        ('Description', {
            'fields': ('reason', 'status', 'prescription')
        }),
        ('Date + Duration', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('Patient/doctor', {
            'fields': ('patient', 'doctor')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')

