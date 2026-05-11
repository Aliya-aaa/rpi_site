from django.db import models
from django.urls import reverse


class TagPost(models.Model):
    tag = models.CharField(max_length=100, db_index=True, verbose_name="Тег")
    slug = models.SlugField(max_length=255, unique=True, db_index=True)

    def get_absolute_url(self):
        return reverse('show_tag', kwargs={'tag_slug': self.slug})

    def __str__(self):
        return self.tag

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=Product.Status.PUBLISHED)


class Category(models.Model):
    objects = None
    name = models.CharField(max_length=100, verbose_name="Название категории")
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('show_category', kwargs={'cat_slug': self.slug})

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Product(models.Model):
    class Status(models.IntegerChoices):
        DRAFT = 0, 'Черновик'
        PUBLISHED = 1, 'Опубликовано'

    title = models.CharField(max_length=255, verbose_name="Название")
    slug = models.SlugField(max_length=255, db_index=True, unique=True)
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image = models.ImageField(upload_to="products/", blank=True, verbose_name="Фото")
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="products", verbose_name="Категория"
    )
    is_bestseller = models.BooleanField(default=False, verbose_name="Бестселлер")
    is_new = models.BooleanField(default=False, verbose_name="Новинка")
    is_published = models.IntegerField(
        choices=Status.choices,
        default=Status.DRAFT,
        verbose_name="Статус"
    )
    time_create = models.DateTimeField(auto_now_add=True)
    time_update = models.DateTimeField(auto_now=True)

    tags = models.ManyToManyField('TagPost', blank=True, related_name='tags', verbose_name="Теги")

    objects = models.Manager()
    published = PublishedManager()

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-time_create']
        indexes = [models.Index(fields=['-time_create'])]


def get_absolute_url(self):
    return reverse('show_product', kwargs={'product_slug': self.slug})


def __str__(self):
    return self.title


class ProductDetail(models.Model):
    material = models.CharField(max_length=100, verbose_name="Материал")
    weight = models.DecimalField(max_digits=6, decimal_places=2, null=True, verbose_name="Вес (г)")
    product = models.OneToOneField(
        Product, on_delete=models.CASCADE,
        null=True, blank=True,
        related_name='detail'
    )

    def __str__(self):
        return f"Детали: {self.product.title}"
