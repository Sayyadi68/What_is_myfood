import torch
import json
import pandas as pd
import torch.nn as nn
import torch.optim as optim
import json

from django.http import HttpResponseRedirect,JsonResponse
from django.shortcuts import render
from django.views import View
from .models import FoodStuffGrop,FoodStuff,Food

# for food in Food.objects.all():
#     if not food.stuffs:  # اگه فیلد متنی خالیه، رد شو
#         continue

#     try:
#         stuff_names = json.loads(food.stuffs)  # چون به صورت لیست رشته ذخیره شده
#     except Exception as e:
#         print(f"❌ خطا در خواندن مواد {food.name}: {e}")
#         continue

#     for name in stuff_names:
#         stuff, created = FoodStuff.objects.get_or_create(
#             name=name.strip(),
#             defaults={"category_id": 1}  # باید یه category پیش‌فرض هم ست کنی
#         )
#         food.manytomany_stuff.add(stuff)  # ⚡ درستش اینه

#     print(f"✅ مواد برای {food.name} ست شد.")
    
