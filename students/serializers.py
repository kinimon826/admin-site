from rest_framework import serializers
from .models import student, zaiavka, Companymy, rabota, work

class studentSerializer(serializers.ModelSerializer):
    class Meta:
        model = student
        fields = "all"

class workSerializer(serializers.ModelSerializer):
    class Meta:
        model = work
        fields = "all"

class CompanymySerializer(serializers.ModelSerializer):
    class Meta:
        model = Companymy
        fields = "all"

class zaiavkaSerializer(serializers.ModelSerializer):
    class Meta:
        model = zaiavka
        fields = ['number', 'email', 'text']

class rabotaSerializer(serializers.ModelSerializer):
    class Meta:
        model = rabota
        fields = ['number', 'email', 'Human', 'test', 'money', 'interest']