from django.shortcuts import render,HttpResponse


from django.views import View
# Create your views here.


class MyView(View):

    def get(self,request):

        return HttpResponse("hello")