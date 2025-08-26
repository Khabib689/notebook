from django.shortcuts import render
from rest_framework import generics, status
from .models import Notebook
from .serializers import NotebooklarSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404  # Serializer import

class NotebookListApiView(generics.ListAPIView):
    queryset = Notebook.objects.all()
    serializer_class = NotebooklarSerializer


class NotebookDeleteApiView(generics.DestroyAPIView):
    queryset = Notebook.objects.all()
    serializer_class = NotebooklarSerializer


class NotebookCreateApiView(APIView):
    def post(self,request):
        dataX = request.data
        serializer = NotebooklarSerializer(data=dataX)
        if serializer.is_valid():
            serializer.save()
            info = {
                'status' : 'it saved in Database',
                'notebook' : dataX
            }
            return Response(info)

class NotebookDetailApiView(APIView):
    def get(self,request,pk):
        notebook = Notebook.objects.get(id=pk)
        serializer_data = NotebooklarSerializer(notebook)
        info = {
            'status' : 'All about this product is here!',
            'notebook' : serializer_data
        }
        return Response(info)


class NotebookUpdateApiView(APIView):
    def put(self,request,pk):
        notebook=get_object_or_404(Notebook,pk=pk)
        serializer = NotebooklarSerializer(Notebook,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def patch(self,request,pk):
        try:
            notebook = Notebook.objects.get(id=pk)
            serializer = NotebooklarSerializer(notebook,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
        except:
            return Response({"There is error in your serializer"})