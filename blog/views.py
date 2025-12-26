from django.shortcuts import render
from blog.models import Sungla, Shop, Glasses, Best, Client, Contact
# Create your views here.
def index(request):
    title='home'
    carousels=Sungla.objects.all()
    shop=Shop.objects.all().first()
    glasses=Glasses.objects.all()
    best=Best.objects.all().first()
    client=Client.objects.all()
    contact=Contact.objects.all().first()
    malumotlar={
        'title':title,
        'sungla':carousels,
        'shop':shop,
        'glasses':glasses,
        'best':best,
        'client':client,
        'contact':contact
    }
    return render(request,'index.html',context=malumotlar)
def about(request):
    title='about'
    shop = Shop.objects.all().first()
    malumotlar={
        'title':title,
        'shop':shop
    }
    return render(request,'about.html',context=malumotlar)
def contact(request):
    title='contact'
    contact = Contact.objects.all().first()
    malumotlar={
        'title':title,
        'contact':contact
    }
    return render(request,'contact.html',context=malumotlar)
def glasses(request):
    title='glasses'
    client = Client.objects.all()
    malumotlar={
        'title':title,
        'client':client
    }
    return render(request,'glasses.html',context=malumotlar)
def shop(request):
    title='shop'
    best = Best.objects.all().first()
    malumotlar={
        'title':title,
        'best':best
    }
    return render(request,'shop.html',context=malumotlar)

def detail(request,id):
    title= 'detail'
    glasses=Glasses.objects.get(id=id)
    return render(request,'detail.html',context={'title':title,'g':glasses})