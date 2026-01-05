from channels.routing import ProtocolTypeRouter, URLRouter
from django.urls import path
from pizzahome.consumer import MyConsumer
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pizzaapp.settings')

application = get_asgi_application()



ws_paths = [path("ws/pizzaapp/<order_id>/", MyConsumer),]

application = ProtocolTypeRouter({
    

    # WebSocket chat handler
    "websocket": (
        (
            URLRouter(ws_paths)
        )
    ),
})