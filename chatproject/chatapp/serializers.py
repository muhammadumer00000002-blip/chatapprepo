from rest_framework import serializers
from .models import Room, Message

class RoomSerializers(serializers.ModelSerializer):
    class Meta:
        models=Room
        fields="__all__"
        
        
class MessageSerializers(serializers.ModelSerializer):
    sender_username=serializers.CharField(source='sender.username', read_only=True)
    class Meta:
        model=Message
        fields="__all__"
        