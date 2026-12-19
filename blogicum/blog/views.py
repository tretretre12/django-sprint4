from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    CreateView, DeleteView, DetailView, ListView, UpdateView
)

from blog.models import Category, Post, Comment
from .forms import EditProfileForm, CommentForm, PostForm
from .utils import get_published_posts, get_published_posts_with_comments
from .mixins import OnlyAuthorMixin, CommentEditMixin


User = get_user_model()


class IndexView(ListView):
    template_name = 'blog/index.html'
    paginate_by = 10

    def get_queryset(self):
        return get_published_posts_with_comments(self.request.user, True)


class CategoryPostsView(ListView):
    template_name = 'blog/category.html'
    paginate_by = 10

    def get_queryset(self):
        category = get_object_or_404(
            Category.objects.filter(
                slug=self.kwargs['category_slug'],
                is_published=True
            )
        )
        post_list = get_published_posts_with_comments(
            self.request.user, True
        ).filter(
            category=category
        )
        self.kwargs['category'] = category
        return post_list

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.kwargs['category']
        return context


class PostDetailView(DetailView):
    template_name = 'blog/detail.html'
    model = Post
    pk_url_kwarg = 'post_id'

    def get_queryset(self):
        return get_published_posts_with_comments(self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CommentForm()
        context['comments'] = (
            self.object.comments.select_related('author')
        )
        return context


class PostCreateView(LoginRequiredMixin, CreateView):
    template_name = 'blog/create.html'
    model = Post
    form_class = PostForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy(
            'blog:profile',
            kwargs={'username': self.request.user.username}
        )


class PostEditView(OnlyAuthorMixin, UpdateView):
    template_name = 'blog/create.html'
    model = Post
    form_class = PostForm
    pk_url_kwarg = 'post_id'

    def handle_no_permission(self):
        return redirect('blog:post_detail', post_id=self.kwargs['post_id'])

    def get_queryset(self):
        return get_published_posts(self.request.user)


class PostDeleteView(OnlyAuthorMixin, DeleteView):
    template_name = 'blog/create.html'
    model = Post
    success_url = reverse_lazy('blog:index')
    pk_url_kwarg = 'post_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'].instance = context['post']
        return context


class ProfileView(ListView):
    template_name = 'blog/profile.html'
    paginate_by = 10

    def get_queryset(self):
        profile = get_object_or_404(
            User.objects.filter(
                username=self.kwargs['username']
            )
        )
        post_list = get_published_posts_with_comments(
            self.request.user
        ).filter(
            author=profile
        )
        self.kwargs['profile'] = profile
        return post_list

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = self.kwargs['profile']
        return context


@login_required
def edit_profile(request):
    template = 'blog/user.html'
    form = EditProfileForm(request.POST or None, instance=request.user)
    if form.is_valid():
        form.save()
    context = {'form': form}
    return render(request, template, context)


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(get_published_posts(request.user), id=post_id)
    form = CommentForm(request.POST or None)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.author = request.user
        comment.post = post
        comment.save()
    return redirect('blog:post_detail', post_id=post_id)


class CommentEditView(OnlyAuthorMixin, CommentEditMixin, UpdateView):
    template_name = 'blog/comment.html'
    model = Comment
    form_class = CommentForm


class CommentDeleteView(OnlyAuthorMixin, CommentEditMixin, DeleteView):
    template_name = 'blog/comment.html'
    model = Comment
