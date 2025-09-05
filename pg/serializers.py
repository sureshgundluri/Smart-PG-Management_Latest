from rest_framework import serializers
from .models import *

class PgcreationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pg
        fields = ['id','name','owner','amenities','type']

class RoomcreationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id','name','sharing']

class BedcreationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bed
        fields = ['id','room','bed_number','rent','is_occupied']

        

# BedSerializers is used for  fetching and updating
class BedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bed
        fields = ["id", "bed_number", "rent", "is_occupied"]


# RoomSerializers is used for  fetching and updating
class RoomSerializer(serializers.ModelField):
    beds = BedSerializer(many = True,read_only = True)
    class Meta:
        model = Room 
        fields = ['id','name','sharing']

# Pg Serializer is used for fetching all details in a single serializer
class PGSerializer(serializers.ModelSerializer):
    rooms = RoomSerializer(many=True, read_only=True)  # 👈 related_name="rooms" in Room model

    class Meta:
        model = Pg
        fields = ["id", "name", "address", "owner", "amenities", "type", "rooms"]


