from django.contrib import admin, messages
from django.utils.safestring import mark_safe

from .models import Product, Category, TagPost

admin.site.site_header = "Панель администрирования"
admin.site.index_title = "Магазин ishqoole"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    list_display_links = ('id', 'name')


@admin.register(TagPost)
class TagPostAdmin(admin.ModelAdmin):
    list_display = ('id', 'tag', 'slug')
    list_display_links = ('id', 'tag')


class HasCategoryFilter(admin.SimpleListFilter):
    title = 'Наличие категории'
    parameter_name = 'has_category'

    def lookups(self, request, model_admin):
        return [
            ('yes', 'С категорией'),
            ('no', 'Без категории'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'yes':
            return queryset.filter(category__isnull=False)
        elif self.value() == 'no':
            return queryset.filter(category__isnull=True)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display_links = ('title',)
    list_editable = ('is_published',)
    ordering = ['-time_create', 'title']
    actions = ['set_published', 'set_draft']
    search_fields = ['title__startswith', 'category__name']
    list_filter = [HasCategoryFilter, 'category__name', 'is_published']
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ['tags']
    list_display = ('title', 'product_photo', 'time_create', 'is_published', 'category')
    fields = ['title', 'slug', 'description', 'price', 'image', 'product_photo', 'category', 'tags', 'is_published']
    readonly_fields = ['product_photo']

    @admin.display(description="Фото")
    def product_photo(self, product: Product):
        if product.image:
            return mark_safe(f"<img src='{product.image.url}' width=80>")
        return "Без фото"
    @admin.display(description="Краткое описание")
    def brief_info(self, product: Product):
        return f"Описание {len(product.description)} символов."

    @admin.action(description="Опубликовать выбранные товары")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Product.Status.PUBLISHED)
        self.message_user(request, f"Опубликовано {count} товаров.")

    @admin.action(description="Снять с публикации выбранные товары")
    def set_draft(self, request, queryset):
        count = queryset.update(is_published=Product.Status.DRAFT)
        self.message_user(request, f"{count} товаров сняты с публикации!", messages.WARNING)

    @admin.display(description="Фото")
    def product_photo(self, product: Product):
        if product.image:
            return mark_safe(f"<img src='{product.image.url}' width=50>")
        return "Без фото"
