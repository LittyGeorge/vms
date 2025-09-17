from django.shortcuts import render, redirect,HttpResponse,get_object_or_404
from django.contrib import messages
from django.contrib.auth import get_user_model
from mechanic.models import Mechanic,MechanicMeeting,MechanicAttendance
from vowner.models import ServiceRequest
from django.utils.timezone import now
from mechanic.forms import MechanicAttendanceForm
from django.utils.timezone import now
from datetime import date


User = get_user_model()

def register_mechanic(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        experience_years = request.POST.get('experience_years')
        address = request.POST.get('address')
        is_available = 'is_available' in request.POST  

       
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return render(request, 'mechanic/register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, 'mechanic/register.html')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            is_staff = True
        )
       
        Mechanic.objects.create(
            user=user,
            experience_years=experience_years,
            address=address,
            is_available=is_available
        )

        messages.success(request, "Mechanic registered successfully!")
        return redirect('login')  

    return render(request, 'mech.html')

def mhome(request):
     return render(request, 'mechanic_home.html')


from mechanic.models import Mechanic

def view_mechanics(request):
    mechanics = Mechanic.objects.all()
    return render (request, 'admin_view_mechanic.html', {'mechanics': mechanics})

def mechanic_view_service_requests(request):
    service_requests = ServiceRequest.objects.all().order_by('-requested_on')
    return render(request, 'mechanic_service_view.html', {
        'service_requests': service_requests
    })

def view_mechanic_meetings(request):
    context = {}
    try:
       
        mechanic = Mechanic.objects.get(user=request.user)        
        upcoming_meetings = MechanicMeeting.objects.filter(
            mechanic=mechanic,
            meeting_date__gte=now()
        ).order_by('meeting_date')

        past_meetings = MechanicMeeting.objects.filter(
            mechanic=mechanic,
            meeting_date__lt=now()
        ).order_by('-meeting_date')

        context['upcoming_meetings'] = upcoming_meetings
        context['past_meetings'] = past_meetings

    except Mechanic.DoesNotExist:
        context['error'] = "No mechanic profile found for your user."

    return render(request, 'mechanic_meeting.html', context)


def mark_attendance(request):
    mechanic = get_object_or_404(Mechanic, user=request.user)

    if request.method == 'POST':
        form = MechanicAttendanceForm(request.POST)
        if form.is_valid():
            attendance = form.save(commit=False)
            attendance.mechanic = mechanic
            attendance.save()
            return HttpResponse("<h3>Attendance successfully marked.</h3>")
    else:
        form = MechanicAttendanceForm()

    return render(request, 'mark_attendances.html', {'form': form})



def mechanic_assigned_services(request):
    user = request.user
    try:
        mechanic = Mechanic.objects.get(user=user)
        print(mechanic)
        assigned_services = ServiceRequest.objects.filter(mechanic_assigned=mechanic).order_by('-requested_on')
    except Mechanic.DoesNotExist:
        assigned_services = []

    return render(request, 'mechanic_assigned_services.html', {
        'assigned_services': assigned_services
    })


def mechanic_assigned_services_update(request):
    print('>>',request.user.id)
    mechanic = Mechanic.objects.get(user=request.user.id)
    print('**********',mechanic)
    assigned_services = ServiceRequest.objects.filter(mechanic_assigned=mechanic)
    print('<<')
    updated_services = []

    if request.method == 'POST':
        request_id = request.POST.get('request_id')
        print('>>>>',request_id)
        new_status = request.POST.get('status')
        print('<<<<<',new_status)
        
        try:
            sr, created = ServiceRequest.objects.get_or_create(mechanic_assigned=mechanic)
            print(sr)
            sr.status = new_status
            sr.save()
            print('////')
            updated_services.append(sr)
        except ServiceRequest.DoesNotExist:
            pass  
    context = {
        'assigned_services': assigned_services,
        'updated_services': updated_services
    }
    return render(request, 'mechanic_assigned_services_update.html', context)