from rest_framework import serializers

from. models import Employee

class EmployeeSerializer(serializers.ModelSerializer):

    class Meta :

        serializers = Employee

        field = '__all__'