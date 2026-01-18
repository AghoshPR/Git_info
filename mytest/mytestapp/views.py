from django.shortcuts import render,HttpResponse


from django.views import View
# Create your views here.


class MyView(View):

    def get(self,request):

        return HttpResponse("hello")


class MyView2(View):

    def get(self,request):

        return HttpResponse("cart created")
    
# added whishlist


# now iam wokring onthe order -- not completed ajsbfijbdisjdfdfss  completed


# im fuxed UI of the page

