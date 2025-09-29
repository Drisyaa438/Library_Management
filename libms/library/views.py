from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Book, Loan
from .serializers import BookSerializer, LoanSerializer
from django.utils import timezone

# Book API - anyone can view
class BookViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    # Optimization: no related fields yet, but here if we had M2M we could prefetch
    # queryset = Book.objects.prefetch_related('authors')


# Loan API - only authenticated users
class LoanViewSet(viewsets.ModelViewSet):
    serializer_class = LoanSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Query optimization: fetch book and user in same query
        return Loan.objects.select_related('book', 'user').filter(user=self.request.user)

    def perform_create(self, serializer):
        # Automatically assign logged-in user
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['patch'])
    def return_book(self, request, pk=None):
        loan = self.get_object()
        if loan.returned_at:
            return Response({"detail": "Book already returned"})
        loan.returned_at = timezone.now()
        loan.save()
        return Response({"detail": "Book returned successfully"})
