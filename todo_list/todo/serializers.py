from rest_framework import serializers
from .models import Author, Book, Todo


class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = '__all__'

class BookSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')
    
    class Meta: 
        model = Book
        fields = ['id', 'title', 'description', 'author', 'owner']

class AuthorSerializer(serializers.ModelSerializer):
    books = BookSerializer(many=True, read_only=True)
    biography = serializers.CharField(required=False, allow_blank=True)
    owner = serializers.ReadOnlyField(source='owner.username')

    def to_internal_value(self, data):
        if isinstance(data, dict) and 'biograpy' in data and 'biography' not in data:
            data = data.copy()
            data['biography'] = data['biograpy']
        return super().to_internal_value(data)

    class Meta:
        model = Author
        fields = ['id', 'name', 'biography', 'owner', 'books'] 