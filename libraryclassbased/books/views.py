from django.shortcuts import render,redirect
from django.http import HttpResponse
from books.forms import BookForm
from django.views import View


# Create your views here.
# def home(request):
#     return HttpResponse("Home page")
# def addbooks(request):
#     return HttpResponse("Add books")
# def viewbooks(request):
#     return HttpResponse("View books")

# def home(request):
#     return render(request, 'adminhome.html')
from django.views import View
class Home(View):
    def get(self, request):
        return render(request,'home.html')

from books.models import Book
# def addbooks(request):
#     if request.method == "GET":
#         form_instance = BookForm()
#         context= {'form': form_instance}
#         return render(request, 'addbooks.html', context)
#     if request.method == "POST":
#         # print(request.POST)
#         # print(request.FILES)
#         form_instance = BookForm(request.POST,request.FILES)
#         if form_instance.is_valid():
#             # data=form_instance.cleaned_data
#             # b=Book.objects.create(**data)
#             # b.save()
#             form_instance.save()
#             return redirect('books:viewbooks')

class AddBooks(View):
    def get(self, request):
         form_instance = BookForm()
         context= {'form': form_instance}
         return render(request, 'addbooks.html', context)
    def post(self, request):
        form_instance = BookForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')

# def viewbooks(request):
#     #processing code
#     b=Book.objects.all()
#     print(b)
#     context= {'books':b}
#     return render(request,'viewbooks.html',context)

class ViewBooks(View):
    def get(self, request):
        b=Book.objects.all()
        print(b)
        context= {'books':b}
        return render(request,'viewbooks.html',context)

# def detail(request,i):
#     if request.method == "GET":
#         b=Book.objects.get(id=i)
#         context= {'book':b}
#         return render(request,'detail.html',context)

class Detail(View):
    def get(self, request,i):
        book=Book.objects.get(id=i)
        context= {'book':book}
        return render(request,'detail.html',context)

# def delete(request,i):
#     if request.method == "GET":
#         b=Book.objects.get(id=i)
#         b.delete()
#         return redirect('books:viewbooks')

class Delete(View):
    def get(self, request,i):
        b=Book.objects.get(id=i)
        b.delete()
        return redirect('books:viewbooks')

# def edit(request,i):
#     if request.method == "POST":
#         b=Book.objects.get(id=i)
#         form_instance = BookForm(request.POST,request.FILES,instance=b)
#         if form_instance.is_valid():
#             form_instance.save()
#             return redirect('books:viewbooks')
#     if request.method == "GET":
#         b=Book.objects.get(id=i)
#         form_instance = BookForm(instance=b)
#         context= {'form': form_instance}
#         return render(request,'edit.html',context)

class EditBooks(View):
    def get(self, request,i):
        b=Book.objects.get(id=i)
        form_instance = BookForm(instance=b)
        context= {'form': form_instance}
        return render(request,'edit.html',context)
    def post(self, request,i):
        b=Book.objects.get(id=i)
        form_instance = BookForm(request.POST,request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('books:viewbooks')
        context= {'form': form_instance}
        return render(request,'edit.html',context)

#
from django.db.models import Q
#
#
# def search(request):
#     query = request.GET.get("q", "")  # default empty string if 'q' not present
#     if query:
#         books = Book.objects.filter(
#             Q(title__icontains=query) |
#             Q(author__icontains=query) |
#             Q(price__icontains=query) |
#             Q(language__icontains=query)
#         )
#     else:
#         books = Book.objects.none()  # empty queryset
#
#     context = {'books': books}
#     return render(request, 'search.html', context)

class SearchView(View):
    def get(self, request):
        query = request.GET.get("q", "")
        if query:
            books = Book.objects.filter(
                Q(title__icontains=query) |
                Q(author__icontains=query) |
                Q(price__icontains=query) |
                Q(language__icontains=query)
            )
        else:
            books = Book.objects.none()

        context = {'books': books}
        return render(request, 'search.html', context)