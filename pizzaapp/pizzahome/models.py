from django.db import models
from django.contrib.auth.models import User
import random
import string
from django.db.models.signals import post_save
from django.dispatch import receiver
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import json

status_percentage = {
    'order recieved' : 20 , 
    'baking':40 , 
    'baked':60 , 
    'out for delivery':80 , 
    'delivered' :100
}
# Create your models here.

class pizza_details(models.Model):
    name = models.CharField()
    price = models.IntegerField()
    image = models.URLField(max_length=500)
    
    def __str__(self):
        return self.name
    
class order_pizza(models.Model):
    status_options = [('order recieved','order recieved'),
                      ('baking','baking'),
                      ('baked','baked'),
                      ('out for delivery','out for delivery'),
                      ('delivered','delivered'),]
    pizza = models.ForeignKey(pizza_details , on_delete=models.CASCADE , related_name='nameofpizza')
    user = models.ForeignKey(User , on_delete=models.CASCADE , default=User , null=True , blank=True)
    order_id = models.CharField(max_length=10 , unique=True , null=True , blank=True)
    order_date = models.DateField(auto_now_add=True)
    Status = models.TextField(default='order recieved' , choices=status_options )
    
    def __str__(self):
        return f"order for {self.pizza.name}"
    
    def id_genrator(self ,):
        length = 8
        self.random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
        return self.random_string
    def save(self, *args , **kwargs):
        
        if not self.pk:
            self.order_id = self.id_genrator()
        super(order_pizza , self).save(*args, **kwargs)
     
    @staticmethod       
    def order_data(order_id):
        instance = order_pizza.objects.get(order_id = order_id)
        return {
            'name':instance.pizza.name , 
            'order_id':instance.order_id , 
            'creation_date':str(instance.order_date) ,
            'status':instance.Status , 
            'percentage':status_percentage[instance.Status]
        }
        
@receiver(post_save , sender=order_pizza)
def order_sender(sender , instance ,created , **kwargs):
    print("signal fired" , sender , instance , created )
    if not created:
        channel_layer = get_channel_layer()
        data = {
            'name':instance.pizza.name , 
            'order_id':instance.order_id , 
            'creation_date':str(instance.order_date) ,
            'status':instance.Status , 
            'percentage':status_percentage[instance.Status]
        }
        print(data)
        async_to_sync(channel_layer.group_send)(
                f"order{instance.order_id}" , 
                {"type":"order_data" , 
                 "value":data}
                
            )
            
        