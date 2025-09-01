
from django.db.models import Sum

from django.utils import timezone
from django.db.models import Sum

from rest_framework.decorators import action
from rest_framework.response import Response
# Account Balance View
from .models import Account, User

from rest_framework.views import APIView
from rest_framework import status


from rest_framework import viewsets
from rest_framework import permissions
from .models import Income, Expense, Budget, Category, Account
from .google_sheets import GoogleSheetsHelper
from rest_framework import serializers

# Serializers
class CategorySerializer(serializers.ModelSerializer):
	class Meta:
		model = Category
		fields = '__all__'

class IncomeSerializer(serializers.ModelSerializer):
	class Meta:
		model = Income
		fields = '__all__'

class ExpenseSerializer(serializers.ModelSerializer):
	class Meta:
		model = Expense
		fields = '__all__'

class BudgetSerializer(serializers.ModelSerializer):
	class Meta:
		model = Budget
		fields = '__all__'

		# Google Sheets config (update these with your actual values)
		# GOOGLE_SHEETS_CREDENTIALS = 'path/to/credentials.json'
		# GOOGLE_SHEETS_ID = 'your_spreadsheet_id'

		# def update_google_sheet(action, model_name, instance):
		# 	helper = GoogleSheetsHelper(GOOGLE_SHEETS_CREDENTIALS, GOOGLE_SHEETS_ID)
		# 	# Example: You can customize the range and values as needed
		# 	range_name = f'{model_name}!A1'
		# 	values = [[action, str(instance)]]
		# 	helper.write_sheet(range_name, values)



class AccountBalanceView(APIView):
	def get(self, request, user_id):
		try:
			account = Account.objects.get(user__id=user_id)
			return Response({'user_id': user_id, 'balance': account.balance}, status=status.HTTP_200_OK)
		except Account.DoesNotExist:
			return Response({'error': 'Account not found'}, status=status.HTTP_404_NOT_FOUND)
		

class CategoryViewSet(viewsets.ModelViewSet):
	queryset = Category.objects.all()
	serializer_class = CategorySerializer
	permission_classes = [permissions.AllowAny]

class IncomeViewSet(viewsets.ModelViewSet):
	queryset = Income.objects.all()
	serializer_class = IncomeSerializer
	permission_classes = [permissions.AllowAny]

	def perform_create(self, serializer):
		instance = serializer.save()
		#update_google_sheet('create', 'Income', instance)
		# Update account balance
		account, created = Account.objects.get_or_create(user=instance.user)
		account.balance += instance.amount
		account.save()

	def perform_update(self, serializer):
		instance = serializer.save()
		#update_google_sheet('update', 'Income', instance)

	def perform_destroy(self, instance):
		#update_google_sheet('delete', 'Income', instance)
		instance.delete()

class ExpenseViewSet(viewsets.ModelViewSet):
	queryset = Expense.objects.all()
	serializer_class = ExpenseSerializer
	permission_classes = [permissions.AllowAny]

	def perform_create(self, serializer):
		instance = serializer.save()
		#update_google_sheet('create', 'Expense', instance)

		# Update account balance only for debit expenses
		if instance.transaction_type == 'debit':
			account, created = Account.objects.get_or_create(user=instance.user)
			account.balance -= instance.amount
			account.save()

	def perform_update(self, serializer):
		instance = serializer.save()
		#update_google_sheet('update', 'Expense', instance)

	def perform_destroy(self, instance):
		#update_google_sheet('delete', 'Expense', instance)
		instance.delete()

class BudgetViewSet(viewsets.ModelViewSet):
	queryset = Budget.objects.all()
	serializer_class = BudgetSerializer
	permission_classes = [permissions.AllowAny]

	def perform_create(self, serializer):
		instance = serializer.save()
		#update_google_sheet('create', 'Budget', instance)

	def perform_update(self, serializer):
		instance = serializer.save()
		#update_google_sheet('update', 'Budget', instance)

	def perform_destroy(self, instance):
		#update_google_sheet('delete', 'Budget', instance)
		instance.delete()


class UserMonthlySummaryView(APIView):
	def get(self, request, user_id):
		today = timezone.now().date()
		month_start = today.replace(day=1)

		# Total income for this month
		total_income = Income.objects.filter(user__id=user_id, date__gte=month_start, date__lte=today).aggregate(Sum('amount'))['amount__sum'] or 0

		# Total debit expense for this month
		total_debit_expense = Expense.objects.filter(user__id=user_id, transaction_type='debit', date__gte=month_start, date__lte=today).aggregate(Sum('amount'))['amount__sum'] or 0

		# Total credit expense for this month
		total_credit_expense = Expense.objects.filter(user__id=user_id, transaction_type='credit', date__gte=month_start, date__lte=today).aggregate(Sum('amount'))['amount__sum'] or 0

		# Account balance
		try:
			account = Account.objects.get(user__id=user_id)
			balance = account.balance
		except Account.DoesNotExist:
			balance = 0

		return Response({
			'user_id': user_id,
			'month': today.strftime('%Y-%m'),
			'total_income': total_income,
			'total_debit_expense': total_debit_expense,
			'total_credit_expense': total_credit_expense,
			'account_balance': balance
		}, status=status.HTTP_200_OK)
	

class TotalExpensesByCategoryView(APIView):
	def get(self, request, user_id):
		expenses = Expense.objects.filter(user__id=user_id).values('category__name').annotate(total=Sum('amount')).order_by('-total')
		result = [
			{'category': e['category__name'], 'total_expense': e['total']} for e in expenses
		]
		return Response(result, status=status.HTTP_200_OK)
	
class IncomesByUserView(APIView):
	def get(self, request, user_id):
		incomes = Income.objects.filter(user__id=user_id)
		serializer = IncomeSerializer(incomes, many=True)
		return Response(serializer.data, status=status.HTTP_200_OK)

class ExpensesByUserView(APIView):
	def get(self, request, user_id):
		expenses = Expense.objects.filter(user__id=user_id)
		serializer = ExpenseSerializer(expenses, many=True)
		return Response(serializer.data, status=status.HTTP_200_OK)