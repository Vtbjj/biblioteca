from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Livro
from .serializers import LivroSerializer


@api_view(['GET', 'POST'])
def livro_lista(request):
    if request.method == 'GET':
        serializer = LivroSerializer(Livro.objects.all(), many=True)
        return Response(serializer.data)

    serializer = LivroSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def livro_detalhe(request, pk):
    try:
        livro = Livro.objects.get(pk=pk)
    except Livro.DoesNotExist:
        return Response(
            {'detail': 'Livro não encontrado.'},
            status=status.HTTP_404_NOT_FOUND,
        )

    if request.method == 'GET':
        return Response(LivroSerializer(livro).data)

    if request.method == 'PUT':
        serializer = LivroSerializer(livro, data=request.data)
    elif request.method == 'PATCH':
        serializer = LivroSerializer(livro, data=request.data, partial=True)
    else:
        livro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
