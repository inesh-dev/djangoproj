from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import check_password
from .models import Student


def set_cookie(request):
    response = HttpResponse("Cookie Set!")

    # Set a cookie (expires in 30 days)
    response.set_cookie('user', 'John Doe', max_age=86400 * 30)  # 30 days

    # Set multiple cookies
    response.set_cookie('theme', 'dark', max_age=86400 * 30)
    response.set_cookie('language', 'en', max_age=86400 * 30)

    # Secure cookie (HTTPS only, HttpOnly, SameSite)
    # response.set_cookie(
    #     'username',
    #     username,
    #     max_age=86400 * 30,
    #     secure=True,       # Only send over HTTPS
    #     httponly=True,     # JavaScript cannot access
    #     samesite='Strict'  # CSRF protection
    # )

    return response
# views.py
from django.http import HttpResponse


def get_cookie(request):
    # Get single cookie
    user = request.COOKIES.get('user')

    if user:
        return HttpResponse(f"Welcome {user}")
    else:
        return HttpResponse("Cookie not set.")


def show_all_cookies(request):
    # Display all cookies
    output = ""
    for key, value in request.COOKIES.items():
        output += f"{key}: {value}<br>"

    return HttpResponse(output)

def delete_cookie(request):
    response = HttpResponse("Cookie Deleted!")

    # Delete cookie
    response.delete_cookie('user')

    return response

# Create your views here.

# views.py


def student_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            student = Student.objects.get(username=username)
            # Check hashed password
            if check_password(password, student.password):
                request.session['student_id'] = student.id
                request.session['student_name'] = student.name
                return redirect('dashboard')
            else:
                return render(request, 'session/login.html', {
                    'error': 'Invalid username/password'
                })
        except Student.DoesNotExist:
            return render(request, 'session/login.html', {
                'error': 'Invalid username/password'
            })

    return render(request, 'session/login.html')


def dashboard(request):
    # Check if student is logged in
    if 'student_id' not in request.session:
        return redirect('login')

    student_name = request.session.get('student_name')
    return render(request, 'session/dashboard.html', {'name': student_name})


def logout(request):
    # Clear session
    request.session.flush()
    return redirect('login')