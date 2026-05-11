def get_jewelry_context(request):
    return {'mainmenu': [
        {'title': 'Главная', 'url_name': 'home'},
        {'title': 'Каталог', 'url_name': 'products'},
        {'title': 'О бренде', 'url_name': 'about'},
        {'title': 'Контакты', 'url_name': 'contact'},
    ]}