from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Todo


def signIn(request):
    if request.method == "POST":
        fnm=request.POST.get('fnm')
        email=request.POST.get("emailid")
        pwd=request.POST.get('pwd')
        
        my_user=User.objects.create_user(fnm, email, pwd)
        my_user.save()
        return redirect("/login")
    return render( request , r'todo\signin.html')



def logIn(request):
    if request.method == "POST":
        fnm=request.POST.get('fnm')
        pwd=request.POST.get('pwd')

        user=authenticate(request, username=fnm, password=pwd)
        if user is not None:
            login(request,user)
            return redirect("/todo_page")
        else:
            return redirect('/login')
    
    
    return render(request, r'todo\login.html')

@login_required(login_url='/login')
def todo(request):
    if request.method=='POST':
        title=request.POST.get('title')
        task=Todo(title=title, user=request.user)
        task.save()
        res=Todo.objects.filter(user=request.user).order_by('-date')
        return redirect('/todo_page', {'res' : res})
    res=Todo.objects.filter(user=request.user).order_by('-date')
    return render(request, r'todo\todo.html', {'res' : res} )


@login_required(login_url='/login')
def edit_todo(request,srno):
    if request.method =='POST':
        title=request.POST.get('title')
        task=Todo.objects.get(srno=srno)
        task.title=title
        task.save()
        return redirect('/todo_page')
    
    res= Todo.objects.get(srno=srno)
    return render(request, r'todo\edit_todo.html',{'res' : res})


def delete_todo(request,srno):
    print(srno)
    obj=Todo.objects.get(srno=srno)
    obj.delete()
    return redirect('/todopage')


def signout(request):
    logout(request)
    return redirect('/login')


