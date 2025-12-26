from django.urls import path
from blog.views import *
urlpatterns = [
    path('', index, name='index'),
    path('glasses', glasses, name='glasses'),
    path('contact', contact, name='contact'),
    path('about', about, name='about'),
    path('shop', shop, name='shop'),
    path('detail/<int:id>', detail, name='detail')
]