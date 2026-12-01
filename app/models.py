from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.extensions import db

class Kategori(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(80), unique=True)
    buku: Mapped[list["Buku"]] = relationship(back_populates="kategori")

class Buku(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(120))
    pengarang: Mapped[str] = mapped_column(String(100))
    tahun: Mapped[int | None]
    isbn : Mapped[int | None ] 
    kategori_id: Mapped[int] = mapped_column(ForeignKey("kategori.id"))
    kategori: Mapped["Kategori"] = relationship(back_populates="buku")

class Anggota(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(
        String(120),
        unique=True,
        nullable=False
    )
    angkatan: Mapped[int] = mapped_column(nullable=False)
