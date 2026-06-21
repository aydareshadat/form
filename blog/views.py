from django.shortcuts import render, redirect
from .forms import PostForm, PostModelForm
from .models import Post, Book, Student, Product
from .forms import RegisterForm, BookForm
from .forms import StudentForm

# Create your views here.

def normal_form(request):

    if request.method == "POST":
        form = PostForm(request.POST)

        if form.is_valid():
            Post.objects.create(
                title=form.cleaned_data['title'],
                content=form.cleaned_data['content']
            )

            return redirect('/')

    else:
        form = PostForm()

    return render(request, 'form.html', {'form': form})


def model_form(request):

    if request.method == "POST":
        form = PostModelForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = PostModelForm()

    return render(request, 'form.html', {'form': form})


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            return render(
                request,
                "success.html"
            )

    else:
        form = RegisterForm()

    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )



def book_list(request):

    books = Book.objects.all()

    return render(
        request,
        'books.html',
        {
            'books': books
        }
    )


def add_book(request):

    if request.method == "POST":

        form = BookForm(request.POST)

        if form.is_valid():

            Book.objects.create(
                title=form.cleaned_data['title'],
                author=form.cleaned_data['author'],
                price=form.cleaned_data['price']
            )

    else:
        form = BookForm()

    return render(
        request,
        'add_book.html',
        {
            'form': form
        }
    )

def student_save(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()

    else:

        form = StudentForm()

    return render(
        request,
        'student.html',
        {
            'form': form
        }
    )

def student_manual(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            student = Student(
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                age=form.cleaned_data['age']
            )

            student.save()

    else:

        form = StudentForm()

    return render(
        request,
        'student.html',
        {
            'form': form
        }
    )

def product_test(request):

    one_product = Product.objects.get(id=1)

    laptops = Product.objects.filter(
        category="Laptop"
    )

    return render(
        request,
        "products.html",
        {
            "one_product": one_product,
            "laptops": laptops
        }
    )