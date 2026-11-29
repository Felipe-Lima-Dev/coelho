from django.shortcuts import render, redirect

# Login
def login(request):
    if request.method == 'POST':
        print(request.POST)
        return redirect('signin')
    return render(request, 'login/index.html')

def signin(request):
    return render(request, 'login/cadastrousuario.html')