from channels.generic.websocket import WebsocketConsumer
from asgiref.sync import async_to_sync
import json
from .models import order_pizza 

class MyConsumer(WebsocketConsumer):

    def connect(self):
        self.order_id_name = self.scope['url_route']['kwargs']['order_id']
        self.order_group_name = f"order{self.order_id_name}"

        print("WS connected to:", self.order_group_name)

        async_to_sync(self.channel_layer.group_add)(
            self.order_group_name,
            self.channel_name
        )

        self.accept()

        self.send(text_data=json.dumps({
            "message": "connection established",
            "payload": order_pizza.order_data(self.order_id_name)
        }))

    def order_data(self, event):
        print("consumer fired")
        print(event)
        self.send(text_data=json.dumps({
            "payload":event["value"]}))

    def disconnect(self, close_code):
        async_to_sync(self.channel_layer.group_discard)(
            self.order_group_name,
            self.channel_name
        )
