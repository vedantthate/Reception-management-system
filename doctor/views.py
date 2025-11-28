from django.shortcuts import render

# Create your views here.
def DoctorDashboard(request):
    return render(request, 'doctor/dashboard.html')

def AnalyticDoctor(request):
    return render(request, 'doctor/analytics.html')

def PatientList(request):
    return render(request, 'doctor/patient_list.html')


def DoctorPrescription(request):
    return render(request, 'doctor/prescription_create.html')