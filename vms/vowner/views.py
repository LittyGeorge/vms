from django.shortcuts import render, redirect, get_object_or_404,HttpResponse
from django.contrib.auth import get_user_model
from vowner.models import Customer,CustomUser,Feedback
from vowner.forms import CustomerForm,Customuserform,Edituserform,FeedbackForm

User = get_user_model()

def register(request):
     return render(request, 'reg.html')

def create_customer(request):
    if request.method == 'POST':
        print('>>>')
        username = request.POST.get('username')
        print(username)
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        address = request.POST.get('address')
        vehicle_name = request.POST.get('vehicle_name')
        vehicle_model = request.POST.get('vehicle_model')
        vehicle_number = request.POST.get('vehicle_number')
        problem_description = request.POST.get('problem_description')
      
        if User.objects.filter(username=username).exists():
            return HttpResponse("<script>alert('Username already exists');</script>")
        if User.objects.filter(email=email).exists():
            return HttpResponse("<script>alert('Email already exists');</script>")

        forms = Customuserform(request.POST)
        customer  = CustomerForm(request.POST)
        print(forms)
        print(customer)
        if forms.is_valid() and customer.is_valid():
            user = forms.save(commit=False)
            user.is_active=False
            user.set_password(forms.cleaned_data['password'])
            user.save()
            customers = customer.save(commit=False)
            customers.user = user
            customers.save()
            print('??????')
            return HttpResponse("<script>window.alert('successfully saved');window.location='/customer/create/';</script>")

        return redirect('create_customer')
    else:
        return render(request, 'cust.html')


def home(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def service(request):
    return render(request,'service.html')

def contact(request):
    return render(request,'contact.html')


from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.shortcuts import render
from vowner.models import Customer,ServiceRequest
from mechanic.models import Mechanic

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username,password)
        user = authenticate(request, username=username, password=password)
        print(user)
        if user is not None and user.is_active :
            if user.is_superuser == True and user.is_staff == True:
                login(request, user)
                return redirect("back")
            elif user.is_staff == True and user.is_superuser == False:
                login(request, user)
                return redirect("mhome")
            else:
                login(request, user)
                return redirect("chome")
        else:
            return HttpResponse("<h2>Invalid username or password.</h2>")

    return render(request, 'loginpage.html')


def chome(request):
    return render(request, 'cust_home.html')


from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def edit_customer(request):
    user = request.user
    print('//////',user)
    try:
        customer = Customer.objects.get(user=user)
    except Customer.DoesNotExist:
        print('......')
        return HttpResponse("<h2>Customer profile not found.</h2>")

    if request.method == 'POST':
        user_form = Edituserform(request.POST, instance=user)
        customer_form = CustomerForm(request.POST, instance=customer)
        print(user_form.data)
        print(customer_form.data)
        if user_form.is_valid():
            print('????')
            if customer_form.is_valid():
                print('????')
                user_form.save()
                customer_form.save()
                return redirect('chome')
            return redirect('chome')
        else:
            messages.error(request, "Please correct the errors in the form.")
    else:
        user_form = Edituserform(instance=user)
        customer_form = CustomerForm(instance=customer)

    return render(request, 'cust_edit.html', {
        'user_form': user_form,
        'customer_form': customer_form  
    })


def service_request(request):
    user = request.user
    customer = get_object_or_404(Customer, user=user)

    if request.method == 'POST':
        description = request.POST.get('description')

        ServiceRequest.objects.create(
            username=user,
            vehicle_number=customer,
            description=description
        )
        return HttpResponse("Successfully saved!")

    return render(request, 'cust_service.html', {
        'user': user,
        'customer': customer,
    })


def give_feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.username = request.user
            feedback.save()
            return HttpResponse("thanks")  
    else:
        form = FeedbackForm()
    
        return render(request, 'feedback_form.html', {'form': form})
    

def vownerservice_updated(request):
    customer = request.user
    service_requests = ServiceRequest.objects.filter(username=customer)  # Assuming `username` is a ForeignKey to CustomUser

    context = {
        'service_requests': service_requests
    }
    return render(request, 'service_updated.html', context)



def service_history(request):
    customer = request.user
    service_requests = ServiceRequest.objects.filter(username=customer).order_by('-id')  # Latest first

    context = {
        'service_requests': service_requests
    }
    return render(request, 'service_history.html', context)