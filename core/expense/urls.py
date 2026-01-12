from rest_framework.routers import DefaultRouter
from .views import ExpenseViewSet

router = DefaultRouter()
router.register('expense', ExpenseViewSet)

urlpatterns = router.urls
