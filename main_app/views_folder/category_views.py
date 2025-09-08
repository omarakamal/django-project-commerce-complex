from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
# Create your views here.
from django.views.generic import CreateView, ListView
from ..forms import CategoryForm
from django.contrib import messages

from ..models import User, Product, Category





def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            category.created_by=request.user
            category.save()
            messages.success(request, 'Category Created Successfully')
            return redirect('category-list')
        else:
            return render(request, 'category/category-form.html', {'form':form, 'mode':'Create'})
    else:
        form = CategoryForm()
        return render(request, 'category/category-form.html', {'form':form, 'mode':'Create'})



def category_list(request):
    categories =  Category.objects.all()
    return render(request, 'category/category-list.html',{'categories':categories})
