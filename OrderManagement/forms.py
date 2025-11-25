from django import forms
from .models import *

class Orders_Form(forms.ModelForm):

    class Meta:

        model = Orders
        fields = ['customer_reference','product_reference','order_number','order_date','quantity']

        widgets={
            'customer_reference':forms.Select(attrs={'class':'form-control'}),
            'product_reference':forms.Select(attrs={'class':'form-control'}),
            'order_number':forms.NumberInput(attrs={'class':'form-control','placeholder':'Enter order number'}),
            'order_date':forms.DateInput(attrs={'class':'form-control','placeholder':'Enter order date'}),
            'quantity':forms.NumberInput(attrs={'class':'form-control'}),

        }