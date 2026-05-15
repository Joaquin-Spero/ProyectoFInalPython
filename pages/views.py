from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post
from django.db.models import Q

class HomeView(TemplateView):
    template_name = 'pages/home.html'

class AboutView(TemplateView):
    template_name = 'pages/about.html'

class PostListView(ListView):
    model = Post
    template_name = 'pages/post_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        queryset = super().get_queryset()
        busqueda = self.request.GET.get('buscar')
        
        if busqueda:
            queryset = queryset.filter(
                Q(title__icontains=busqueda) | 
                Q(subtitle__icontains=busqueda) | 
                Q(content__icontains=busqueda)
            )
        
        return queryset
class PostDetailView(DetailView):
    model = Post
    template_name = 'pages/post_detail.html'


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = 'pages/post_form.html'
    fields = ['title', 'subtitle', 'content', 'image'] 
    success_url = reverse_lazy('pages_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    template_name = 'pages/post_form.html'
    fields = ['title', 'subtitle', 'content', 'image']
    success_url = reverse_lazy('pages_list')

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'pages/post_confirm_delete.html'
    success_url = reverse_lazy('pages_list')