from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse

from django.views.decorators.http import require_GET, require_POST, require_http_methods
from django.views import View

# FBV
# Create your views here.
def orders(request):
    return HttpResponse("Showing all orders");

def single_order(request, id):
    return HttpResponse(f"Showing single order {id}");

def products(request, category, status):
    page = request.GET.get('page',1)
    per_page = request.GET.get('per_page',10)
    return HttpResponse(f"Showing {per_page} prducts from {category} category with {status} status, page = {page}");


# @require_GET
@require_http_methods(['GET','POST'])
def form_demo(request):
    if request.method == 'GET':
        return render(request, 'form.html')
    elif request.method == 'POST':
        name = request.POST.get('name','guest')
        email = request.POST.get('email')
        return HttpResponse(f"Form Submitted with {name} and {email}")
    
    
class FormView(View):
    # http_method_names = ['get', 'post']
    def get(self, request):
        return render(request,'form-cbv.html')
        
    def post(self, request):
        name = request.POST.get('name','guest')
        email = request.POST.get('email')
        return HttpResponse(f"Form Submitted with {name} and {email}")
    
class ProductView(View):
    def get(self, request, id):
        return HttpResponse(f"Product with id = {id}")

todos = []
class TaskView(View):
    def get(self, request):
        context = {
            'todos':todos
        }
        return render(request, 'todos.html', context)

    def post(self, request):
        task = request.POST.get('task', '').strip()
        if task:
            todos.append(task)
            
        # context = {
        #     'todos':todos
        # }
        
        # return render(request, 'todos.html', context)
        return redirect('/demo/tasks/')
