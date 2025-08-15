from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Email
from .forms import form
# def index(request):
#   return render(request, 'pages/index.html')
def about(request):
  return render(request, 'pages/about.html')
def first(request):
  return render(request, 'pages/first.html')
def protfolio(request):
  return render(request, 'pages/protfolio.html')
def contact(request):
  return render(request, 'pages/contact.html')
def services(request):
  return render(request, 'pages/services.html')
def index(request):
    if request.method == 'POST':
        form1 = form(request.POST)
        if form1.is_valid():
            form1.save()
    else:
        form1 = form()

    return render(request, 'pages/index.html', {'form': form1})
#     formlog = form()
#     if request.method == 'POST':
#       formlog = form(request.POST)
#       if formlog.is_valid():
#         formlog.save()
#         return HttpResponse("Success")
        # email_val = formlog.cleaned_data['email']  # get the email from the form
        # email.objects.create(Email=email_val)
    # email_ = request.POST.get('email')
    # data = email(email=email_)
    # if request.method == 'POST':
    #     email_val = request.POST.get('email')
    #     if email_val:
    #         data = email(email=email_val)
    # data.save()
    # return render(request, 'pages/index.html', {'log':form})
    # return redirect('/')