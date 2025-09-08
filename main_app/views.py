from operator import itemgetter
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
# Create your views here.
from django.views.generic import CreateView, ListView
from .forms import ProductForm, GeneralForm
from django.contrib import messages

from .models import User, Product
from django.contrib.auth.forms import UserCreationForm


class HomePageView(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'home.html')
    
def home_page_view(request):
    return render(request, 'home.html')






def general_form(request):
    if request.method == 'POST':
        print(request)
        print('request POST',request.POST)
        name, age = itemgetter("first_name", "age")(request.POST)
        
        print('destructured Name', name)
        print('destructured age',age)

        form = GeneralForm(request.POST)

        if form.is_valid():
            print(form.cleaned_data)
            messages.success(request, 'Form Has Been Submitted Congrats')
            return redirect('home')
    else:
        form = GeneralForm()

        for s in form:
            # print(dir(s))
            print(s.__dict__)

        return render(request,'general-form.html',{'form':form})


from .forms import CustomUserCreationForm



class SignUpView(CreateView):
    model=User
    form_class = CustomUserCreationForm
    template_name='registration/signup.html'
    success_url = reverse_lazy('home')





