from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from .models import Customer, Account, Transaction


#  HOME & DASHBOARD

def home(request):
    return render(request, "home.html")


def dashboard(request):
    return render(request, "Dashboard.html")


# AUTH

def registration(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, "registration.html", {"error": "Username already exists"})

        User.objects.create_user(username=username, password=password)

        return render(request, 'credential.html', {
            'username': username,
            'password': password
        })

    return render(request, "registration.html")


def Login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            auth_login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, "login.html")


def Logout(request):
    logout(request)
    return redirect('/')


# CUSTOMER & ACCOUNT

def create_account(request):
    if request.method == "POST":
        name = request.POST.get('name')
        acc_no = request.POST.get('account')
        balance = request.POST.get('balance')

        
        Account.objects.create(
            name=name,
            account_number=acc_no,
            balance=float(balance)
        )

        return redirect('/dashboard/')

    return render(request, 'create_account.html')


def customer_details(request):
    accounts = Account.objects.all()
    return render(request, "customer_details.html", {'customers': accounts})


# TRANSACTIONS 

def deposit(request):
    if request.method == "POST":
        acc_no = request.POST.get('account_number')
        amount = float(request.POST.get('amount'))

        account = get_object_or_404(Account, account_number=acc_no)
        account.balance += amount
        account.save()

        Transaction.objects.create(
            account=account,
            amount=amount,
            transaction_type="Deposit"
        )

        return redirect('/dashboard/')

    return render(request, 'deposit.html')


def withdraw(request):
    if request.method == "POST":
        acc_no = request.POST.get('account_number')
        amount = float(request.POST.get('amount'))

        account = get_object_or_404(Account, account_number=acc_no)

        if account.balance >= amount:
            account.balance -= amount
            account.save()

            Transaction.objects.create(
                account=account,
                amount=amount,
                transaction_type="Withdraw"
            )
        else:
            return render(request, 'withdraw.html', {"error": "Insufficient balance"})

        return redirect('/dashboard/')

    return render(request, 'withdraw.html')


def transfer(request):
    if request.method == "POST":
        from_acc = request.POST.get('from_account')
        to_acc = request.POST.get('to_account')
        amount = float(request.POST.get('amount'))

        sender = get_object_or_404(Account, account_number=from_acc)
        receiver = get_object_or_404(Account, account_number=to_acc)

        if sender.balance >= amount:
            sender.balance -= amount
            receiver.balance += amount

            sender.save()
            receiver.save()

            Transaction.objects.create(account=sender, amount=amount, transaction_type="Transfer Out")
            Transaction.objects.create(account=receiver, amount=amount, transaction_type="Transfer In")

            return redirect('/dashboard/')
        else:
            return render(request, 'transfer.html', {"error": "Insufficient balance"})

    return render(request, "transfer.html")


#  BALANCE

def balance(request):
    if request.method == "POST":
        acc_no = request.POST.get('account_number')
        account = get_object_or_404(Account, account_number=acc_no)

        return render(request, 'balance.html', {'account': account})

    return render(request, 'balance.html')


def transaction_history(request):
    transactions = Transaction.objects.all().order_by('-date')
    return render(request, "transaction_history.html", {'transactions': transactions})


def credential(request):
    return render(request, 'credential.html')