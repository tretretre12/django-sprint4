from datetime import datetime, timezone

from django.db.models import Q
from django.db.models.aggregates import Count

from blog.models import Post


def get_published_posts(user, index_page=False):
    if index_page:
        return Post.objects.select_related(
            'category', 'location', 'author'
        ).filter(
            (Q(pub_date__lt=datetime.now(timezone.utc))
                & Q(is_published=True)
                & Q(category__is_published=True))
        )
    else:
        return Post.objects.select_related(
            'category', 'location', 'author'
        ).filter(
            (Q(pub_date__lt=datetime.now(timezone.utc))
                & Q(is_published=True)
                & Q(category__is_published=True))
            | Q(author=user.id)
        )


def get_published_posts_with_comments(user, index_page=False):
    """Для списка постов с количествами комментариев"""
    return get_published_posts(user, index_page).prefetch_related(
        'comments').annotate(
        comment_count=Count('comments')).order_by('-pub_date')
