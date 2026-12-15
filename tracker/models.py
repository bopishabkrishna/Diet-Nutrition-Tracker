from django.db import models
from django.contrib.auth.models import User

class FoodItem(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="food_items")
    name = models.CharField(max_length=100)
    calories = models.PositiveIntegerField(help_text="Calories per serving")
    protein = models.DecimalField(max_digits=7, decimal_places=2, default=0)
    carbohydrates = models.DecimalField(max_digits=7, decimal_places=2, default=0)
    fat = models.DecimalField(max_digits=7, decimal_places=2, default=0)
    serving_size = models.CharField(max_length=40, default="1 serving")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["name"]
    def __str__(self):
        return self.name

class FoodLog(models.Model):
    MEAL_CHOICES = [("Breakfast","Breakfast"),("Lunch","Lunch"),("Dinner","Dinner"),("Snack","Snack")]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="food_logs")
    food = models.ForeignKey(FoodItem, on_delete=models.CASCADE, related_name="logs")
    meal_type = models.CharField(max_length=20, choices=MEAL_CHOICES)
    quantity = models.DecimalField(max_digits=6, decimal_places=2, default=1)
    date = models.DateField()
    notes = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["-date", "-created_at"]
    def __str__(self):
        return f"{self.food.name} ({self.meal_type})"
    @property
    def calories_total(self):
        return round(float(self.food.calories) * float(self.quantity), 1)
    @property
    def protein_total(self):
        return round(float(self.food.protein) * float(self.quantity), 1)
    @property
    def carbs_total(self):
        return round(float(self.food.carbohydrates) * float(self.quantity), 1)
    @property
    def fat_total(self):
        return round(float(self.food.fat) * float(self.quantity), 1)
