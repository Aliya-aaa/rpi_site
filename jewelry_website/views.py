from django.contrib.auth.decorators import login_required
from django.http import HttpResponseNotFound
from django.shortcuts import get_object_or_404
from jewelry_website.models import Category
from .forms import AddProductModelForm, UploadFileForm
from .models import Product
from django.contrib.auth.decorators import permission_required
from django.shortcuts import render, redirect
from django.contrib import messages
import uuid
import requests
import json


def gpt_view(request):
    answer = None
    if request.method == 'POST':
        user_question = request.POST.get('question', '')

        response = requests.post(
            'https://llm.api.cloud.yandex.net/foundationModels/v1/completion',
            headers={
                'Authorization': 'API_KEY_REMOVED',
                'Content-Type': 'application/json',
            },
            json={
                "modelUri": "gpt://b1guld9b3urvg63o51vp/yandexgpt-lite",
                "completionOptions": {
                    "stream": False,
                    "temperature": 0.6,
                    "maxTokens": 500
                },
                "messages": [
                    {
                        "role": "system",
                        "text": "Ты помощник ювелирного магазина ishqoole. Отвечай кратко и вежливо."
                    },
                    {
                        "role": "user",
                        "text": user_question
                    }
                ]
            }
        )
        data = response.json()
        if 'result' in data:
            answer = data['result']['alternatives'][0]['message']['text']
        else:
            answer = f"Ошибка: {data}"

    return render(request, 'jewelry_website/gpt.html', {'answer': answer})


def handle_uploaded_file(f):
    name = f.name
    ext = ''
    if '.' in name:
        ext = name[name.rindex('.'):]
        name = name[:name.rindex('.')]
    suffix = str(uuid.uuid4())
    with open(f"uploads/{name}_{suffix}{ext}", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)


@login_required
def about(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            handle_uploaded_file(form.cleaned_data['file'])
    else:
        form = UploadFileForm()
    return render(request, 'jewelry_website/about.html', {
        'title': 'О бренде', 'form': form
    })


@permission_required('jewelry_website.add_product', raise_exception=True)
def add_product(request):
    if request.method == 'POST':
        form = AddProductModelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Товар успешно добавлен!')
            return redirect('home')
    else:
        form = AddProductModelForm()
    return render(request, 'jewelry_website/add_product.html', {
        'title': 'Добавить товар',
        'form': form
    })


@permission_required('jewelry_website.change_product', raise_exception=True)
def edit_product(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug)

    if request.method == 'POST':
        form = AddProductModelForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Товар "{product.title}" успешно обновлен!')
            return redirect('show_product', product_slug=product.slug)
    else:
        form = AddProductModelForm(instance=product)

    return render(request, 'jewelry_website/edit_product.html', {
        'title': 'Редактировать товар',
        'form': form,
        'product': product
    })


def show_product(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug)
    return render(request, 'jewelry_website/product.html', {'product': product})


def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    products = Product.published.filter(category=category)
    return render(request, 'jewelry_website/products.html', {
        'products': products,
        'title': f'Категория: {category.name}',
        'cat_selected': category.pk,
    })


cats_db = [
    {'title': 'Главная', 'url_name': 'home'},
    {'title': 'Каталог', 'url_name': 'products'},
    {'title': 'Доставка', 'url_name': 'delivery'},
    {'title': 'О бренде', 'url_name': 'about'},
    {'title': 'Контакты', 'url_name': 'contact'},
]


def index(request):
    products = Product.published.all()
    return render(request, 'jewelry_website/index.html', {'products': products})


def products(request):
    return render(request, 'jewelry_website/products.html')


def contact(request):
    context = {
        'title': 'Контакты',
        'phone': '+7 (999) 999-99-99',
        'email': 'info@ishqoole.ru',
        'address': 'г. Казань, ул.  Красной Позиции, д. 15',
        'working_hours': 'Пн-Вс: 10:00 - 21:00',
        'social_links': {
            'instagram': 'https://max/ishqoole',
            'telegram': 'https://t.me/fhjbcjok',
            'vk': 'https://vk.com/ishqoole',
        }
    }
    return render(request, 'jewelry_website/contact.html', context)


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Страница не найдена</h1>")


def delivery(request):
    context = {
        'title': 'Доставка и оплата',
        'delivery_options': [
            {
                'name': 'Курьерская доставка',
                'price': '300 руб.',
                'time': '1-2 дня',
                'description': 'Доставка курьером по Москве в пределах МКАД'
            },
            {
                'name': 'Почта России',
                'price': 'от 250 руб.',
                'time': '3-10 дней',
                'description': 'Доставка по всей России'
            },
            {
                'name': 'СДЭК',
                'price': 'от 350 руб.',
                'time': '2-5 дней',
                'description': 'Быстрая доставка по России и СНГ'
            },
        ],
        'payment_options': [
            'Банковской картой онлайн',
            'Безналичный расчет для юр. лиц',
            'Оплата через СБП',
            'Рассрочка от банков-партнеров'
        ],
        'return_policy': 'Товар можно вернуть в течение 14 дней после получения в оригинальной упаковке.'
    }
    return render(request, 'jewelry_website/delivery.html', context)
