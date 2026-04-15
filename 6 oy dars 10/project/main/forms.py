from django import forms 

from .models import Brand , Cars

class CarForm(forms.ModelForm):
    class Meta:
        model = Cars
        fields = "__all__" 
        widgets = {
            'name' : forms.TextInput(attrs={
                "class" : "form-control"
            }) , 
            'year' : forms.NumberInput(attrs={
                'class' : "form-control"
            }) ,
            'mileage' : forms.NumberInput(attrs={
                'class' : 'form-control'
            }) , 
            'color' : forms.TextInput(attrs={
                'class' : 'form-control'
            }) , 
            'brand' : forms.Select(attrs={
                'class' : 'form-select'
            }) , 
            'images' : forms.FileInput(attrs={
                'class' : 'form-control'
            })
        }


class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = "__all__"
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'founder': forms.TextInput(attrs={'class': 'form-control'}),
            'logo': forms.FileInput(attrs={'class': 'form-control'}),
        }