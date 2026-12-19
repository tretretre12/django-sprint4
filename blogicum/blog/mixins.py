from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy

from blog.models import Comment
from .utils import get_published_posts


class OnlyAuthorMixin(UserPassesTestMixin):
    def test_func(self):
        object = self.get_object()
        return object.author == self.request.user


class CommentEditMixin():
    def get_success_url(self):
        return reverse_lazy(
            'blog:post_detail',
            kwargs={'post_id': self.kwargs['post_id']}
        )

    def get_object(self, queryset=...):
        post_id = self.kwargs['post_id']
        comment_id = self.kwargs['comment_id']
        post = get_object_or_404(
            get_published_posts(self.request.user),
            id=post_id
        )
        comment = get_object_or_404(
            Comment.objects,
            id=comment_id,
            post=post,
            author=self.request.user.id
        )
        return comment
