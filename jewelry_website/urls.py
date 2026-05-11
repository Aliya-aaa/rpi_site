from django.urls import path, re_path, register_converter
from jewelry_website import views
from jewelry_website import converters

register_converter(converters.FourDigitYearConverter, "year4")

urlpatterns = [
    path('', views.index, name='home'),  # http://127.0.0.1:8000/women/
    path('about/', views.about, name='about'),  # http://127.0.0.1:8000/about/
    path('products/', views.products, name='products'),  # http://127.0.0.1:8000/products/
    path('contact/', views.contact, name='contact'),
    path('add-product/', views.add_product, name='add_product'),
    path('delivery/', views.delivery, name='delivery'),
    path('product/<slug:product_slug>/', views.show_product, name='show_product'),
    path('category/<slug:cat_slug>/', views.show_category, name='show_category'),
    path('edit-product/<slug:product_slug>/', views.edit_product, name='edit_product'),
    path('gpt/', views.gpt_view, name='gpt'),
]
