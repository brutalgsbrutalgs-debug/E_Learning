from django.contrib import admin
from .models import(
    Buku,
    Anggota
)

admin.site.register(Buku)
admin.site.register(Anggota)