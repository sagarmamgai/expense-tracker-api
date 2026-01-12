from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Expense
from .serializers import ExpenseSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Sum



class ExpenseViewSet(ModelViewSet):
    queryset=Expense.objects.all()
    serializer_class=ExpenseSerializer
    permission_classes=[IsAuthenticated]
    
    def get_querset(self):
        user=self.request.user
        if user.is_superuser:
            return Expense.objects.all() 
        return Expense.objects.filter(user=user)
    
    def perform_create(self,serializers):
        serializers.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def summary(self, request):
        queryset = self.get_queryset()
        total = queryset.aggregate(total_amount=Sum('amount'))['total_amount'] or 0
        category_total=queryset.values('category').annotate(total=Sum('amount'))


        return Response({
            "total_expense": total,
            "toatal":category_total
        })            
        