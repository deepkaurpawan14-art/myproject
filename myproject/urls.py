from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home),
    path('dashboard/', views.dashboard),

    # auth
    path('login/', views.Login, name='login'),
    path('logout/', views.Logout),
    path('registration/', views.registration),
    path('credential/', views.credential),

    # account
    path('create/', views.create_account),
    path('customer/', views.customer_details),

    # transactions
    path('deposit/', views.deposit),
    path('withdraw/', views.withdraw),
    path('transfer/', views.transfer),

    # info
    path('balance/', views.balance),
    path('history/', views.transaction_history),
]