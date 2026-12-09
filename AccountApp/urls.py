from django.urls import path
from .views import home
from .views import *
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    #path('specialties/', listSpecialities, name='listSpecialties'),
    
    path('specialties/', ListSpecialitiesView.as_view(), name='listSpecialties'),
    path('specialties/<int:id>/', detailSpecialities, name='detailSpecialty'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
    path('patients/', ListPatientsView.as_view(), name='listPatients'),
    path('patients/<int:user_id>/rendezvous/', MesRdvs.as_view(), name='listeRendezVousByPatient'),
    path('patients/<int:pk>/rendezvous/update/', UpdateRdvView.as_view(), name='updateRDVByPatient'),
    path('patients/<int:pk>/rendezvous/delete/', DeleteAppointmentView.as_view(), name='deleteRDVByPatient'),
    path('login/', LoginView.as_view(template_name='accounts/login_form.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]