from django.shortcuts import render , redirect
from django.http import HttpRequest
from .models import Brand , Cars
from .forms import CarForm , BrandForm

def home(request):
    cars = Cars.objects.all()
    brands = Brand.objects.all()

    context = {
        "cars" : cars,
        "brands" : brands , 
        'title' : "Najot Cars"
    }

    return render(request , "main/index.html" , context) 
 

def detail(request , car_id):

    brands  = Brand.objects.all()
    car = Cars.objects.get(id= car_id)

    context = {
        "car" : car,
        'brands' :brands , 
        'title' : car.name
    } 




    return render(request , "main/detail.html" , context)

def car_by_brand(request , brand_id):

    brands = Brand.objects.all()
    brand = Brand.objects.get(id = brand_id)
    cars = Cars.objects.filter(brand_id = brand_id)

    context = {
        'brands' : brands,
        "cars":cars , 
        'title' : brand.name
    }

    return render(request , "main/index.html" , context)

def add_car(request:HttpRequest):
    if request.user.is_staff :
        if request.method == "POST" : 
            form = CarForm(data=request.POST , files=request.FILES)
            if form.is_valid():
                car = form.save()
                return redirect('detail' , car_id = car.id)
        
        form = CarForm()
        context = {
            'form' : form 
        }
        
        return render(request , "main/add_car.html" , context)

    else:
        return redirect('home')

def add_brand(request : HttpRequest):
    if request.user.is_staff :
        if request.method == "POST":
            form = BrandForm(data=request.POST , files=request.FILES)
            if form.is_valid():
                brand = form.save()
                return redirect("home")
            
        form = BrandForm()
        context = {
            'form' : form
        }

        return render(request , 'main/add_brand.html' , context) 

    else:
        return redirect('home')
    

def update_car(request : HttpRequest , pk):
    if request.user.is_staff :
        car = Cars.objects.get(pk=pk)
        if request.method == 'POST':
            form = CarForm(data=request.POST , files=request.FILES , instance=car)

            if form.is_valid():
                form.save()
                return redirect("detail" , car_id = car.id)
            
        form = CarForm(instance=car)
        context = {
            'car' : car, 
            'form' : form
        }

        return render(request , 'main/add_car.html' , context)
    else:
        return redirect('home')
    
def update_brand(request : HttpRequest , pk):

    if request.user.is_staff():
        brand = Brand.objects.get(pk=pk)
        if request.method == "POST":
            form = BrandForm(data=request.POST , files=request.FILES , instance=brand)

            if form.is_valid():
                form.save()
                return redirect('home')
        
        form = BrandForm(instance=brand)
        context = {
            'brand' : brand,
            'form' : form
        }

        return render(request , 'main/add_brand.html'  , context)
    else:
        return redirect('home')   

def delete_car(request : HttpRequest ,pk:int):
    if request.user.is_staff :
        car = Cars.objects.get(pk=pk)
        if request.method == 'POST':
            car.delete()
            return redirect('home')
        
        context = {
            'car' : car
        }

        return render(request , "main/confirm_delete.html" , context)
    
    else:
        return redirect('home')

def delete_brand(request : HttpRequest , pk : int):
    if request.user.is_staff():
        brand = Brand.objects.get(pk=pk)
        if request.method == "POST":
            brand.delete()
            return redirect('home')
    
        context = {
            'brand' : brand
        }

        return render(request , 'main/confirm_delete' , context)

    else : 
        return redirect('home')