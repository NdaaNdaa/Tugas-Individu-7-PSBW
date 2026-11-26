# Meng-Import FlaskForm dari Flask-WTF
from flask_wtf import FlaskForm

# Meng-Import jenis Field dari WTForms
from wtforms import StringField, PasswordField, SubmitField

# Meng-Import Validator untuk Memeriksa Input
from wtforms.validators import DataRequired, Length, Email, Regexp

# FORM LOGIN MAHASISWA / ADMIN 

class LoginForm(FlaskForm):

    # Field untuk memasukkan Username
    username = StringField(
        "Username",
        validators=[
            DataRequired(message="Username Wajib Di isi !")
        ]
    )

    # Field untuk memasukkan Password 
    password = PasswordField(
        "Password",
        validators=[
            DataRequired(message="Password Harus Di isi !"),
            Length(min=6, message="Password minimal 6 Karakter")
        ]
    )

    # Tombol untuk Mengirim Form
    submit = SubmitField("Login")

# FORM TAMBAH MAHASISWA

class MahasiswaForm(FlaskForm):

    # Field untuk memasukkan NIM
    nim = StringField(
        "NIM",
        validators=[
            DataRequired(message="NIM Wajib Di isi !"),
            Length(min=10, max=10, message="NIM Harus terdiri dari 10 Karakter !"),
            Regexp(r"^\d{10}$", message="NIM Hanya boleh berisi 10 angka !")
        ]
    )

    # Field untuk memasukkan nama Mahasiswa
    nama = StringField(
        "Nama",
        validators=[
            DataRequired(message="Nama Mahasiswa Wajib Di isi !"),
            Length(min=3, message="Nama Minimal 3 Karakter !")
        ]
    )

    # Field untuk memasukkan Email
    email = StringField(
        "Email",
        validators=[
            DataRequired(message="Email Wajib Di isi !"),
            Email(message="Format Email tidak valid !")
        ]
    )

    # Field untuk memasukkan Program Studi / Prodi
    prodi = StringField(
        "Prodi",
        validators=[
            DataRequired(message="Program Studi Wajib Di isi !")
        ]
    )

    # Tombol untuk mengirim Form
    submit = SubmitField("Tambah Mahasiswa")

    