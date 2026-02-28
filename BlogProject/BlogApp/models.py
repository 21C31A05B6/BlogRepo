from django.db import models
# Create your models here.
from django.db import models
from django.contrib.auth.models import User  # user-authentication
from django.utils import timezone
from django.urls import reverse	#new-lib

# Create your models here.
class CustomManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status__in=['published','draft'])


# Create your models here.
class Post(models.Model):
    STATUS_CHOICES = (('draft', 'Draft'), ('published', 'Published'));
    title = models.CharField(max_length=264)
    slug = models.SlugField(max_length=264, unique_for_date='publish')
    author = models.ForeignKey(User, related_name='blog_posts', on_delete=models.CASCADE)
    body = models.TextField()
    publish = models.DateTimeField(default=timezone.now)
    created = models.DateTimeField(auto_now_add=True)  # datetime of create() action
    updated = models.DateTimeField(auto_now=True)  # datetime of save() action
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')

    def __str__(self):  # for admin-page-display
        return self.title

    class Meta:
        ordering = ('-publish',)

    def get_absolute_url(self):
        return reverse('post_detail',
                       args=[self.publish.year, self.publish.strftime('%m'), self.publish.strftime('%d'), self.slug])

