from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib

import json
import pandas as pd

from django.http import HttpResponseRedirect,JsonResponse
from django.shortcuts import render
from django.views import View
from .models import FoodStuffGrop,FoodStuff,Food


foodstuffs = FoodStuff.objects.all()
foodStuffGrop = FoodStuffGrop.objects.all()
HS_foods = list(Food.objects.values_list("name", flat=True))

MODEL_PATH = "Model/food_model.pkl"

def build_and_save_model():
    # گرفتن همه مواد اولیه
    all_ingredients = list(FoodStuff.objects.values_list('id', 'name'))
    ingredient2id = {ing_id: idx for idx, (ing_id, name) in enumerate(all_ingredients)}
    name2id = {name: ing_id for ing_id, name in all_ingredients}
    id2ingredient = {idx: name for idx, (ing_id, name) in enumerate(all_ingredients)}

    # گرفتن همه غذاها
    HS_foods = list(Food.objects.all())
    num_ingredients = len(all_ingredients)

    # ساخت ماتریس X (غذا × مواد اولیه)
    X = []
    for food in HS_foods:
        x_row = [0] * num_ingredients
        for ing in food.manytomany_stuff.all():
            if ing.id in ingredient2id:
                x_row[ingredient2id[ing.id]] = 1
        X.append(x_row)
    X = np.array(X, dtype=np.float32)

    # ذخیره همه اطلاعات لازم
    joblib.dump((X, HS_foods, ingredient2id, name2id, id2ingredient), MODEL_PATH)
    print("✅ مدل ساخته و ذخیره شد.")


# ================================
# 2. بارگذاری مدل
# ================================
def load_model():
    try:
        X, HS_foods, ingredient2id, name2id, id2ingredient = joblib.load(MODEL_PATH)
        return X, HS_foods, ingredient2id, name2id, id2ingredient
    except FileNotFoundError:
        build_and_save_model()
        return joblib.load(MODEL_PATH)


# ================================
# 3. تابع پیشنهاد غذا با نام مواد اولیه
# ================================
def recommend_food(input_ingredient_names, topk=8):
    """
    input_ingredient_names: لیست نام مواد اولیه (مثال: ["سیب‌زمینی", "فلفل"])
    """
    X, HS_foods, ingredient2id, name2id, id2ingredient = load_model()
    num_ingredients = len(ingredient2id)

    # تبدیل نام‌ها به id
    input_ids = [name2id[name] for name in input_ingredient_names if name in name2id]

    # اگر هیچ نام معتبری نبود
    if not input_ids:
        return [("❌ هیچ ماده اولیه معتبر انتخاب نشده", 0)]

    # ساخت بردار ورودی
    x = np.zeros((1, num_ingredients), dtype=np.float32)
    for ing_id in input_ids:
        x[0, ingredient2id[ing_id]] = 1

    # محاسبه شباهت
    sims = cosine_similarity(x, X)[0]

    # گرفتن بالاترین غذاها
    k = min(topk, len(HS_foods))
    top_indices = np.argsort(sims)[::-1][:k]

    recommendations = [(HS_foods[idx].name, float(sims[idx])) for idx in top_indices]
    return recommendations




class HomePage(View):
    template_name = "Food/food.html"
    
    def get(self, request, *args, **kwargs):
        
        return render(request, self.template_name , {"Foodstuffs" : foodstuffs , "foodStuffGrop":foodStuffGrop } )



def post_selection(request):
    if request.method == "POST":
        data = json.loads(request.body)
        selected = data.get("selected", [])
        finalfood =  recommend_food(selected)
        return JsonResponse({"status": "ok", "received": finalfood})
    return JsonResponse({"status": "error"}, status=400)