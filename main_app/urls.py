from django.urls import path,include
from . import views
from .views_folder import category_views, product_views


category_urls = [
    path('', category_views.category_list, name='category-list'),
    path('create/', category_views.category_create, name='category-create'),

]

proudct_urls = [
    path('create/', product_views.product_create, name='product-create'),
    path('', product_views.product_list, name='product-list'),
    

]

urlpatterns = [
    # path('',views.home_page_view, name='home'),


    path('',views.HomePageView.as_view(), name='home'),
    path('general-form',views.general_form, name='general-form'),
    path('auth/signup/', views.SignUpView.as_view(), name='signup'),


    path('products/', include(proudct_urls)),

    path('category/', include(category_urls)),
]
