from django.urls import path
from .views import (
    BukuListCreate,
    BukuDetail,
    AnggotaListCreate,
    AnggotaDetail
)

urlpatterns = [
    # URL BUKU
    path('buku/', BukuListCreate.as_view()),
    path('buku/<int:id_buku>/', BukuDetail.as_view()),

    # URL ANGGOTA
    path('anggota/', AnggotaListCreate.as_view()),
    path('anggota/<int:id_anggota>/', AnggotaDetail.as_view()),
]
