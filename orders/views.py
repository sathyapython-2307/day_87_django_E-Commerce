from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import Order, Contact

def home(request):
    return render(request, 'orders/home.html')

def place_order(request):
    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            order_id=f"ORD-{Order.objects.count() + 1:04d}",
            total_amount=request.POST.get('total_amount', '100.00')
        )
        
        send_mail(
            'Your Order Confirmation',
            f'''Hello {request.user.username if request.user.is_authenticated else 'Customer'},

Your order #{order.order_id} has been received!
Total amount: ${order.total_amount}

Thank you for shopping with us!''',
            'noreply@example.com',
            [request.user.email if request.user.is_authenticated else 'customer@example.com'],
            fail_silently=False,
        )
        
        return redirect('order_success')
    
    return render(request, 'orders/place_order.html')

def order_success(request):
    return render(request, 'orders/order_success.html')

def contact(request):
    if request.method == 'POST':
        Contact.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            message=request.POST.get('message')
        )
        
        send_mail(
            'New Customer Query',
            f'''New contact form submission:
            
Name: {request.POST.get('name')}
Email: {request.POST.get('email')}
Message: {request.POST.get('message')}''',
            'noreply@example.com',
            ['admin@example.com'],
            fail_silently=False,
        )
        
        return redirect('contact_success')
    
    return render(request, 'orders/contact.html')

def contact_success(request):
    return render(request, 'orders/contact_success.html')