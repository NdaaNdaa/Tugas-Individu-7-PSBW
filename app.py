# Mengimport Flask dan render_template
from flask import Flask, render_template, flash, redirect, url_for, session
from forms import LoginForm, MahasiswaForm

# Membuat aplikasi Flask
app = Flask(__name__)

# Data Mahasiswa
data_mahasiswa = [
        {"NIM": "1482500001", "Nama": "Nanda", "Prodi": "Sistem Teknologi & Informasi"},
        {"NIM": "1482500002", "Nama": "Ruby", "Prodi": "Sistem Teknologi & Informasi"},
        {"NIM": "1482500004", "Nama": "Aha", "Prodi": "Sistem Teknologi & Informasi"},
        {"NIM": "1482500005", "Nama": "Zilong", "Prodi": "Sistem Teknologi & Informasi"}
    ]

# Menambahkan Secret Key untuk Session dan CSRF / Cross-Site Request Forgery
app.config["SECRET_KEY"] = "ganti-dengan-kunci-rahasia-unik"

# Data Akun Simulasi untuk Login
data_akun = {

    "mahasiswa" : {
        "password" : "mahasiswa123",
        "role" : "Mahasiswa"
    },

    "admin" : {
        "password" : "admin123",
        "role" : "Admin"
    }

}

# Route untuk Halaman Utama
@app.route("/")
def beranda():

    # Data untuk menghitung Statistik Dashboard
    data_mata_kuliah = ["PSBW", "MDKS", "MSI", "JARKOM"]
    data_nilai = [85, 88, 90, 75]

    # Mengirimkan data Python ke template index.html
    return render_template(
        "index.html",
        active_page="dashboard",
        total_mahasiswa=len(data_mahasiswa),
        total_matkul=len(data_mata_kuliah),
        total_nilai=len(data_nilai),
        data_mahasiswa=data_mahasiswa
    )

# Route untuk Halaman Data Mahasiswa
@app.route("/mahasiswa", methods=["GET", "POST"])
def halaman_mahasiswa():

    # Membuat Objek Mahasiswa Form
    form = MahasiswaForm()

    # Memeriksa apakah Form dikirim dan seluruh Validator Berhasil
    if form.validate_on_submit():

        # Membuat Dictionary Mahasiswa Baru
        mahasiswa_baru = {
            "NIM": form.nim.data,
            "Nama": form.nama.data,
            "Prodi": form.prodi.data
        }

        # Menambahkan Dictionary ke List Data Mahasiswa
        data_mahasiswa.append(mahasiswa_baru)

        # Menampilkan Flash Message 
        flash("Data Mahasiswa Berhasil di Tambahkan !", "success")

        # Jika Seluruh Validator berhasil
        return redirect(url_for("beranda"))

    return render_template(
        "mahasiswa.html",
        active_page="mahasiswa",
        form=form
    )

# Route untuk Halaman Data Nilai
@app.route("/nilai")
def halaman_nilai():
    return render_template(
        "nilai.html",
        active_page="nilai"
    )

# Route untuk Halaman Login
@app.route("/login", methods=["GET", "POST"])
def login():

    # Membuat Objek Login Form
    form = LoginForm()

    # Memeriksa apakah Login Form berhasil di validasi
    if form.validate_on_submit():

        # Mengambil Username dan Password dari forms.py
        username = form.username.data
        password = form.password.data

        # Mengambil Data Akun berdasarkan Username
        akun = data_akun.get(username)

        # Memeriksa apakah Username Ditemukan
        if akun:

            # Memeriksa kecocokan Password

            if password == akun.get("password"):

                # Menyimpan Username ke Session
                session["username"]= username

                # Menyimpan Role ke Session
                session["role"] = akun.get("role")

                flash(f"Selamat Datang, {session['role']}!", "welcome")

                return redirect(url_for("beranda"))
            
            else:
                flash("Password Salah !", "login_error")

        else : 
            flash("Username tidak terdaftar !", "login_error")

        return redirect(url_for("login"))

    # Menampilkan Halaman Login
    return render_template(
        "login.html",
        form=form
    )

# Route untuk Logout
@app.route("/logout")
def logout():

    # Menghapus Seluruh data Session    
    session.clear()

    # Memberikan pesan Logout Berhasil
    flash("Anda Berhasil Logout !")

    return redirect(url_for("login"))

# Menjalankan Aplikasi Flask
if __name__ == "__main__" :
    app.run(debug=True)