from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework.permissions import IsAuthenticated

class AuthenticatedViewSetMixin:
    permission_classes = [IsAuthenticated]

class SearchOrderingFilterMixin:
    filter_backends  = [
            DjangoFilterBackend,
            filters.SearchFilter,
            filters.OrderingFilter
    ]
    