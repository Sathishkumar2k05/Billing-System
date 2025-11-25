from django import forms
from .models import *

class Customer_Form(forms.ModelForm):

    class Meta:

        model = Customer
        fields= '__all__'

        widgets={
            'customer_name':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter customer name'}),
            'customer_since':forms.TextInput(attrs={'class':'form-control','placeholder':'YYYY-MM-DD'}),
            'price':forms.NumberInput(attrs={'class':'form-control'}),
            'gst':forms.NumberInput(attrs={'class':'form-control'}),
        }

