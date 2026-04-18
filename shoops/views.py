from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Book

# Create your views here.
class BookListView(ListView):
    model = Book
    template_name = 'books_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        query = self.request.GET.get('q')
        qs = super().get_queryset()
        if query:
            qs = qs.filter(title__icontains=query)
        return qs

class BookCreateView(CreateView):
    model = Book
    fields = ['title', 'author', 'description']
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

class BookUpdateView(UpdateView):
    model = Book
    fields = ['title', 'author', 'description']
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

# 4. DELETE (O'chirish)
class BookDeleteView(DeleteView):
    model = Book
    template_name = 'book_confirm_delete.html'
    success_url = reverse_lazy('book_list')

