from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Todo


def signIn(request):
    if request.method == "POST":
        fnm=request.POST.get('fnm')
        email=request.POST.get("emailid")
        pwd=request.POST.get('pwd')
        
        my_user=User.objects.create_user(fnm, email, pwd)
        my_user.save()
        return redirect("login/")
    return render( request , r'todo\signin.html')



def logIn(request):
    if request.method == "POST":
        fnm=request.POST.get('fnm')
        pwd=request.POST.get('pwd')

        user=authenticate(request, username=fnm, password=pwd)
        if user is not None:
            login(redirect,user)
            return redirect("todo_page/")
        else:
            return redirect('login/')
    
    
    return render(request, r'todo\login.html')


def todo(request):
    if request.method=='POST':
        title=request.POST.get('title')
        task=Todo(title=title, user=request.user)
        task.save()
        res=Todo.objects.filter(user=request.user).order_by('-date')
        return redirect('todo_page/', {'res' : res})

    return render(request, r'todo\todo.html')


def signout(request):
    logout(request)
    return redirect('/login')