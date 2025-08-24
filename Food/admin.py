from django.contrib import admin
from .models import Food, FoodStuff, FoodStuffGrop


@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ('id','name','stuffs', 'how_to_cock')
    search_fields = ('id','name','stuffs')


@admin.register(FoodStuffGrop)
class FoodStuffGropAdmin(admin.ModelAdmin):
    list_display = ('id','name',)
    search_fields = ('id','name',)


@admin.register(FoodStuff)
class FoodStuffAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'category')
    list_filter = ('id','category',)
    search_fields = ('id','name',)
