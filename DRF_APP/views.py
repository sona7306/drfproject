from django.http import JsonResponse, HttpResponse, Http404
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from rest_framework import status, generics, viewsets
from rest_framework.decorators import api_view
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from rest_framework.serializers import Serializer
from rest_framework.views import APIView

from DRF_APP.forms import StudentSerializer
from DRF_APP.models import student


# Create your views here.

@api_view(['GET', 'POST'])
def student_list(request):
    """
    List all code snippets, or create a new snippet.
    """
    if request.method == "GET":
        students = student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data)

    elif request.method == "POST":
        data = request.data
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)




@api_view(['GET','PUT','DELETE'])
def student_detail(request, id):
    """
    Retrieve, update or delete a code snippet.
    """
    try:
        students = student.objects.get(id=id)
    except student.DoesNotExist:
        return HttpResponse(status=404)

    if request.method == "GET":
        serializer = StudentSerializer(students)
        return Response(serializer.data)

    elif request.method == "PUT":
        data = request.data
        serializer = StudentSerializer(students, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == "DELETE":
        students.delete()
        return HttpResponse(status=204)











class teacher_list(APIView):
    """
    List all snippets, or create a new snippet.
    """

    def get(self, request, format=None):
        teacher = student.objects.all()
        serializer = StudentSerializer(teacher, many=True)
        return Response(serializer.data)

    def post(self, request, format=None):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)















class teacher_detail(APIView):
    """
    Retrieve, update or delete a snippet instance.
    """

    def get_object(self, id):
        try:
            return student.objects.get(id=id)
        except student.DoesNotExist:
            raise Http404

    def get(self, request, id, format=None):
        teacher = self.get_object(id)
        serializer = StudentSerializer(teacher)
        return Response(serializer.data)

    def put(self, request, id, format=None):
        teacher = self.get_object(id)
        serializer = StudentSerializer(teacher, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id, format=None):
        teacher = self.get_object(id)
        teacher.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)












class std_List(generics.ListCreateAPIView):
    queryset = student.objects.all()
    serializer_class = StudentSerializer


class Std_Detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = student.objects.all()
    serializer_class = StudentSerializer














class studentViewSet(viewsets.ModelViewSet):
    """
    A simple ViewSet for viewing and editing accounts.
    """
    queryset = student.objects.all()
    serializer_class = StudentSerializer