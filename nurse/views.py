from django.shortcuts import render

# Create your views here.
def NurseDashboard(request):
    return render(request, 'nurse/dashboard.html')


def PatientRegistration(request):
    return render(request, 'nurse/patientregistrations.html')


def PatientList(request):
    return render(request, 'nurse/patient_list.html')