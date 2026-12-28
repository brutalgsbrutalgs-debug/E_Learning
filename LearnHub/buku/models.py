from django.db import models

class Buku(models.Model):
    id_buku = models.AutoField(primary_key=True)
    judul = models.CharField(max_length=200)
    pengarang = models.CharField(max_length=200)
    penerbit = models.CharField(max_length=200)
    tahun_terbit = models.IntegerField()
    stok = models.IntegerField(default=0)

class Anggota(models.Model):
    id_anggota = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=200)
    nim = models.CharField(max_length=50)
    email = models.EmailField(max_length=200)
    password = models.CharField(max_length=200)