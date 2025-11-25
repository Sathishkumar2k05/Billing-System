from django.shortcuts import render,redirect
from .models import *
from .forms import *
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View


class OrdersListView(LoginRequiredMixin, View):

    def get(self, request):

        context = {
            'all_orders':Orders.objects.all()
        }

        return render(request, 'orders.html', context)
    
class OrdersAddView(LoginRequiredMixin, View):

    def get(self, request):

        context={
            'order_form' : Orders_Form()
        }

        return render(request,'orders_add.html',context)
    
    def post(self, request):

        selected_product = Product.objects.get(id=request.POST['product_reference'])

        amount = float(selected_product.price) * float(request.POST['quantity'])

        gst_amount = (amount * selected_product.gst) /100

        bill_amount = amount + gst_amount

        new_order = Orders(customer_reference_id = request.POST['customer_reference'],
        product_reference_id=request.POST['product_reference'],order_number=request.POST['order_number'],order_date=request.POST['order_date'],quantity= request.POST['quantity'],amount = amount,gst_amount = gst_amount,bill_amount = bill_amount)

        new_order.save()

        return redirect('/orders/orders/')
    
class OrdersUpdateView(LoginRequiredMixin, View):

    def get(self, request, id):

        order = Orders.objects.get(id=id)

        context={
            'order_form':Orders_Form(instance=order)
        }

        return render(request,'orders_add.html',context)
    
    def post(self, request, id):

        selected_product = Product.objects.get(id=request.POST['product_reference'])

        amount = float(selected_product.price) * float(request.POST['quantity'])

        gst_amount = (amount * selected_product.gst) /100

        bill_amount = amount + gst_amount

        order_filter=Orders.objects.filter(id=id)

        order_filter.update(customer_reference_id = request.POST['customer_reference'],
        product_reference_id=request.POST['product_reference'],order_number=request.POST['order_number'],order_date=request.POST['order_date'],quantity= request.POST['quantity'],amount = amount,gst_amount = gst_amount,bill_amount = bill_amount)

        return redirect('/orders/orders/')
    
class OrdersDeleteView(LoginRequiredMixin, View):

    def get(self, request, id):

        order = Orders.objects.get(id=id)

        order.delete()

        return redirect('/orders/orders/')