from django.shortcuts import render, HttpResponse
from datetime import datetime
from contacts.models import contact  # import the model

# Create your views here.
def index(request):
    context={
        "Variable1":" This is sent",
        "Variable2":" This is also sent",
    }
    return render(request, 'index.html',context)
    # return HttpResponse("This is home page")

def occasions(request):
    return render(request, 'occasions.html')
    # return HttpResponse("This is shop byoccasions page")

def collection(request):
    return render(request, 'collection.html')
    # return HttpResponse("This is collections page")

def contacts(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc')
        contact_obj = contact(name=name, email=email, phone=phone, desc=desc, date=datetime.today())
        contact_obj.save()
    return render(request, 'contacts.html')
    # return HttpResponse("This is contacts page")

def custom(request):
    return render(request, 'custom.html')
    # return HttpResponse("This is custom page")

def track(request):
    return render(request, 'track.html')
    # return HttpResponse("This is track page")