from django.shortcuts import render, redirect, get_object_or_404
from ..forms import ProductForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from ..permissions import is_seller, is_admin
from ..models import Product
from django.urls import reverse
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product-list.html',{'products': products})



@login_required
@user_passes_test(is_seller,login_url='home')
def product_create(request):
    if request.method == 'POST':
        # print('Request: ',request)
        # print('Request.POST: ',request.POST)
        form = ProductForm(request.POST)

        if form.is_valid():

            product = form.save(commit=False)
            product.created_by=request.user
            product.save()
            messages.success(request, 'Product Created Successfully')
            return redirect('home')
        else:
            print(form.errors)
            form.add_error("name", "Omar Error Always Shows.")
            form.add_error(None, "This Error is attached to the whole form.")
            messages.error(request, 'You made a mistake man')

            return render(request, 'products/product-form.html', {'form':form, 'mode':'Create'})

    
    else:
        form = ProductForm()
        return render(request, 'products/product-form.html', {'form':form, 'mode':'Create'})



def product_details(request, id):
    found_product = Product.objects.get(id=id, is_active = True)
    return render(request, 'products/product-details.html',{'found_product':found_product})





@login_required
def product_update(request,pk):
    product = get_object_or_404(Product, pk=pk )
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():

            product = form.save()
            messages.success(request, 'Product Updated')
            return redirect('home')
        else:
            print(form.errors)
            form.add_error(None, "Error in Submitting")
            return render(request, 'products/product-form.html', {'form':form, 'mode':'Create'})

    
    else:
        form = ProductForm(instance = product)
        return render(request, 'products/product-form.html', {'form':form, 'mode':'Create'})

