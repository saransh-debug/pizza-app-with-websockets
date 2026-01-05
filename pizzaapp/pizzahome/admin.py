from django.contrib import admin
from .models import pizza_details , order_pizza
# Register your models here.

admin.site.register(pizza_details)
admin.site.register(order_pizza)