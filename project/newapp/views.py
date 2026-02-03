from django.shortcuts import render
from .models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate
from django.contrib.auth.models import update_last_login
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from rest_framework.generics import ListAPIView
from .serializers import loginserializer
from django.db .models import Q
from rest_framework.permissions import IsAuthenticated
from .throttle import project
from .models import Friendrequest


user=get_user_model

class Signup(APIView):
    authentication_classes=[]


    def post(self,request):
        username=request.data.get("username")
        email=request.data.get("email").lower()
        password=request.data.get("password")


        if User.objects.filter(email=email).exists():
            return Response({"error":"email already exists"})
        
        user=User.objects.create_user(username=username,email=email,password=password)
        return Response({"message":"signup sucessful"})
    


class login(APIView):
    authentication_classes=[]

    def post(self,request):
        email=request.data.get("email").lower()
        password=request.data.get("password")

        user=authenticate(email=email,password=password)
        token=RefreshToken.for_user(user)

        return Response({"access":str(token.access_token)})
    
    
class ViewData(ListAPIView):
    serializer_class=loginserializer

    def get_queryset(self):  #build in function
        keyword=self.request.query_params.get('search')

        if not keyword:
            return User.objects.all()

        return User.objects.filter(Q(email__iexact=keyword) |
                                   Q(email__icontains=keyword) |
                                   Q(username__icontains=keyword))
    

class SendRequest(APIView):
    permission_classes=[IsAuthenticated]
    throttle_classes=[project]
    def post(self,request,id):
        receiver_user = User.objects.get(id=id)
        Friendrequest.objects.create(
            sender=request.user,
            reciver=receiver_user
        )
        return Response({"message":"request sended"})


class RespondRequest(APIView):
    permission_classes=[IsAuthenticated]
    def post(self,request,id):
        
        action=request.data.get("action")
        respond=Friendrequest.objects.get(id=id)

        respond.status=action
        respond.save()
        return Response({"message":f"Request {action}"})


class FriendsList(APIView):
    def get(self,request):
        list=Friendrequest.objects.filter(
            sender= request.user,
            status="accept"
        )
        user=[]
        for f in list:
            user.append(f.reciver)
        seralizer=loginserializer(user,many=True)

        return Response (seralizer.data)

class PendingList(APIView):
    def get(self,request):
        list=Friendrequest.objects.filter(
            sender= request.user,
            status="pending"
        )
        user=[]
        for f in list:
            user.append(f.reciver)
        seralizer=loginserializer(user,many=True)

        return Response (seralizer.data)


