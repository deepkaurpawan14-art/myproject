from django.db import models

class Customer(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField(null=True, blank=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.refresh_from_db

class Account(models.Model):
    account_number = models.CharField(max_length=20)
    name = models.CharField(max_length=100)
    balance = models.FloatField()

    def __str__(self):
        return self.account_number

class Transaction(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    amount = models.FloatField()
    transaction_type = models. CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.account