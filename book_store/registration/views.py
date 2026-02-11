from django.shortcuts import render
from .forms import RegistrationForm
from .models import Registration
from django.contrib.auth.hashers import make_password

def registration_form(request):

    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data
            hashPass = make_password(data['password'])

            # Check if email already exists
            if Registration.objects.filter(email=data['email']).exists():
                form.add_error('email', 'Email already registered')
            

            else:
                Registration.objects.create(
                    name=data['name'],
                    email=data['email'],
                    password=hashPass
                )

                return render(request, 'registration/form.html', {
                    'form': RegistrationForm(),
                    'success': "Successful"
                })

    else:
        form = RegistrationForm()

    return render(request, 'registration/form.html', {'form': form})
