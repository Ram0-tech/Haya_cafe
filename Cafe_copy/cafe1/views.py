from django.shortcuts import render, redirect
from .models import Category, Contact, MenuItem, Reservation, Gallery, User
from .forms import ReservationForm, ContactForm, SignupForm, LoginForm
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.decorators import method_decorator
from django.core.mail import send_mail
from django.contrib import messages




class Home(View):
    def get(self, request):
        savory = Category.objects.filter(type='savory')
        beverages = Category.objects.filter(type='beverage')
        form_instance = ContactForm()
        return render(request, 'home.html', {
            'savory_items': savory,
            'beverage_items': beverages,
            'form': form_instance
        })

    def post(self, request):
        form_instance = ContactForm(request.POST)
        savory = Category.objects.filter(type='savory')
        beverages = Category.objects.filter(type='beverage')

        if form_instance.is_valid():
            form_instance.save()
            messages.success(request, 'Your message has been sent successfully!!!')
            return redirect('home')
        else:
            messages.error(request, 'Please fill the details correctly...')
            return render(request, 'home.html', {
                'savory_items': savory,
                'beverage_items': beverages,
                'form': form_instance
            })


class ItemView(View):
    def get(self, request, pk):
        category = Category.objects.get(id=pk)
        items = category.items.all()
        return render(request, 'items.html', {'cat': category,'items':items})


class Signup(View):
    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            user = form_instance.save(commit=False)
            user.is_active = False
            user.save()
            user.generate_otp()
            send_mail(
                'Haya',
                user.otp,
                'ramprakashkp048@gmail.com',
                [user.email],
                fail_silently=False,
            )
            return redirect('verify')
        return render(request, 'signup.html', {'form': form_instance})

    def get(self, request):
        form_instance = SignupForm()
        return render(request, 'signup.html', {'form': form_instance})


class otp_verification(View):
    def post(self, request):
        o = request.POST['otp']
        try:
            u = User.objects.get(otp=o)
            u.is_active = True
            u.is_verified = True
            u.otp = None
            u.save()
            return redirect('reservation')
        except:
            messages.error(request, 'Invalid OTP')
            return redirect('verify')

    def get(self, request):
        return render(request, 'otp_verification.html')


class Signin(View):
    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            name = form_instance.cleaned_data['username']
            password = form_instance.cleaned_data['password']
            user = authenticate(username=name, password=password)
            if user is not None:
                login(request, user)
                return redirect('reservation')
            else:
                messages.error(request, 'Invalid credentials')
                return render(request, 'signin.html', {'form': form_instance})

    def get(self, request):
        form_instance = LoginForm()
        return render(request, 'signin.html', {'form': form_instance})


@method_decorator(login_required, name='dispatch')
class Signout(View):
    def get(self, request):
        logout(request)
        return redirect('home')


class GalleryView(View):
    def get(self, request):
        g = Gallery.objects.all()
        return render(request, 'gallery.html', {'gallery': g})


@method_decorator(login_required,name='dispatch')
class Reservation(View):
    def get(self,request):
        form_instance = ReservationForm()
        return render(request,'reservation.html',{'form':form_instance})
    def post(self,request):
        form_instance = ReservationForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            messages.success(request, "Reservation successful!")
            return redirect('reservation')
        else:
            messages.error(request,'Please fill the details correctly...')
            return render(request, 'reservation.html', {'form': form_instance})

