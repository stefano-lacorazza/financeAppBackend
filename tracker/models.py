
from django.db import models

class Category(models.Model):
	name = models.CharField(max_length=255, unique=True)

	def __str__(self):
		return self.name\


class User(models.Model):
	username = models.CharField(max_length=255, unique=True)

	def __str__(self):
		return self.username


class Income(models.Model):
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	date = models.DateField()
	description = models.TextField(blank=True, null=True)
	user = models.ForeignKey(User, on_delete=models.CASCADE)

	def __str__(self):
		return f"{self.category}: {self.amount} on {self.date}"


class Expense(models.Model):
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	date = models.DateField()
	description = models.TextField(blank=True, null=True)
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	transaction_type = models.CharField(max_length=6, choices=[('credit', 'Credit'), ('debit', 'Debit')])
	
	def __str__(self):
		return f"{self.category}: {self.amount} on {self.date}"

class Budget(models.Model):
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	limit = models.DecimalField(max_digits=10, decimal_places=2)

	def __str__(self):
		return f"{self.category}: {self.limit}"
	
class Account(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	balance = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)

	def __str__(self):
		return f"{self.user.username}: {self.balance}"
