from django.shortcuts import render

# Create your views here.
def about(request):
    return render(request, 'about.html')
def appointment(request):
    return render(request,'appointment.html')
def contact(request):
    return render(request,'contact.html')
def department_details(request):
    return render(request,'department_details.html')
def department(request):
    return render(request,'departments.html')
def doctor(request):
    return render(request,'doctors.html')
def gallery(request):
    return render(request,'gallery.html')
def service(request):
    return render(request,'services.html')
def service_details(request):
    return render(request,'service_details.html')
def terms(request):
    return render(request,'terms.html')
def testimonies(request):
    return render(request,'testimonials.html')
def starter_page(request):
    return render(request,'starter_page.html')
def privacy(request):
    return render(request,'privacy.html')
def faq(request):
    return render(request,'faq.html')
def number(request):
    return render(request,'404.html')

# Create your views here.
