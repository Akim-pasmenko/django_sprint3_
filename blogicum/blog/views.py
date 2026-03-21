from django.shortcuts import render, get_object_or_404
from blog.models import Post, Category
from django.utils import timezone
# Create your views here.



# def index(request):
#     template = 'blog/index.html'
#     now = timezone.now()
#     post_list = Post.objects.select_related('category').filter(
#         is_published=True,
#         pub_date__lte=now,
#         category__is_published=True
#         )
#     context = {'post_list': post_list,}
#     return render(request, template, context)


# def post_detail(request, id):
#     template = 'blog/detail.html'
#     now = timezone.now()
#     post = get_object_or_404(
#         Post.objects.select_related('category'),
#         pub_date__lte=now,
#         is_published=True,
#         pk=id,
#         category__is_published=True
#     )
#     context = {'post': post}
#     return render(request, template, context)


# def category_posts(request, category_slug):
#     template = 'blog/category.html'
#     now = timezone.now()
#     category = get_object_or_404(
#         Category,
#         slug=category_slug,
#         is_published=True
#     )
#     post_list = Post.objects.values.filter(
#                 is_published=True,
#                 pub_date__lte=now,
#                 category=category
#                 )
    
#     context = {'post_list': post_list,
#                'category': category}
#     # context['category_slug'] = category_slug
#     return render(request, template, context)

def index(request):
    template = 'blog/index.html'
    now = timezone.now()
    post_list = Post.objects.select_related(
        'category', 'author', 'location'
    ).filter(
        is_published=True,
        pub_date__lte=now,
        category__is_published=True
    ).order_by('-created_at')[:5]
    context = {'post_list': post_list}
    return render(request, template, context)


def post_detail(request, id):
    template = 'blog/detail.html'
    now = timezone.now()
    post = get_object_or_404(
        Post.objects.select_related('category', 'author', 'location'),
        pub_date__lte=now,
        is_published=True,
        pk=id,
        category__is_published=True
    )
    context = {'post': post}
    return render(request, template, context)


def category_posts(request, category_slug):
    template = 'blog/category.html'
    now = timezone.now()
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    post_list = Post.objects.select_related(
        'category', 'author', 'location'
    ).filter(
        is_published=True,
        pub_date__lte=now,
        category=category
    )
    context = {
        'post_list': post_list,
        'category': category
    }
    return render(request, template, context)