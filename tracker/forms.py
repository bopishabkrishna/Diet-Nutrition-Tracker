from django import forms
from django.utils import timezone
from .models import FoodItem, FoodLog

class FoodItemForm(forms.ModelForm):
    class Meta:
        model = FoodItem
        fields = ["name", "calories", "protein", "carbohydrates", "fat", "serving_size"]
        widgets = {"name": forms.TextInput(attrs={"placeholder":"e.g. Oats"}),
                   "serving_size": forms.TextInput(attrs={"placeholder":"e.g. 1 bowl"})}

class FoodLogForm(forms.ModelForm):
    class Meta:
        model = FoodLog
        fields = ["food", "meal_type", "quantity", "date", "notes"]
        widgets = {"date": forms.DateInput(attrs={"type":"date"}),
                   "quantity": forms.NumberInput(attrs={"min":"0.1","step":"0.1"}),
                   "notes": forms.TextInput(attrs={"placeholder":"Optional note"})}
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user is not None:
            self.fields["food"].queryset = FoodItem.objects.filter(owner=user)
        if not self.instance.pk and not self.initial.get("date"):
            self.fields["date"].initial = timezone.localdate()
