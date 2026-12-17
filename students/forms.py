from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['full_name','email','phone','age','gender','course','address','is_active']
        widgets = {
            'full_name': forms.TextInput(attrs={'class':'form-control','placeholder':'Enter Full Name'}),
            'email': forms.EmailInput(attrs={'class':'form-control','placeholder':'Enter Email'}),
            'phone': forms.TextInput(attrs={'class':'form-control','placeholder':'10 digit phone'}),
            'age': forms.NumberInput(attrs={'class':'form-control'}),
            'gender': forms.Select(attrs={'class':'form-control'}),
            'course': forms.TextInput(attrs={'class':'form-control','placeholder':'e.g. BCA, B.Tech'}),
            'address': forms.Textarea(attrs={'class':'form-control','rows':3}),
            'is_active': forms.CheckboxInput(attrs={'class':'form-check-input'}),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age and age < 16:
            raise forms.ValidationError("Age must be at least 16")
        return age

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone and (not phone.isdigit() or len(phone) != 10):
            raise forms.ValidationError("Phone must be 10 digits")
        return phone