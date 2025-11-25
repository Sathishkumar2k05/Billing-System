from django.shortcuts import render,redirect
from django.views import View
from .models import *
from .forms import *
from django.contrib.auth.mixins import LoginRequiredMixin


class CustomerListView(LoginRequiredMixin, View):

    def get(self, request):

        context = {
            "all_customers":Customer.objects.all()
        }

        return render(request, 'customers.html',context)
    
class CustomerAddView(LoginRequiredMixin, View):

    def get(self, request):

        context = {
            "customer_form":Customer_Form
        }

        return render(request, 'customers_add.html', context)
    
    def post(self, request):

        customer_Form = Customer_Form(request.POST)

        if customer_Form.is_valid():

            customer_Form.save()

        return redirect('/customer/all/customers/')
    
class CustomerUpdateView(LoginRequiredMixin, View):

    def get(self, request, id):

        selected_customer = Customer.objects.get(id = id)

        context = {
            "customer_form" : Customer_Form(instance=selected_customer)
        }

        return render(request, 'customers_add.html',context)

    def post(self, request, id):

        selected_customer = Customer.objects.get(id = id)

        customer_form = Customer_Form(request.POST,instance=selected_customer)

        if customer_form.is_valid():

            customer_form.save()

            return redirect('/customer/all/customers/')

class CustomerDeleteView(LoginRequiredMixin, View):

    def get(self, request, id):

        selected_customer = Customer.objects.get(id = id)

        selected_customer.delete()

        return redirect('/customer/all/customers/')
    
