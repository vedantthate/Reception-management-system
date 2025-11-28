from django.urls import path
from .views import NurseDashboard, PatientRegistration, PatientList

urlpatterns = [
    path('dashboard/', NurseDashboard , name='nurse_dashboard'),
    path('patient-registrations/', PatientRegistration , name='patient_registration'),
 path('patient-list/', PatientList , name='patient_list'),
]

