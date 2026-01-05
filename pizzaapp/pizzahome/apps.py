from django.apps import AppConfig


class PizzahomeConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'pizzahome'

    def ready(self):
        import pizzahome.models
