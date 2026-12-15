from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, render, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import FoodItem, FoodLog
from .forms import FoodItemForm, FoodLogForm

def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return render(request, "tracker/home.html")

@login_required
def dashboard(request):
    selected_date = request.GET.get("date") or timezone.localdate().isoformat()
    try:
        date.fromisoformat(selected_date)
    except ValueError:
        selected_date = timezone.localdate().isoformat()
    logs = FoodLog.objects.filter(user=request.user, date=selected_date).select_related("food")
    totals = {
        "calories": sum(x.calories_total for x in logs),
        "protein": sum(x.protein_total for x in logs),
        "carbs": sum(x.carbs_total for x in logs),
        "fat": sum(x.fat_total for x in logs),
    }
    recent_logs = FoodLog.objects.filter(user=request.user).select_related("food")
    query = request.GET.get("q", "").strip()
    if query:
        recent_logs = recent_logs.filter(Q(food__name__icontains=query) | Q(meal_type__icontains=query))
    return render(request, "tracker/dashboard.html", {
        "logs": logs, "totals": totals, "selected_date": selected_date,
        "food_count": FoodItem.objects.filter(owner=request.user).count(),
        "recent_logs": recent_logs[:30], "query": query,
        "calorie_goal": 2000,
        "calorie_percent": min(100, round(totals["calories"] / 2000 * 100)),
    })

@login_required
def food_list(request):
    foods = FoodItem.objects.filter(owner=request.user)
    query = request.GET.get("q", "").strip()
    if query:
        foods = foods.filter(name__icontains=query)
    return render(request, "tracker/food_list.html", {"foods": foods, "query": query})

@login_required
def food_create(request):
    form = FoodItemForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False)
        item.owner = request.user
        item.save()
        messages.success(request, "Food item added.")
        return redirect("food_list")
    return render(request, "tracker/form.html", {"form":form, "heading":"Add food item", "button":"Save food", "back_url":"food_list"})

@login_required
def food_edit(request, pk):
    item = get_object_or_404(FoodItem, pk=pk, owner=request.user)
    form = FoodItemForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Food item updated.")
        return redirect("food_list")
    return render(request, "tracker/form.html", {"form":form, "heading":"Edit food item", "button":"Update food", "back_url":"food_list"})

@login_required
@require_POST
def food_delete(request, pk):
    item = get_object_or_404(FoodItem, pk=pk, owner=request.user)
    item.delete()
    messages.success(request, "Food item deleted.")
    return redirect("food_list")

@login_required
def log_create(request):
    form = FoodLogForm(request.POST or None, user=request.user)
    if request.method == "POST" and form.is_valid():
        entry = form.save(commit=False)
        entry.user = request.user
        entry.save()
        messages.success(request, "Meal recorded.")
        return redirect("dashboard")
    return render(request, "tracker/form.html", {"form":form, "heading":"Log a meal", "button":"Save meal", "back_url":"dashboard"})

@login_required
def log_edit(request, pk):
    entry = get_object_or_404(FoodLog, pk=pk, user=request.user)
    form = FoodLogForm(request.POST or None, instance=entry, user=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Meal updated.")
        return redirect("dashboard")
    return render(request, "tracker/form.html", {"form":form, "heading":"Edit meal", "button":"Update meal", "back_url":"dashboard"})

@login_required
@require_POST
def log_delete(request, pk):
    entry = get_object_or_404(FoodLog, pk=pk, user=request.user)
    entry.delete()
    messages.success(request, "Meal deleted.")
    return redirect("dashboard")
