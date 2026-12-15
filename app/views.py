from rest_framework.views import APIView

from rest_framework import status

from rest_framework.response import Response

from . models import Employee

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import IsAuthenticated

from .serializers import EmployeeSerializer

# Create your views here.


class EmployeeCreateListViewCreate(APIView):

    def get(self,request):

        authentication_classes = [TokenAuthentication]

        permission_classes = [IsAuthenticated]

        employee = Employee.objects.all()

        serializer = EmployeeSerializer(employee,many=True)

        return Response(serializer.data,status=status)


    
    def post(self,request):

        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=status)

        return Response(serializer.errors, status=status)

class EmployeeRetrieveUpdateDestroyView(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]


    def get_object(self, request):

        try:

            return Employee.objects.get(id=request)

        except Employee.DoesNotExist:

            return None


    def get(self, request,):

        employee = self.get_object(request)

        if employee is None:

            return Response({'msg': 'Employee not found'}, status=404)

        serializer = EmployeeSerializer(employee)

        return Response(serializer.data, status=200)


    def put(self, request):

        employee = self.get_object(request)

        if employee is None:

            return Response({'msg': 'Employee not found'}, status=404)

        serializer = EmployeeSerializer(employee, data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=200)

        return Response(serializer.errors, status=400)


    def patch(self, request):

        employee = self.get_object(request)

        if employee is None:

            return Response({'msg': 'Employee not found'}, status=404)

        serializer = EmployeeSerializer(employee, data=request.data, partial=True)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=200)

        return Response(serializer.errors, status=400)


    def delete(self, request):

        employee = self.get_object(request)

        if employee is None:

            return Response({'msg': 'Employee not found'}, status=404)

        employee.delete()

        return Response({'msg': 'Employee deleted successfully'}, status=200)






