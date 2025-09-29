from rest_framework import serializers
from .models import Book, Loan
from django.contrib.auth.models import User

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'total_copies', 'available_copies']


class LoanSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Loan
        fields = ['id', 'user', 'user_username', 'book', 'book_title', 'borrowed_at', 'returned_at']
        read_only_fields = ['user', 'borrowed_at']
