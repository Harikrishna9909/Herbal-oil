from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.contrib.auth.models import User

from my_admin.models import Customer, Product


def home(request):
    return render(request, 'home.html')


def About(request):
    return render(request, 'About.html')


def Benefits(request):
    return render(request, 'Benefits.html')


def Contact(request):
    return render(request, 'Contact.html')


def Products(request):
    return render(request, 'Products.html')




# -------------- USER AUTH ------------------

def Sign_Up(request):
    if request.method == 'POST':
        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password == confirm_password:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            customer = Customer.objects.create(
                user=user,
                mobile_number=phone,
                age=age,
                gender=gender
            )
            messages.success(request, "You have successfully registered")
            return redirect('Login_view')

        else:
            messages.error(request, "Passwords don't match.")
            return redirect('Sign_Up')

    return render(request, 'Sign_Up.html')



def Login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)

            # If user is admin → redirect to Django admin dashboard
            if user.is_superuser:
                return redirect('admin_dashboard')

            # Normal user redirect
            return redirect('customer_dashboard')

        else:
            messages.error(request, "Username or password is incorrect.")
            return redirect('Login_view')

    return render(request, 'Login_view.html')




# ---------------- ADMIN PRODUCT CRUD ------------------


def admin_dashboard(request):
    return render(request, 'admin_dashbord.html')


def all_products(request):
    products = Product.objects.all()
    if request.method == 'POST':
        product_name = request.POST.get('product_name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        stock = request.POST.get('stock')
        available = request.POST.get('availability')
        image = request.FILES.get('image')

        product = Product.objects.create(product_name=product_name, description=description, price=price, stock=stock,
                                         available=available, image=image)
        product.save()
        messages.success(request, "You have successfully product added")
        return redirect('all_products')
    return render(request, 'All_products.html',{'products':products})


def add_product(request):
    if request.method == 'POST':
        product_name = request.POST.get('product_name')
        description = request.POST.get('description')
        product_price = request.POST.get('price')
        stock = request.POST.get('stock')
        available =request.POST.get('available')
        image = request.FILES.get('image')

        product=Product()
        product.product_name=product_name
        product.description=description
        product.price=product_price
        product.stock=stock
        if available == 'on':
            product.available=True
        else:
            product.available=False
        product.image=image
        product.save()
        messages.success(request, 'Product added successfully!')
        return redirect('all_products')

    return render (request, 'add_products.html')


def edit_product(request, product_id):
    """Load existing product into form"""
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        product.name = request.POST.get("product_name")
        product.price = request.POST.get("price")
        product.stock = request.POST.get("stock")
        product.description = request.POST.get("description")
        available = request.POST.get("available")

        if available == 'on':
            product.available=True
        else:
            product.available=False

        if 'image' in request.FILES:
            product.image = request.FILES['image']
        product.save()

        messages.success(request, "Product updated successfully!")
        return redirect('all_products')

    return render(request, 'edit_product.html', {'product': product})


def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    messages.success(request, "Product deleted successfully!")
    return redirect('all_products')


#--------------------------------Customer-----------------------------------

def all_customers(request):

    return render(request, 'all_customers.html')







