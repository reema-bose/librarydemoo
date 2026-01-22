from django.contrib.auth import authenticate
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views import View


# Create your views here.
# def register(request):
#     return HttpResponse("Register page")
# # def userlogin(request):
# #     return HttpResponse("User Login page")
# def userlogout(request):
#     return HttpResponse("User Logout page")

# def register(request):
#     return render(request, 'register.html')
# def userlogin(request):
#     return render(request, 'userlogin.html')
# def userlogout(request):
#     #code
#     return redirect('users:userlogin')


from django.contrib.auth.forms import UserCreationForm

from django.views import View
from django.shortcuts import render, redirect
from users.forms import SignUpForm, LoginForm


class RegisterView(View):
    def post(self, request):
        form_instance = SignUpForm(request.POST, request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('users:userlogin')
        # Return form with errors if invalid
        return render(request, 'register.html', {'form': form_instance})

    def get(self, request):
        form_instance = SignUpForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
class LoginView(View):
    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u = data['username']
            p = data['password']
            user=authenticate(username=u, password=p)
            if user:
                login(request, user)
                return redirect('books:home')
            else:
                messages.error(request, 'Invalid username or password.')
                return HttpResponse("Invalid user credentials")

    def get(self,request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request,'userlogin.html',context)


class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('users:userlogin')