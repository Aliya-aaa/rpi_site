from django.apps import AppConfig


class WomenConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'jewelry_website'

class JewelryWebsiteConfig(AppConfig):
    name = 'jewelry_website'
    verbose_name = 'Ювелирный магазин'