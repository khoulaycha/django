from django.shortcuts import get_object_or_404, render
from django.http import Http404, HttpResponse
from django.urls import reverse, reverse_lazy

from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from .models import Patient, Specialty
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

# Create your views here.
def home(req,name):
    return HttpResponse(f"hello {name}!!")

#def listSpecialities(req):
 #   liste=Specialty.objects.all()
  #  return render(req, 'accounts/liste.html', 
   #               {'specialties': liste})

class ListSpecialitiesView(ListView):
    model = Specialty
    template_name = 'accounts/liste.html'
    context_object_name = 'specialties'

class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = 'accounts/form.html'
    fields ='__all__'
    success_url=reverse_lazy('listSpecialties')

def detailSpecialities(req,id):
    try:
        specialty=Specialty.objects.get(pk=id)
        liste_doc=specialty.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("Specialty not found")
    return render(req, 'accounts/detail_speciality.html', 
                  {'specialty': specialty, 'liste': liste_doc})

class ListPatientsView(ListView):
    model = Patient
    template_name = 'accounts/liste_patients.html'
    context_object_name = 'patients'

class MesRdvs(ListView):
    model = Appointment
    context_object_name = 'listerendezvous'
    template_name = 'accounts/RendezVousByPatient.html'
    def get_queryset(self):
        self.patient=get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context
    
    
class UpdateRdvView(UpdateView):
    model = Appointment
    #fields = ['reason', 'appointment_date' ]
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient', args=[self.object.patient.id])

class DeleteAppointmentView(DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_rdv.html'
    def get_success_url(self):
        return reverse('listeRendezVousByPatient', args=[self.object.patient.id]) 

    