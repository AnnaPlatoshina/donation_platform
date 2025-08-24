from rest_framework import serializers
from .models import Collect, Payment
from users.serializers import UserSerializer


class PaymentSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = Payment
        fields = ['id', 'user', 'user_name', 'amount', 'created_at', 'is_paid']
        read_only_fields = ['created_at']


class CollectSerializer(serializers.ModelSerializer):
    author_info = UserSerializer(source='author', read_only=True)
    payments = PaymentSerializer(many=True, read_only=True)
    is_unlimited = serializers.BooleanField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)

    class Meta:
        model = Collect
        fields = [
            'id', 'author', 'author_info', 'title', 'occasion', 'description',
            'target_amount', 'current_amount', 'is_unlimited', 'is_active',
            'cover_image', 'end_datetime', 'created_at', 'updated_at', 'payments'
        ]
        read_only_fields = ['current_amount', 'created_at', 'updated_at']

    def validate_end_datetime(self, value):
        from django.utils import timezone
        if value <= timezone.now():
            raise serializers.ValidationError("Дата завершения должна быть в будущем")
        return value