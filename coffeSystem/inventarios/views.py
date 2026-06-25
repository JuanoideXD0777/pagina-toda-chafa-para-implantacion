from django.shortcuts import render, get_object_or_404, redirect

from django.contrib.auth.decorators import login_required

from django.contrib.auth import authenticate, login, logout

from django.template import loader

from .models import clientes,productos

from .forms import ProductoForm, ClientesForm



# Create your views here.

def inicio(request):

    if request.method == "POST":

        usrin = request.POST.get("username")

        pswin = request.POST.get("password")

        usr = authenticate(request, username=usrin, password=pswin)

        if usr is not None:

            login(request, usr)

            return redirect('home')

        else:

            return render(request, 'login.html', {"error":"usuario o contraseña incorrectos"})

    return render(request, 'login.html')



def logout_rq(request):

    logout(request)

    return redirect('inicio')



@login_required

def home(request):

    prods = productos.objects.all()

    clis = clientes.objects.all()

    template = loader.get_template('menu.html')

    context = {

    'prods': prods,

    'clis': clis,

    }

    return render(request, 'menu.html', context)



def ediP(request, pk):

    # Busca el producto por su ID (pk); si no existe, lanza un error 404

    producto = get_object_or_404(productos, pk=pk)

   

    if request.method == 'POST':

        # Pasamos request.FILES para poder recibir y guardar la imagen cargada

        form = ProductoForm(request.POST, request.FILES, instance=producto)

        if form.is_valid():

            form.save() # Guarda los cambios y la imagen asociada a este ID

            return redirect('home') # Redirige al menu con las tarjetas

    else:

        # Si el usuario solo entra a ver la página, precarga los datos actuales

        form = ProductoForm(instance=producto)

       

    return render(request, 'FinvED.html', {'form': form, 'producto': producto})



def ediC(request, pk):

    clis = get_object_or_404(clientes, pk=pk)

    if request.method == 'POST':

        form = ClientesForm(request.POST, instance=clis)

        if form.is_valid():

            form.save()

            return redirect('home')

    else:

        form = ClientesForm(instance=clis)

    return render(request, 'FcliED.html',{'form': form, 'clientes': clientes})



def agP(request):

    if request.method == 'POST':

        # Pasamos request.POST y request.FILES (por si suben una imagen)

        form = ProductoForm(request.POST, request.FILES)

       

        if form.is_valid():

            form.save() # ¡Aquí ocurre el INSERT automático en la base de datos!

            return redirect('home') # Redirige de vuelta para ver la nueva tarjeta

    else:

        # Si entran por primera vez, mandamos el formulario limpio y vacío

        form = ProductoForm()

       

    return render(request, 'FinvUP.html', {'form': form})



def agC(request):

    if request.method == 'POST':

        # Pasamos request.POST

        form = ClientesForm(request.POST)

       

        if form.is_valid():

            form.save() # ¡Aquí ocurre el INSERT automático en la base de datos!

            return redirect('home') # Redirige de vuelta para ver la nueva tarjeta

    else:

        # Si entran por primera vez, mandamos el formulario limpio y vacío

        form = ClientesForm()

       

    return render(request, 'FcliUP.html', {'form': form})



def eliminar_producto_view(request, pk):

    # producto = get_object_or_404(productos, pk=pk)

    # if request.method == 'POST':

        # producto.delete() # <-- Esta es la línea que borra físicamente la fila en la BD

        # return redirect('home') # Redirige de vuelta al catálogo actualizado

    # return redirect('home')

    pass 

