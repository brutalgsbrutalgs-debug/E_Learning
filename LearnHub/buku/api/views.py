
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)

from buku.models import Buku, Anggota
from buku.serializers import BukuSerializer, AnggotaSerializer


# CRUD BUKU
class BukuListCreate(ListCreateAPIView):
    queryset = Buku.objects.all()
    serializer_class = BukuSerializer


class BukuDetail(RetrieveUpdateDestroyAPIView):
    queryset = Buku.objects.all()
    serializer_class = BukuSerializer
    lookup_field = 'id_buku'


# CRUD ANGGOTA
class AnggotaListCreate(ListCreateAPIView):
    queryset = Anggota.objects.all()
    serializer_class = AnggotaSerializer


class AnggotaDetail(RetrieveUpdateDestroyAPIView):
    queryset = Anggota.objects.all()
    serializer_class = AnggotaSerializer
    lookup_field = 'id_anggota'
