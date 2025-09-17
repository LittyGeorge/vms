from django.shortcuts import render, redirect, get_object_or_404,HttpResponse
# Create your views here.
from django.contrib.auth.decorators import user_passes_test
from vowner.models import Customer,CustomUser,ServiceRequest,Feedback
from vowner.forms import CustomerForm, Customuserform,FeedbackForm
from mechanic.forms import MechanicForm,MechanicMeetingForm,MechanicAttendanceForm
from mechanic.models import MechanicMeeting,MechanicAttendance
from mechanic.models import Mechanic
from vowner.models import CustomUser


def is_admin(user):
    return user.is_superuser


def reg(request):
    return render(request,'admin_home.html')

@user_passes_test(is_admin)
def view_registered_users(request):
    customers = Customer.objects.select_related('user').all()

    return render(request, 'admin_view_users.html', {
        'customers': customers
    })


def admin_view_customers(request):
    approved_customers = Customer.objects.select_related('user').filter(user__is_active=True)
    pending_customers = Customer.objects.select_related('user').filter(user__is_active=False)
    return render(request, 'admin_approve_cust.html', {
        'approved_customers': approved_customers,
        'pending_customers': pending_customers
    })

def approve_customer(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.is_active = True
    user.save()
    return redirect('admin_view_customers')


def delete_customer(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.delete()
    return redirect('admin_view_customers')


def admin_view_mechanics(request):
    approved_mechanics = Mechanic.objects.select_related('user').filter(user__is_active=True)
    pending_mechanics = Mechanic.objects.select_related('user').filter(user__is_active=False)
    return render(request, 'admin_mechanic_approve.html', {
        'approved_mechanics': approved_mechanics,
        'pending_mechanics': pending_mechanics
    })


def approve_mechanic(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.is_active = True
    user.save()
    return redirect('admin_view_mechanics')


def delete_mechanic(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    user.delete()
    return redirect('admin_view_mechanics')


def admin_view_service_requests(request):
    service_requests = ServiceRequest.objects.all().order_by('-requested_on')
    mechanics = Mechanic.objects.all()
    if request.method == 'POST':
        request_id = request.POST.get('request_id')
        mechanic_id = request.POST.get('mechanic_assigned')

        sr = get_object_or_404(ServiceRequest, id=request_id)
        
        if mechanic_id:
            mechanic = get_object_or_404(Mechanic, id=mechanic_id)
            sr.mechanic_assigned = mechanic
         
            sr.save()
        
        return HttpResponse("successfully assigned")

    return render(request, 'admin_service_view.html', {
        'service_requests': service_requests,
        'mechanics': mechanics,
    })



def admin_feedback_list(request):
    feedbacks = Feedback.objects.all().order_by('-submitted_on')
    return render(request, 'admin_feedback.html', {'feedbacks': feedbacks})


def assign_meeting(request):
    if request.method == 'POST':
        form = MechanicMeetingForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("successfully added")
    else:
        form = MechanicMeetingForm()
    
    return render(request, 'assign_meeting.html', {'form': form})

def admin_view_attendances(request):
    attendances = MechanicAttendance.objects.select_related('mechanic__user').order_by('-date', '-check_in_time')
    return render(request, 'admin_view_attendances.html', {'attendances': attendances})


def admin_service_requests(request):
    service_requests = ServiceRequest.objects.all()  
    return render(request, 'admin_serviceview_update.html', {'updated_services': service_requests})



def admin_service_history(request):
    service_requests = ServiceRequest.objects.all().order_by('-id')  # Latest first
    context = {
        'service_requests': service_requests
    }
    return render(request, 'admin_service_history.html', context)