from django.shortcuts import render,get_object_or_404
from BlogApp.models import Post
from django.core.paginator import Paginator,EmptyPage,PageNotAnInteger

# Create your views here.
def post_list_view(request):
    post_list=Post.objects.all();
    paginator = Paginator(post_list, 2)
    page_number = request.GET.get('page')
    try:
        post_list = paginator.page(page_number)
    except PageNotAnInteger:
        post_list = paginator.page(1)
    except EmptyPage:
        post_list = paginator.page(paginator.num_pages)
    return render(request,'BlogApp/post_list.html',{"post_list":post_list})



def post_detail_view(request, year,month,day,post):
    post=get_object_or_404(Post,slug=post,
        status='published',
        publish__year=year,
        publish__month=month,
        publish__day=day);
    return render(request, "BlogApp/post_detail.html",{'post':post})

from django.core.mail import send_mail
send_mail('Hi From RPM', 'This is from RPM batch!!!','pogulaprashanthyadav143@gmail.com',['pogulaprashanthyadav143@gmail.com','rohith.shaik.mca@gmail.com','shaikrohith7865@gmail.com'])
print("Mail sent successfully!!!")

from django.core.mail import send_mail
from BlogApp.forms import EmailSendForm
def mail_send_view(request,id):
    post = get_object_or_404(Post, id=id, status='published')
    sent = False
    formobj = EmailSendForm()
    if request.method == 'POST':
        formobj = EmailSendForm(request.POST)
        print(formobj)
        cd = formobj.cleaned_data
        post_url = request.build_absolute_uri(post.get_absolute_url())
        subject = '{}({}) recommends you to read "{}"'.format(cd['name'], cd['email'], post.title)
        message = "Read Post At: \n{}\n\n{} 'Comments:\n{}".format(post_url, cd['name'], cd['comments'])
        send_mail(subject, message, 'pogulaprashanthyadav143@gmail.com', [cd['to']])  # use[] or ()tuple
        sent = True;
    else:
        formobj = EmailSendForm()
    return render(request, 'BlogApp/sharebymail.html', {'post': post, 'formobj': formobj, 'sent': sent})


