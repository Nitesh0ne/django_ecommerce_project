from django import forms
from django.contrib.auth.forms import UserCreationForm


class UsersSignupForm(UserCreationForm):
    is_vendor = forms.BooleanField(required=False, help_text="Check if you want to register as a vendor.")

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password2', "is_vendor"]




class VendorSignupForm(forms.ModelForm):
    class Meta:
        model = Vendor 
        fields = ['store_name', 'description', 'logo']