from django.urls import path
from .views import DoctorDashboard, AnalyticDoctor, PatientList, DoctorPrescription

urlpatterns = [
    path('dashboard/', DoctorDashboard, name='doctor_dashboard'),
    path('analytic/', AnalyticDoctor, name='doctor_analytic'),
    path('patient-list/', PatientList, name='doctor_patient_list'),
    path('prescriptions/create/', DoctorPrescription, name='doctor_prescription_create'),
]
