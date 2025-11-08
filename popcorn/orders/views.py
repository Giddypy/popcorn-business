from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.conf import settings
from django.core.mail import send_mail
from .models import Branch, Order
from .forms import OrderForm
from popcorn.settings import EMAIL_HOST_USER


# TWILIO_SID = getattr(settings, 'TWILIO_SID', None)
# TWILIO_AUTH_TOKEN = getattr(settings, 'TWILIO_AUTH_TOKEN', None)
# TWILIO_FROM_NUMBER = getattr(settings, 'TWILIO_FROM_NUMBER', None)
def index(request):
    return render(request, 'index.html')

def home(request):
    branches = Branch.objects.all()
    return render(request, 'home.html', {'branches': branches})

def branch_detail(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    # Prepopulate form with branch
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            # Notify branch via email
            subject = f"New Order #{order.id} from {order.customer_name}"
            message = (
                f"Branch: {order.branch.name}\n"
                f"Customer: {order.customer_name}\n"
                f"Phone: {order.phone_number}\n"
                f"Address: {order.shipping_address}\n"
                f"Popcorn type: {order.popcorn_type}\n"
                f"Quantity: {order.quantity}\n"
                f"Total: {order.price_total}\n"
                f"Note: {order.note}\n"
                f"Order ID: {order.id}\n"
            )
            recipient = [order.branch.email]
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                recipient,  # Make sure Branch model has an email field
                fail_silently=False
            )
            # if recipient:
            #     try:
            #         send_mail(subject, message, EMAIL_HOST_USER, recipient, fail_silently=False)
            #     except Exception as e:
            #         # You may log this error; for now we continue
            #         print("Email sending error:", e)




            # Optional: send SMS via Twilio if credentials present
            # if TWILIO_SID and TWILIO_AUTH_TOKEN and TWILIO_FROM_NUMBER and order.branch.phone:
            #     try:
            #         from twilio.rest import Client
            #         client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
            #         sms_body = f"New order #{order.id}: {order.quantity} x {order.popcorn_type} for {order.customer_name}. Phone: {order.phone_number}."
            #         client.messages.create(body=sms_body, from_=TWILIO_FROM_NUMBER, to=order.branch.phone)
            #     except Exception as e:
            #         print("Twilio error:", e)

            return redirect(reverse('order_success', args=[order.id]))
    else:
        form = OrderForm(initial={'branch': branch})
    return render(request, 'branch_detail.html', {'branch': branch, 'form': form})

def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, 'order_success.html', {'order': order})
