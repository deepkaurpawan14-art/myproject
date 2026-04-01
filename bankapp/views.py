from django.shortcuts import render, redirect
from .models import Customer, Account, Transaction, Admin
from .models import Account


# Home Page
def home(request):
    customers = Customer.objects.all()
    return render(request,'bankapp/home.html',{'customers':customers})

def dashboard(request):
    context = {
        'balance': 50000,  # dynamic later
        'transactions': 12,
        'account_number': 1234567890
    }
    return render(request, 'dashboard.html', context)

# Add Customer
def add_customer(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        address = request.POST['address']

        Customer.objects.create(
            name=name,
            email=email,
            phone=phone,
            address=address
        )

        return redirect('/')

    return render(request,'bankapp/add_customer.html')


# Create Account
def create_account(request):
    if request.method == "POST":
        customer_id = request.POST['customer']
        account_number = request.POST['account_number']
        balance = request.POST['balance']

        customer = Customer.objects.get(id=customer_id)

        Account.objects.create(
            customer=customer,
            account_number=account_number,
            balance=balance
        )

        return redirect('/')

    customers = Customer.objects.all()
    return render(request,'bankapp/create_account.html',{'customers':customers})


# Deposit Money
def deposit(request):
    if request.method == "POST":
        acc = request.POST['account_number']
        amount = float(request.POST['amount'])

        account = Account.objects.get(account_number=acc)
        account.balance += amount
        account.save()

        Transaction.objects.create(
            account=account,
            amount=amount,
            transaction_type="Deposit"
        )

        return redirect('/')

    return render(request,'bankapp/deposit.html')


# Withdraw Money
def withdraw(request):
    if request.method == "POST":
        acc = request.POST['account_number']
        amount = float(request.POST['amount'])

        account = Account.objects.get(account_number=acc)

        if account.balance >= amount:
            account.balance -= amount
            account.save()

            Transaction.objects.create(
                account=account,
                amount=amount,
                transaction_type="Withdraw"
            )

        return redirect('/')

    return render(request,'bankapp/withdraw.html')


# Admin Login
def admin_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        admin = Admin.objects.filter(username=username, password=password)

        if admin:
            return redirect('/')

    return render(request,'bankapp/admin_login.html')

def registration(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        Customer.objects.create(
            username=username,
            password=password
        )

        return redirect('login')

    return render(request, "registration.html")


def login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = Customer.objects.get(username=username, password=password)
            return redirect('dashboard')
        except:
            return render(request, "login.html", {"error":"Invalid Username or Password"})

    return render(request, "login.html")
