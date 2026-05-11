from django import forms
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.utils.deconstruct import deconstructible
from django.core.exceptions import ValidationError
from .models import Product, Category


class UploadFileForm(forms.Form):
    file = forms.ImageField(label="Изображение")


class AddProductModelForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="Категория не выбрана",
        label="Категория"
    )

    class Meta:
        model = Product
        fields = ['title', 'slug', 'description', 'price', 'image', 'category', 'is_published', 'tags']

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) > 50:
            raise ValidationError('Длина превышает 50 символов')
        return title


@deconstructible
class RussianValidator:
    ALLOWED_CHARS = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЬЫЪЭЮЯабвгдеёжзийклмнопрстуфхцчшщьыъэюя0123456789- "
    code = 'russian'

    def __init__(self, message=None):
        self.message = message if message else "Должны присутствовать только русские символы, дефис и пробел."

    def __call__(self, value):
        if not (set(value) <= set(self.ALLOWED_CHARS)):
            raise ValidationError(self.message, code=self.code)


class AddProductForm(forms.Form):
    title = forms.CharField(
        max_length=255, min_length=5, label="Название",
        widget=forms.TextInput(attrs={'class': 'form-input'}),
        validators=[RussianValidator()],
        error_messages={
            'min_length': 'Слишком короткое название',
            'required': 'Без названия - никак',
        }
    )
    slug = forms.SlugField(
        max_length=255, label="URL",
        validators=[
            MinLengthValidator(5, message="Минимум 5 символов"),
            MaxLengthValidator(100, message="Максимум 100 символов"),
        ]
    )
    description = forms.CharField(
        widget=forms.Textarea(attrs={'cols': 50, 'rows': 5}),
        required=False, label="Описание"
    )
    price = forms.DecimalField(max_digits=10, decimal_places=2, label="Цена")
    is_published = forms.BooleanField(required=False, label="Опубликован", initial=True)
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        label="Категория",
        empty_label="Категория не выбрана"
    )

    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) > 50:
            raise ValidationError('Длина превышает 50 символов')
        return title
