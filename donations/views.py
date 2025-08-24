from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.views.decorators.vary import vary_on_cookie
from django.core.cache import cache
from .models import Collect, Payment
from .serializers import CollectSerializer, PaymentSerializer
from .permissions import IsAuthorOrReadOnly


class CollectViewSet(viewsets.ModelViewSet):
    queryset = Collect.objects.select_related('author').prefetch_related('payments__user')
    serializer_class = CollectSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAuthorOrReadOnly]

    @method_decorator(cache_page(60 * 15))
    @method_decorator(vary_on_cookie)
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @method_decorator(cache_page(60 * 15))
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    def perform_create(self, serializer):
        collect = serializer.save(author=self.request.user)
        cache.delete_pattern('*.views.decorators.cache.cache_page*')

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def donate(self, request, pk=None):
        collect = self.get_object()
        serializer = PaymentSerializer(data=request.data)

        if serializer.is_valid():
            payment = serializer.save(
                collect=collect,
                user=request.user,
                is_paid=True
            )
            return Response(PaymentSerializer(payment).data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PaymentViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Payment.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)