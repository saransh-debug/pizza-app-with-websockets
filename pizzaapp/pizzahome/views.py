from django.shortcuts import render , redirect
from .models import pizza_details , order_pizza
from django.contrib.auth.models import User
from uuid import uuid4
# Create your views here.

def homepage(request):
    pizza = pizza_details.objects.all()
    order_data = order_pizza.objects.all()
    return render(request , 'homepage.html' , context={'pizza':pizza , "order_data":order_data})

def ordering(request , pizza_id):
    pizza = pizza_details.objects.get(id = pizza_id)
    order_pizza.objects.create(
        pizza = pizza , 
    )
    
    return redirect('/')

def orderpage(request , order_id):
    orderdetails = order_pizza.objects.get(id = order_id)
    
    return render(request , 'orderpage.html' , context={'order':orderdetails})