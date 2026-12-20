from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model


User = get_user_model()


class PublishedModel(models.Model):
    is_published = models.BooleanField(
        'Опубликовано',
        default=True,
        help_text='Снимите галочку, чтобы скрыть публикацию.'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Добавлено'
    )

    class Meta:
        abstract = True


class Category(PublishedModel):
    title = models.CharField('Заголовок', max_length=256)
    description = models.TextField('Описание')
    slug = models.SlugField(
        'Идентификатор',
        max_length=64,
        unique=True,
        help_text='Идентификатор страницы для URL; '
        + 'разрешены символы латиницы, цифры, дефис и подчёркивание.'
    )

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.title


class Location(PublishedModel):
    name = models.CharField('Название места', max_length=256)

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        return self.name


class Post(PublishedModel):
    title = models.CharField('Заголовок', max_length=256)
    text = models.TextField('Текст')
    pub_date = models.DateTimeField(
        'Дата и время публикации',
        # default=timezone.now,
        help_text='Если установить дату и время в будущем '
        + '— можно делать отложенные публикации.'
    )
    image = models.ImageField(
        'Изображение',
        upload_to='post_images',
        blank=True
    )
    author = models.ForeignKey(
        User,
        related_name='authors',
        verbose_name='Автор публикации',
        on_delete=models.CASCADE
    )
    location = models.ForeignKey(
        Location,
        null=True,
        blank=True,
        related_name='locations',
        verbose_name='Местоположение',
        on_delete=models.SET_NULL
    )
    category = models.ForeignKey(
        Category,
        null=True,
        related_name='categories',
        verbose_name='Категория',
        on_delete=models.SET_NULL
    )
    # _comment_count = -1

    # @property
    # def comment_count(self):
    #     if self._comment_count > -1:
    #         return self._comment_count
    #     return self.comments.count()

    # @comment_count.setter
    # def comment_count(self, comment_count):
    #     self._comment_count = comment_count

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
        ordering = ('-pub_date',)

    def __str__(self):
        return str(self.id) + ': ' + self.title

    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'post_id': self.id})


class Comment(PublishedModel):
    text = models.TextField('Текст комментария')
    author = models.ForeignKey(
        User,
        verbose_name='Автор комментария',
        on_delete=models.CASCADE
    )
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    class Meta:
        ordering = ('created_at',)
        verbose_name = 'комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return str(self.id) + ': ' + self.text
