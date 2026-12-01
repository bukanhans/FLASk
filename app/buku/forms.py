from flask_wtf import FlaskForm
from wtforms import IntegerField, SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Optional

class BukuForm(FlaskForm):
    judul = StringField("Judul", validators=[DataRequired(), Length(min=3, max=120)])
    pengarang = StringField("Pengarang", validators=[DataRequired(), Length(max=100)])
    tahun = IntegerField("Tahun", validators=[Optional(), NumberRange(1900, 2100)])
    kategori_id = SelectField("Kategori", coerce=int)
    submit = SubmitField('simpan')


class AnggotaForm(FlaskForm):
    nama = StringField("Nama", validators=[DataRequired(), Length(max=100)])
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=120)],
    )
    angkatan = IntegerField("Angkatan", validators=[DataRequired()])
    submit = SubmitField("Simpan")