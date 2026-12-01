from flask import Blueprint, flash, redirect, render_template, url_for
from ..extensions import db
from ..models import Anggota, Buku, Kategori
from .forms import AnggotaForm, BukuForm


buku_bp = Blueprint("buku", __name__, url_prefix="/buku")
anggota_bp = Blueprint("anggota", __name__, url_prefix="/anggota")


@buku_bp.route("/")
def index():
    halaman = db.paginate(db.select(Buku).order_by(Buku.id.desc()), per_page=10)
    return render_template("buku/index.html", halaman=halaman)

@buku_bp.route("/tambah", methods=["GET", "POST"])
def tambah():
    form = BukuForm()
    form.kategori_id.choices = [(k.id, k.nama) for k in db.session.execute(db.select(Kategori)).scalars()]
    if form.validate_on_submit():
        buku = Buku()
        form.populate_obj(buku)
        db.session.add(buku)
        db.session.commit()
        flash("Buku berhasil ditambahkan", "success")
        return redirect(url_for("buku.index"))
    return render_template("buku/form.html", form=form)

@buku_bp.route("/<int:id>/ubah", methods=["GET", "POST"])
def ubah(id):
    buku = db.get_or_404(Buku, id)
    form = BukuForm(obj=buku)
    form.kategori_id.choices = [(k.id, k.nama) for k in db.session.execute(db.select(Kategori)).scalars()]
    if form.validate_on_submit():
        form.populate_obj(buku)
        db.session.commit()
        flash("Buku diperbarui", "success")
        return redirect(url_for("buku.index"))
    return render_template("buku/form.html", form=form, buku=buku)

@buku_bp.post("/<int:id>/hapus")
def hapus(id):
    buku = db.get_or_404(Buku, id)
    db.session.delete(buku)
    db.session.commit()
    flash("Buku dihapus", "info")
    return redirect(url_for("buku.index"))




@anggota_bp.route("/")
def index():
    anggota = db.session.execute(
        db.select(Anggota).order_by(Anggota.id.desc())
    ).scalars().all()
    return render_template("anggota/index.html", list=anggota)


@anggota_bp.route("/tambah", methods=["GET", "POST"])
def tambah():
    form = AnggotaForm()
    if form.validate_on_submit():
        anggota = Anggota()
        form.populate_obj(anggota)
        db.session.add(anggota)
        db.session.commit()
        return redirect(url_for("anggota.index"))
    return render_template("anggota/form.html", form=form)


@anggota_bp.route("/<int:id>/ubah", methods=["GET", "POST"])
def ubah(id):
    anggota = db.get_or_404(Anggota, id)
    form = AnggotaForm(obj=anggota)
    if form.validate_on_submit():
        form.populate_obj(anggota)
        db.session.commit()
        return redirect(url_for("anggota.index"))
    return render_template("anggota/form.html", form=form, anggota=anggota)


@anggota_bp.route("/<int:id>/hapus", methods=["POST"])
def hapus(id):
    anggota = db.get_or_404(Anggota, id)
    db.session.delete(anggota)
    db.session.commit()
    flash("Anggota dihapus", "info")
    return redirect(url_for("anggota.index"))