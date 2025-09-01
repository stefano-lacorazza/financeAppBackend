from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, IncomeViewSet, ExpenseViewSet, BudgetViewSet, AccountBalanceView, UserMonthlySummaryView, TotalExpensesByCategoryView, IncomesByUserView, ExpensesByUserView

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'incomes', IncomeViewSet)
router.register(r'expenses', ExpenseViewSet)
router.register(r'budgets', BudgetViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('account-balance/<int:user_id>/', AccountBalanceView.as_view(), name='account-balance'),
    path('monthly-summary/<int:user_id>/', UserMonthlySummaryView.as_view(), name='monthly-summary'),
    path('total-expenses-by-category/<int:user_id>/', TotalExpensesByCategoryView.as_view(), name='total-expenses-by-category'),
    path('incomes-by-user/<int:user_id>/', IncomesByUserView.as_view(), name='incomes-by-user'),
    path('expenses-by-user/<int:user_id>/', ExpensesByUserView.as_view(), name='expenses-by-user'),
]
