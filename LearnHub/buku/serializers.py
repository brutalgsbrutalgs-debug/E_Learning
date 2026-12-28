from buku.models import (
    Buku,
    Anggota
)

from rest_framework import serializers

class BukuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Buku
        fields = "__all__"

class AnggotaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Anggota
        fields = "__all__"