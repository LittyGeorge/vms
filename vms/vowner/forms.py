from django import forms
from vowner.models import Customer,CustomUser,ServiceRequest,Feedback

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['address','vehicle_name','vehicle_number','problem_description','vehicle_model']



class Customuserform(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name','last_name','email','phone','username','password']



class Edituserform(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name','last_name','email','phone','username']


class AssignMechanicForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['mechanic_assigned']



class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['service_request', 'rating', 'comments']
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5}),
            'comments': forms.Textarea(attrs={'rows': 4}),
        }
