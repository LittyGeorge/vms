from django import forms
from mechanic.models import Mechanic,MechanicMeeting,MechanicAttendance
from vowner.models import CustomUser

class MechanicForm(forms.ModelForm):
    class Meta:
        model = Mechanic
        fields = '__all__'

class Customuserform(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name','last_name','email','phone','username']


class MechanicMeetingForm(forms.ModelForm):
    class Meta:
        model = MechanicMeeting
        fields = ['mechanic', 'meeting_date', 'location', 'note']
        widgets = {
            'meeting_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
class MechanicAttendanceForm(forms.ModelForm):
    class Meta:
        model = MechanicAttendance
        fields = ['note']
        widgets = {
            'note': forms.TextInput(attrs={'placeholder': 'Optional note...'}),
        }