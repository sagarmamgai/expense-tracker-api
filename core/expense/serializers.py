from rest_framework import serializers
from .models import Expense

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model=Expense
        fields = ['id', 'amount', 'category', 'description', 'date']
        
def validate(self,data):
    if not data.get("expense"):
        raise serializers.ValidationError("add expense it cannot be empty")
    if not data.get("amount"):
        raise serializers.ValidationError("pls type some amount amount field cannot be empty")


