from django.shortcuts import models

class add_customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name


class Transaction(models.Model):
    account = models.IntegerField()
    amount = models.FloatField()
    transaction_type = models.CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True)

    def  __str__(self):
        return self.account
    

class Account(models.Model):
    name = models.CharField(max_length=100)
    account_number = models.CharField(max_length=20)
    balance = models.IntegerField()    
