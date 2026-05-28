from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .forms import UserSignupForm, VendorSignupForm
from myapp.models import Profile
from .models import CustomUser
# Create your views here.

def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success('request', 'Login Successful')
            return redirect('index')
        else:
            messges.error(request, 'Invalid Username or Password')
    
    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    messages.success(request, "You have been logout successfully")
    return redirect('index')


def signup(request):
    if request.method == "POST":
        user_form = UserSignupForm(request.POST)
        vendor_form = Vendor.UserSignupForm(request.POST, request.FILES)

    try:

        if user_form.is_valid():
            user = user_form.save(commit=Flase)
            user.is_vendor = user_form.cleaned_data["is_vendor"]
            user.save()
            CustomUser.objects.create(user=user)

            if user.is_vendor and vendor_form.is_valid():
                vendor = vendor_form.save(commit=False)
                vendor.user = user
                vendor.save()
                Profile.objects.create(user=user)
            
            login(request, user)
            return redirect('index')
         else: 
            messages.error(request, "Please Correct the errors below. ")
            return render(request, 'userapp/signup.html', { "user_form" = user_form,
            "vendor_form" = vendor_form})
    
    except Exception as e:
        print(f"Error during signup: {e}")
        messages.error(request, "error occured during signup")
        return render(request, 'userapp/signup.html', { "user_form" = user_form,
        "vendor_form" = vendor_form})
    


    else:
        user_form = UserSignupForm()
        vendor_form = VendorSignupForm()
    
    return render(request, 'userapp/signup.html', {'user_form':user_form, 
    'vendor_form':vendor_form})


