import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import hashlib
import secrets
import random
from datetime import datetime

DB_NAME = "smartquiz.db"
JUMLAH_SOAL = 10
WAKTU_KUIS = 15 * 60  # 15 menit


# =====================================================
# BANK SOAL
# =====================================================

BANK_SOAL = {
    "Dasar Python": {
        "Mudah": [
            {"soal": "Apa fungsi dari print() dalam Python?", "opsi": ["Menampilkan output", "Menghapus file", "Mengulang program", "Membuat database"], "jawaban": "Menampilkan output"},
            {"soal": "Tipe data untuk menyimpan teks adalah ...", "opsi": ["int", "str", "float", "bool"], "jawaban": "str"},
            {"soal": "Simbol komentar satu baris di Python adalah ...", "opsi": ["//", "<!--", "#", "**"], "jawaban": "#"},
            {"soal": "Perintah untuk menerima input dari pengguna adalah ...", "opsi": ["input()", "print()", "type()", "range()"], "jawaban": "input()"},
            {"soal": "Kata kunci untuk membuat percabangan adalah ...", "opsi": ["repeat", "if", "define", "loop"], "jawaban": "if"},
            {"soal": "Perulangan yang umum digunakan untuk menelusuri list adalah ...", "opsi": ["for", "switch", "case", "goto"], "jawaban": "for"},
            {"soal": "Tipe data untuk nilai True atau False adalah ...", "opsi": ["str", "int", "bool", "list"], "jawaban": "bool"},
            {"soal": "Operator untuk membandingkan dua nilai agar sama adalah ...", "opsi": ["=", "==", "!=", "+="], "jawaban": "=="},
            {"soal": "Fungsi len() digunakan untuk ...", "opsi": ["Menghitung panjang data", "Mencetak teks", "Mengubah menjadi angka", "Menghapus variabel"], "jawaban": "Menghitung panjang data"},
            {"soal": "Library bawaan untuk mengacak data adalah ...", "opsi": ["random", "sqlite3", "tkinter", "datetime"], "jawaban": "random"}
        ],
        "Sedang": [
            {"soal": "Apa hasil dari operasi 10 // 3?", "opsi": ["3.33", "3", "1", "4"], "jawaban": "3"},
            {"soal": "Manakah contoh penamaan variabel yang benar?", "opsi": ["2nama = 'Budi'", "nama siswa = 'Budi'", "nama = 'Budi'", "class = 'Budi'"], "jawaban": "nama = 'Budi'"},
            {"soal": "Apa hasil kode: x = [2, 4, 6]; print(x[1])?", "opsi": ["2", "4", "6", "1"], "jawaban": "4"},
            {"soal": "Apa fungsi range(5) pada perulangan?", "opsi": ["Menghasilkan angka 0 sampai 4", "Menghasilkan angka 1 sampai 5", "Menghentikan program", "Mengubah angka menjadi teks"], "jawaban": "Menghasilkan angka 0 sampai 4"},
            {"soal": "Apa hasil dari 7 % 3?", "opsi": ["1", "2", "3", "4"], "jawaban": "1"},
            {"soal": "Kata kunci untuk mendefinisikan fungsi adalah ...", "opsi": ["func", "define", "def", "function"], "jawaban": "def"},
            {"soal": "Apa hasil dari int('12')?", "opsi": ["'12'", "12", "12.0", "Error"], "jawaban": "12"},
            {"soal": "Struktur data untuk menyimpan pasangan kunci dan nilai adalah ...", "opsi": ["list", "tuple", "dictionary", "set"], "jawaban": "dictionary"},
            {"soal": "Apa fungsi append() pada list?", "opsi": ["Menghapus elemen", "Menambah elemen di akhir", "Mengurutkan data", "Menghitung elemen"], "jawaban": "Menambah elemen di akhir"},
            {"soal": "Apa hasil dari 3 ** 2?", "opsi": ["6", "8", "9", "12"], "jawaban": "9"}
        ],
        "Sulit": [
            {"soal": "Apa keluaran kode: a = [1, 2]; b = a; b.append(3); print(a)?", "opsi": ["[1, 2]", "[1, 2, 3]", "[3]", "Error"], "jawaban": "[1, 2, 3]"},
            {"soal": "Apa hasil dari bool([])?", "opsi": ["True", "False", "None", "Error"], "jawaban": "False"},
            {"soal": "Apa fungsi try-except?", "opsi": ["Mengulang program", "Menangani exception", "Membuat class", "Menghapus variabel"], "jawaban": "Menangani exception"},
            {"soal": "Apa hasil dari len({'a': 1, 'b': 2})?", "opsi": ["1", "2", "3", "Error"], "jawaban": "2"},
            {"soal": "Apa keluaran: print([x*x for x in range(3)])?", "opsi": ["[0, 1, 4]", "[1, 4, 9]", "[0, 1, 2]", "[3, 6, 9]"], "jawaban": "[0, 1, 4]"},
            {"soal": "Apa perbedaan utama list dan tuple?", "opsi": ["List dapat diubah, tuple tidak", "Tuple selalu kosong", "List hanya angka", "Tidak ada perbedaan"], "jawaban": "List dapat diubah, tuple tidak"},
            {"soal": "Apa hasil dari 'Python'[1:4]?", "opsi": ["Pyt", "yth", "tho", "ytho"], "jawaban": "yth"},
            {"soal": "Jika fungsi tidak memiliki pernyataan return, nilai yang dikembalikan secara default adalah ...", "opsi": ["0", "False", "None", "Error"], "jawaban": "None"},
            {"soal": "Apa tujuan penggunaan if __name__ == '__main__'?", "opsi": ["Menjalankan bagian utama saat file dijalankan langsung", "Mengimpor semua library", "Menghapus database", "Membuat perulangan"], "jawaban": "Menjalankan bagian utama saat file dijalankan langsung"},
            {"soal": "Apa kompleksitas rata-rata pencarian berdasarkan kunci pada dictionary?", "opsi": ["O(1)", "O(n)", "O(n²)", "O(log n)"], "jawaban": "O(1)"}
        ]
    },

    "TKJ / Jaringan Komputer": {
        "Mudah": [
            {"soal": "Perangkat yang menghubungkan jaringan berbeda adalah ...", "opsi": ["Router", "Keyboard", "Monitor", "Printer"], "jawaban": "Router"},
            {"soal": "Kepanjangan LAN adalah ...", "opsi": ["Local Area Network", "Large Access Node", "Long Area Number", "Local Analog Network"], "jawaban": "Local Area Network"},
            {"soal": "Perangkat untuk menghubungkan banyak komputer dalam LAN adalah ...", "opsi": ["Switch", "Scanner", "Speaker", "Proyektor"], "jawaban": "Switch"},
            {"soal": "Berapa jumlah bit dalam alamat IPv4?", "opsi": ["16 bit", "32 bit", "64 bit", "128 bit"], "jawaban": "32 bit"},
            {"soal": "Protokol yang menerjemahkan nama domain menjadi alamat IP adalah ...", "opsi": ["DNS", "DHCP", "FTP", "SMTP"], "jawaban": "DNS"},
            {"soal": "Perangkat yang menyediakan alamat IP secara otomatis adalah ...", "opsi": ["DHCP server", "DNS server", "Repeater", "Patch panel"], "jawaban": "DHCP server"},
            {"soal": "Perintah umum untuk menguji konektivitas adalah ...", "opsi": ["ping", "mkdir", "copy", "format"], "jawaban": "ping"},
            {"soal": "Konektor yang umum digunakan pada kabel Ethernet UTP adalah ...", "opsi": ["RJ45", "USB-C", "VGA", "HDMI"], "jawaban": "RJ45"},
            {"soal": "Lapisan OSI yang menangani routing adalah ...", "opsi": ["Network", "Physical", "Session", "Presentation"], "jawaban": "Network"},
            {"soal": "Fungsi utama access point adalah ...", "opsi": ["Menghubungkan perangkat nirkabel ke jaringan", "Menyimpan dokumen", "Mencetak gambar", "Mengolah angka"], "jawaban": "Menghubungkan perangkat nirkabel ke jaringan"}
        ],
        "Sedang": [
            {"soal": "Manakah alamat IPv4 yang valid untuk host?", "opsi": ["192.168.1.10", "300.168.1.10", "192.168.1.256", "192.168.1"], "jawaban": "192.168.1.10"},
            {"soal": "Protokol yang umum digunakan untuk memperoleh IP otomatis adalah ...", "opsi": ["DHCP", "HTTP", "SSH", "IMAP"], "jawaban": "DHCP"},
            {"soal": "Berapa jumlah alamat host yang dapat digunakan pada subnet /24?", "opsi": ["254", "256", "255", "128"], "jawaban": "254"},
            {"soal": "Port default HTTP adalah ...", "opsi": ["21", "22", "80", "443"], "jawaban": "80"},
            {"soal": "Perangkat yang bekerja terutama pada Layer 2 OSI adalah ...", "opsi": ["Switch", "Router", "Modem", "Repeater"], "jawaban": "Switch"},
            {"soal": "Apa fungsi default gateway?", "opsi": ["Menghubungkan jaringan lokal ke jaringan lain", "Memberi nama komputer", "Menyimpan file", "Mengubah MAC address"], "jawaban": "Menghubungkan jaringan lokal ke jaringan lain"},
            {"soal": "Kabel straight-through umumnya digunakan untuk menghubungkan ...", "opsi": ["Perangkat berbeda jenis", "Dua PC langsung tanpa auto MDI-X", "Dua switch lama", "Dua router serial"], "jawaban": "Perangkat berbeda jenis"},
            {"soal": "DNS menggunakan port standar ...", "opsi": ["53", "67", "80", "110"], "jawaban": "53"},
            {"soal": "Alamat loopback IPv4 yang umum adalah ...", "opsi": ["127.0.0.1", "192.168.1.1", "255.255.255.0", "0.0.0.0"], "jawaban": "127.0.0.1"},
            {"soal": "Topologi dengan satu perangkat pusat seperti switch disebut ...", "opsi": ["Star", "Bus", "Ring", "Mesh"], "jawaban": "Star"}
        ],
        "Sulit": [
            {"soal": "Jaringan 192.168.10.0/26 memiliki berapa alamat host yang dapat digunakan?", "opsi": ["62", "64", "30", "126"], "jawaban": "62"},
            {"soal": "Alamat network dari 192.168.1.130/25 adalah ...", "opsi": ["192.168.1.0", "192.168.1.128", "192.168.1.130", "192.168.1.255"], "jawaban": "192.168.1.128"},
            {"soal": "Jika IP 192.168.1.10/24, alamat broadcast-nya adalah ...", "opsi": ["192.168.1.0", "192.168.1.1", "192.168.1.254", "192.168.1.255"], "jawaban": "192.168.1.255"},
            {"soal": "Protokol untuk memetakan alamat IPv4 ke alamat MAC pada LAN adalah ...", "opsi": ["ARP", "DNS", "FTP", "NTP"], "jawaban": "ARP"},
            {"soal": "Pada model OSI, routing paket antarjaringan berlangsung di layer ...", "opsi": ["Network", "Data Link", "Transport", "Application"], "jawaban": "Network"},
            {"soal": "Jika bandwidth 100 Mbps dibagi rata ke 4 pengguna, tiap pengguna mendapat ...", "opsi": ["25 Mbps", "40 Mbps", "50 Mbps", "100 Mbps"], "jawaban": "25 Mbps"},
            {"soal": "Subnet mask untuk prefix /27 adalah ...", "opsi": ["255.255.255.0", "255.255.255.128", "255.255.255.224", "255.255.255.240"], "jawaban": "255.255.255.224"},
            {"soal": "Protokol routing dinamis yang menggunakan hop count sebagai metrik adalah ...", "opsi": ["RIP", "OSPF", "BGP", "HTTP"], "jawaban": "RIP"},
            {"soal": "Apa tujuan VLAN pada switch?", "opsi": ["Memisahkan broadcast domain secara logis", "Mempercepat CPU", "Mengganti alamat MAC", "Menghapus routing"], "jawaban": "Memisahkan broadcast domain secara logis"},
            {"soal": "Jika link memiliki bandwidth 1 Gbps, nilai tersebut setara dengan ...", "opsi": ["100 Mbps", "500 Mbps", "1000 Mbps", "1024 Mbps"], "jawaban": "1000 Mbps"}
        ]
    }
}


# =====================================================
# DATABASE & PENANGANAN KESALAHAN
# =====================================================

def koneksi_db():
    return sqlite3.connect(DB_NAME)


def inisialisasi_database():
    try:
        with koneksi_db() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    salt TEXT NOT NULL,
                    password_hash TEXT NOT NULL
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS hasil_kuis (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    materi TEXT NOT NULL,
                    skor INTEGER NOT NULL,
                    benar INTEGER NOT NULL,
                    total INTEGER NOT NULL,
                    tanggal TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)

            kolom = [
                baris[1]
                for baris in conn.execute(
                    "PRAGMA table_info(hasil_kuis)"
                ).fetchall()
            ]

            if "tingkat_kesulitan" not in kolom:
                conn.execute("""
                    ALTER TABLE hasil_kuis
                    ADD COLUMN tingkat_kesulitan TEXT NOT NULL DEFAULT 'Mudah'
                """)
    except sqlite3.Error as err:
        messagebox.showerror(
            "Kesalahan Database",
            f"Gagal menginisialisasi database:\n{err}"
        )


def buat_hash(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        200_000
    ).hex()


def daftar_user(username, password):
    username = username.strip()

    if not username or not password:
        return False, "Username dan password wajib diisi."

    if " " in username:
        return False, "Username tidak boleh mengandung spasi."

    if len(username) < 3 or len(username) > 20:
        return False, "Panjang username harus 3 sampai 20 karakter."

    if len(password) < 6:
        return False, "Password minimal 6 karakter."

    salt = secrets.token_hex(16)
    password_hash = buat_hash(password, salt)

    try:
        with koneksi_db() as conn:
            conn.execute(
                "INSERT INTO users (username, salt, password_hash) "
                "VALUES (?, ?, ?)",
                (username, salt, password_hash)
            )
        return True, "Registrasi berhasil. Silakan login menggunakan akun baru Anda."

    except sqlite3.IntegrityError:
        return False, "Username sudah digunakan. Silakan pilih username lain."
    except sqlite3.Error as err:
        return False, f"Terjadi kesalahan database: {err}"


def cek_login(username, password):
    try:
        with koneksi_db() as conn:
            user = conn.execute(
                "SELECT id, username, salt, password_hash "
                "FROM users WHERE username = ?",
                (username.strip(),)
            ).fetchone()

        if user is None:
            return None

        hash_input = buat_hash(password, user[2])

        if secrets.compare_digest(hash_input, user[3]):
            return {"id": user[0], "username": user[1]}

        return None
    except sqlite3.Error as err:
        messagebox.showerror(
            "Kesalahan Login",
            f"Gagal memverifikasi akun:\n{err}"
        )
        return None


def simpan_hasil(user_id, materi, tingkat_kesulitan,
                 skor, benar, total):
    tanggal = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    try:
        with koneksi_db() as conn:
            conn.execute("""
                INSERT INTO hasil_kuis
                (user_id, materi, tingkat_kesulitan,
                 skor, benar, total, tanggal)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                user_id, materi, tingkat_kesulitan,
                skor, benar, total, tanggal
            ))
        return True
    except sqlite3.Error as err:
        messagebox.showerror(
            "Gagal Menyimpan",
            f"Nilai tidak dapat disimpan ke database:\n{err}"
        )
        return False


def ambil_riwayat(user_id, kata_kunci="", filter_kesulitan="Semua"):
    query = """
        SELECT materi, tingkat_kesulitan,
               skor, benar, total, tanggal
        FROM hasil_kuis
        WHERE user_id = ?
    """
    parameter = [user_id]

    if kata_kunci.strip():
        query += " AND LOWER(materi) LIKE ?"
        parameter.append(f"%{kata_kunci.strip().lower()}%")

    if filter_kesulitan != "Semua":
        query += " AND tingkat_kesulitan = ?"
        parameter.append(filter_kesulitan)

    query += " ORDER BY id DESC"

    try:
        with koneksi_db() as conn:
            return conn.execute(query, parameter).fetchall()
    except sqlite3.Error:
        return []


def ambil_leaderboard(limit=10):
    try:
        with koneksi_db() as conn:
            return conn.execute("""
                SELECT u.username,
                       h.materi,
                       h.tingkat_kesulitan,
                       MAX(h.skor) AS skor_terbaik,
                       h.tanggal
                FROM hasil_kuis h
                JOIN users u ON h.user_id = u.id
                GROUP BY u.id
                ORDER BY skor_terbaik DESC, h.id ASC
                LIMIT ?
            """, (limit,)).fetchall()
    except sqlite3.Error:
        return []


def ambil_statistik(user_id):
    kosong = {
        "total_kuis": 0,
        "rata_rata": 0.0,
        "tertinggi": 0,
        "terendah": 0,
        "total_benar": 0,
        "total_soal": 0,
        "perkembangan": [],
        "per_materi": []
    }

    try:
        with koneksi_db() as conn:
            ringkasan = conn.execute("""
                SELECT COUNT(*),
                       COALESCE(AVG(skor), 0),
                       COALESCE(MAX(skor), 0),
                       COALESCE(MIN(skor), 0),
                       COALESCE(SUM(benar), 0),
                       COALESCE(SUM(total), 0)
                FROM hasil_kuis
                WHERE user_id = ?
            """, (user_id,)).fetchone()

            perkembangan = conn.execute("""
                SELECT materi, tingkat_kesulitan, skor, tanggal
                FROM hasil_kuis
                WHERE user_id = ?
                ORDER BY id ASC
            """, (user_id,)).fetchall()

            per_materi = conn.execute("""
                SELECT materi,
                       COUNT(*) AS jumlah_kuis,
                       ROUND(AVG(skor), 1) AS rata_rata,
                       MAX(skor) AS tertinggi
                FROM hasil_kuis
                WHERE user_id = ?
                GROUP BY materi
                ORDER BY rata_rata DESC
            """, (user_id,)).fetchall()

        return {
            "total_kuis": ringkasan[0],
            "rata_rata": round(ringkasan[1], 1),
            "tertinggi": ringkasan[2],
            "terendah": ringkasan[3],
            "total_benar": ringkasan[4],
            "total_soal": ringkasan[5],
            "perkembangan": perkembangan,
            "per_materi": per_materi
        }
    except sqlite3.Error:
        return kosong


# =====================================================
# APLIKASI TKINTER
# =====================================================

class SmartQuiz:

    def __init__(self, root):
        self.root = root
        self.root.title("SmartQuiz - Aplikasi Kuis Pembelajaran")
        self.root.geometry("780x640")
        self.root.minsize(660, 540)

        self.user = None
        self.materi = None
        self.tingkat_kesulitan = None

        self.daftar_soal = []
        self.indeks = 0
        self.jawaban_benar = 0
        self.jawaban_peserta = []

        # Variabel timer & status kuis
        self.waktu_tersisa = WAKTU_KUIS
        self.timer_id = None
        self.label_timer = None
        self.kuis_berjalan = False
        self.kuis_selesai = False
        self.waktu_habis = False

        self.style = ttk.Style()
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass

        self.style.configure("Judul.TLabel", font=("Arial", 19, "bold"))
        self.style.configure("Subjudul.TLabel", font=("Arial", 11))
        self.style.configure("Aksen.TButton", font=("Arial", 10, "bold"))

        self.root.protocol("WM_DELETE_WINDOW", self.konfirmasi_tutup)
        self.tampilkan_login()

    def konfirmasi_tutup(self):
        if self.kuis_berjalan and not self.kuis_selesai:
            yakin = messagebox.askyesno(
                "Konfirmasi Keluar",
                "Kuis sedang berlangsung. Jika keluar sekarang, progres kuis tidak akan tersimpan.\n\nYakin ingin menutup aplikasi?"
            )
            if not yakin:
                return

        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
        self.root.destroy()

    def bersihkan(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.label_timer = None

    def buat_judul(self, induk, teks):
        ttk.Label(
            induk,
            text=teks,
            style="Judul.TLabel"
        ).pack(pady=(12, 10))

    # -------------------------------------------------
    # LOGIN DAN REGISTRASI
    # -------------------------------------------------

    def tampilkan_login(self):
        self.bersihkan()
        self.kuis_berjalan = False

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(expand=True)

        self.buat_judul(frame, "SMARTQUIZ")

        ttk.Label(
            frame,
            text="Aplikasi Kuis & Latihan Soal Dasar Python dan TKJ",
            style="Subjudul.TLabel"
        ).pack(pady=(0, 18))

        kotak_form = ttk.LabelFrame(frame, text="Masuk atau Daftar Akun", padding=20)
        kotak_form.pack(fill="x")

        ttk.Label(kotak_form, text="Username (3–20 karakter, tanpa spasi)").pack(anchor="w")
        self.entry_username = ttk.Entry(kotak_form, width=38)
        self.entry_username.pack(pady=(4, 12))
        self.entry_username.focus()

        ttk.Label(kotak_form, text="Password (minimal 6 karakter)").pack(anchor="w")
        self.entry_password = ttk.Entry(kotak_form, width=38, show="*")
        self.entry_password.pack(pady=(4, 16))

        ttk.Button(
            kotak_form,
            text="Login",
            style="Aksen.TButton",
            command=self.proses_login
        ).pack(fill="x", pady=4)

        ttk.Button(
            kotak_form,
            text="Daftar Akun Baru",
            command=self.proses_daftar
        ).pack(fill="x", pady=4)

        self.entry_password.bind(
            "<Return>",
            lambda event: self.proses_login()
        )

        ttk.Label(
            frame,
            text="Petunjuk: Isi username dan password lalu klik 'Daftar Akun Baru' jika belum memiliki akun.",
            font=("Arial", 9, "italic")
        ).pack(pady=(14, 0))

    def proses_login(self):
        username = self.entry_username.get().strip()
        password = self.entry_password.get()

        if not username or not password:
            messagebox.showwarning(
                "Validasi Input",
                "Username dan password tidak boleh kosong."
            )
            return

        user = cek_login(username, password)

        if user is None:
            messagebox.showerror(
                "Login Gagal",
                "Username tidak ditemukan atau password salah."
            )
            return

        self.user = user
        self.tampilkan_menu()

    def proses_daftar(self):
        username = self.entry_username.get()
        password = self.entry_password.get()

        berhasil, pesan = daftar_user(username, password)

        if berhasil:
            messagebox.showinfo("Registrasi Berhasil", pesan)
            self.entry_password.delete(0, "end")
        else:
            messagebox.showerror("Registrasi Gagal", pesan)

    # -------------------------------------------------
    # MENU UTAMA & PETUNJUK PENGGUNAAN
    # -------------------------------------------------

    def tampilkan_menu(self):
        self.bersihkan()
        self.kuis_berjalan = False

        frame = ttk.Frame(self.root, padding=25)
        frame.pack(fill="both", expand=True)

        self.buat_judul(frame, "Menu Utama SmartQuiz")

        ttk.Label(
            frame,
            text=f"Selamat datang, {self.user['username']}!",
            font=("Arial", 12, "bold")
        ).pack(pady=(0, 12))

        kotak_pengaturan = ttk.LabelFrame(
            frame,
            text="Pengaturan Kuis",
            padding=15
        )
        kotak_pengaturan.pack(fill="x", pady=(0, 12))

        ttk.Label(kotak_pengaturan, text="Pilih Materi Latihan:").pack(anchor="w")
        self.pilihan_materi = ttk.Combobox(
            kotak_pengaturan,
            values=list(BANK_SOAL.keys()),
            state="readonly",
            width=40
        )
        self.pilihan_materi.current(0)
        self.pilihan_materi.pack(fill="x", pady=(4, 10))

        ttk.Label(kotak_pengaturan, text="Pilih Tingkat Kesulitan:").pack(anchor="w")
        self.pilihan_kesulitan = ttk.Combobox(
            kotak_pengaturan,
            values=["Mudah", "Sedang", "Sulit"],
            state="readonly",
            width=40
        )
        self.pilihan_kesulitan.current(0)
        self.pilihan_kesulitan.pack(fill="x", pady=(4, 8))

        ttk.Label(
            kotak_pengaturan,
            text="Keterangan: Mudah (konsep dasar) | Sedang (penerapan) | Sulit (analisis) — Waktu: 15 menit (10 soal).",
            font=("Arial", 9, "italic"),
            wraplength=650
        ).pack(anchor="w", pady=(2, 0))

        ttk.Button(
            frame,
            text="Mulai Kuis (10 Soal)",
            style="Aksen.TButton",
            command=self.mulai_kuis
        ).pack(fill="x", pady=(6, 5))

        ttk.Button(
            frame,
            text="Statistik Perkembangan Belajar",
            command=self.tampilkan_statistik
        ).pack(fill="x", pady=4)

        ttk.Button(
            frame,
            text="Lihat Riwayat Nilai",
            command=self.tampilkan_riwayat
        ).pack(fill="x", pady=4)

        ttk.Button(
            frame,
            text="Leaderboard (Top 10)",
            command=self.tampilkan_leaderboard
        ).pack(fill="x", pady=4)

        ttk.Button(
            frame,
            text="Petunjuk Penggunaan",
            command=self.tampilkan_petunjuk
        ).pack(fill="x", pady=4)

        ttk.Button(
            frame,
            text="Logout",
            command=self.logout
        ).pack(fill="x", pady=(10, 4))

    def tampilkan_petunjuk(self):
        self.bersihkan()

        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        self.buat_judul(frame, "Petunjuk Penggunaan SmartQuiz")

        area = tk.Text(
            frame,
            wrap="word",
            font=("Arial", 10),
            padx=12,
            pady=12,
            height=18
        )
        area.pack(fill="both", expand=True)

        panduan = (
            "1. MEMULAI KUIS\n"
            "   - Pilih materi (Dasar Python atau TKJ / Jaringan Komputer) dan tingkat kesulitan (Mudah, Sedang, Sulit).\n"
            "   - Setiap sesi terdiri dari 10 soal pilihan ganda yang diacak otomatis.\n\n"
            "2. ATURAN TIMER & PENILAIAN\n"
            "   - Batas waktu pengerjaan adalah 15 menit (00:15:00). Timer akan berwarna merah jika sisa waktu kurang dari 2 menit.\n"
            "   - Jika waktu habis, kuis otomatis selesai dan soal yang belum dijawab dianggap kosong.\n"
            "   - Nilai akhir dihitung dalam skala 0–100 dan langsung tersimpan ke database.\n\n"
            "3. PEMBAHASAN & RIWAYAT NILAI\n"
            "   - Setelah kuis selesai, klik 'Lihat Pembahasan Jawaban' untuk mengecek jawaban benar dan salah.\n"
            "   - Di menu 'Lihat Riwayat Nilai', Anda dapat mencari riwayat berdasarkan nama materi dan menyaringnya berdasarkan tingkat kesulitan.\n\n"
            "4. STATISTIK & LEADERBOARD\n"
            "   - Menu 'Statistik Perkembangan Belajar' menampilkan ringkasan skor, akurasi, grafik perkembangan 10 kuis terakhir, serta rata-rata tiap materi.\n"
            "   - Menu 'Leaderboard' menampilkan 10 pengguna dengan nilai tertinggi."
        )
        area.insert("1.0", panduan)
        area.config(state="disabled")

        bagian_bawah = ttk.Frame(self.root, padding=10)
        bagian_bawah.pack(fill="x")

        ttk.Button(
            bagian_bawah,
            text="Kembali ke Menu",
            command=self.tampilkan_menu
        ).pack()

    def logout(self):
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        self.kuis_berjalan = False
        self.user = None
        self.tampilkan_login()

    # -------------------------------------------------
    # KUIS DAN TIMER
    # -------------------------------------------------

    def mulai_kuis(self):
        self.materi = self.pilihan_materi.get()
        self.tingkat_kesulitan = self.pilihan_kesulitan.get()

        if self.materi not in BANK_SOAL or self.tingkat_kesulitan not in BANK_SOAL[self.materi]:
            messagebox.showerror(
                "Validasi Kategori",
                "Kategori materi atau tingkat kesulitan tidak valid."
            )
            return

        kumpulan_soal = BANK_SOAL[self.materi][self.tingkat_kesulitan]

        if len(kumpulan_soal) < JUMLAH_SOAL:
            messagebox.showerror(
                "Soal Tidak Cukup",
                "Jumlah soal pada kategori ini belum mencukupi."
            )
            return

        self.daftar_soal = random.sample(kumpulan_soal, JUMLAH_SOAL)
        self.indeks = 0
        self.jawaban_benar = 0
        self.jawaban_peserta = []

        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)

        self.waktu_tersisa = WAKTU_KUIS
        self.timer_id = None
        self.kuis_berjalan = True
        self.kuis_selesai = False
        self.waktu_habis = False

        self.tampilkan_soal()
        self.timer_id = self.root.after(1000, self.hitung_mundur)

    def hitung_mundur(self):
        if self.kuis_selesai:
            return

        if self.waktu_tersisa <= 0:
            self.waktu_habis = True
            while len(self.jawaban_peserta) < JUMLAH_SOAL:
                self.jawaban_peserta.append("")
            self.selesaikan_kuis()
            return

        menit, detik = divmod(self.waktu_tersisa, 60)
        teks_waktu = f"Sisa Waktu: {menit:02d}:{detik:02d}"

        if self.label_timer is not None:
            try:
                warna = "red" if self.waktu_tersisa <= 120 else "#1f6aa5"
                self.label_timer.config(text=teks_waktu, foreground=warna)
            except tk.TclError:
                pass

        self.waktu_tersisa -= 1
        self.timer_id = self.root.after(1000, self.hitung_mundur)

    def tampilkan_soal(self):
        self.bersihkan()

        soal = self.daftar_soal[self.indeks]

        frame = ttk.Frame(self.root, padding=25)
        frame.pack(fill="both", expand=True)

        header = ttk.Frame(frame)
        header.pack(fill="x", pady=(0, 12))

        ttk.Label(
            header,
            text=f"{self.materi} ({self.tingkat_kesulitan})",
            font=("Arial", 14, "bold")
        ).pack(side="left")

        menit, detik = divmod(self.waktu_tersisa, 60)
        warna_awal = "red" if self.waktu_tersisa <= 120 else "#1f6aa5"
        self.label_timer = ttk.Label(
            header,
            text=f"Sisa Waktu: {menit:02d}:{detik:02d}",
            font=("Arial", 12, "bold"),
            foreground=warna_awal
        )
        self.label_timer.pack(side="right")

        ttk.Label(
            frame,
            text=f"Soal {self.indeks + 1} dari {JUMLAH_SOAL}",
            font=("Arial", 11, "italic")
        ).pack(anchor="w", pady=(0, 10))

        kotak_soal = ttk.LabelFrame(frame, text="Pertanyaan", padding=18)
        kotak_soal.pack(fill="both", expand=True)

        ttk.Label(
            kotak_soal,
            text=soal["soal"],
            font=("Arial", 13),
            wraplength=660,
            justify="left"
        ).pack(anchor="w", pady=(4, 18))

        self.pilihan_jawaban = tk.StringVar(value="")

        for opsi in soal["opsi"]:
            ttk.Radiobutton(
                kotak_soal,
                text=opsi,
                value=opsi,
                variable=self.pilihan_jawaban
            ).pack(anchor="w", pady=7)

        navigasi = ttk.Frame(frame)
        navigasi.pack(fill="x", pady=(18, 0))

        ttk.Button(
            navigasi,
            text="Batalkan Kuis",
            command=self.batal_kuis
        ).pack(side="left")

        ttk.Button(
            navigasi,
            text=(
                "Soal Berikutnya"
                if self.indeks < JUMLAH_SOAL - 1
                else "Selesaikan Kuis"
            ),
            style="Aksen.TButton",
            command=self.proses_jawaban
        ).pack(side="right")

    def batal_kuis(self):
        yakin = messagebox.askyesno(
            "Batalkan Kuis",
            "Yakin ingin membatalkan kuis ini dan kembali ke Menu Utama?"
        )
        if yakin:
            if self.timer_id is not None:
                self.root.after_cancel(self.timer_id)
                self.timer_id = None
            self.kuis_berjalan = False
            self.tampilkan_menu()

    def proses_jawaban(self):
        if self.kuis_selesai:
            return

        pilihan = self.pilihan_jawaban.get()

        if not pilihan:
            messagebox.showwarning(
                "Pilih Jawaban",
                "Silakan pilih salah satu jawaban sebelum melanjutkan."
            )
            return

        soal = self.daftar_soal[self.indeks]
        self.jawaban_peserta.append(pilihan)

        if pilihan == soal["jawaban"]:
            self.jawaban_benar += 1

        if self.indeks < JUMLAH_SOAL - 1:
            self.indeks += 1
            self.tampilkan_soal()
        else:
            self.selesaikan_kuis()

    def selesaikan_kuis(self):
        if self.kuis_selesai:
            return

        self.kuis_selesai = True
        self.kuis_berjalan = False

        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        skor = round(self.jawaban_benar / JUMLAH_SOAL * 100)

        simpan_hasil(
            self.user["id"],
            self.materi,
            self.tingkat_kesulitan,
            skor,
            self.jawaban_benar,
            JUMLAH_SOAL
        )

        self.tampilkan_hasil(skor)

    # -------------------------------------------------
    # HASIL KUIS & PEMBAHASAN
    # -------------------------------------------------

    def tampilkan_hasil(self, skor):
        self.bersihkan()

        frame = ttk.Frame(self.root, padding=25)
        frame.pack(expand=True)

        self.buat_judul(frame, "Kuis Selesai!")

        if self.waktu_habis:
            ttk.Label(
                frame,
                text="Waktu pengerjaan telah habis!",
                foreground="red",
                font=("Arial", 11, "bold")
            ).pack(pady=4)

        kotak_hasil = ttk.LabelFrame(frame, text="Ringkasan Nilai", padding=20)
        kotak_hasil.pack(fill="x", pady=10)

        ttk.Label(
            kotak_hasil,
            text=f"Materi: {self.materi} ({self.tingkat_kesulitan})",
            font=("Arial", 11)
        ).pack(pady=3)

        ttk.Label(
            kotak_hasil,
            text=f"Nilai Anda: {skor}",
            font=("Arial", 24, "bold"),
            foreground="#1f6aa5"
        ).pack(pady=10)

        ttk.Label(
            kotak_hasil,
            text=f"Jawaban benar: {self.jawaban_benar} dari {JUMLAH_SOAL} | Jawaban salah: {JUMLAH_SOAL - self.jawaban_benar}"
        ).pack(pady=3)

        ttk.Button(
            frame,
            text="Lihat Pembahasan Jawaban",
            style="Aksen.TButton",
            command=self.tampilkan_pembahasan
        ).pack(fill="x", pady=(12, 5))

        ttk.Button(
            frame,
            text="Lihat Statistik Perkembangan",
            command=self.tampilkan_statistik
        ).pack(fill="x", pady=4)

        ttk.Button(
            frame,
            text="Lihat Leaderboard",
            command=self.tampilkan_leaderboard
        ).pack(fill="x", pady=4)

        ttk.Button(
            frame,
            text="Lihat Riwayat Nilai",
            command=self.tampilkan_riwayat
        ).pack(fill="x", pady=4)

        ttk.Button(
            frame,
            text="Kembali ke Menu",
            command=self.tampilkan_menu
        ).pack(fill="x", pady=4)

    def tampilkan_pembahasan(self):
        self.bersihkan()

        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        self.buat_judul(frame, "Pembahasan Jawaban")

        area = tk.Text(
            frame,
            wrap="word",
            font=("Arial", 10),
            padx=10,
            pady=10,
            width=75,
            height=18
        )
        area.pack(fill="both", expand=True)

        area.tag_configure("benar", foreground="#1b7a34", font=("Arial", 10, "bold"))
        area.tag_configure("salah", foreground="#c62828", font=("Arial", 10, "bold"))
        area.tag_configure("kosong", foreground="#ef6c00", font=("Arial", 10, "bold"))

        for nomor, soal in enumerate(self.daftar_soal, start=1):
            pilihan = self.jawaban_peserta[nomor - 1]

            if pilihan == "":
                status = "BELUM DIJAWAB"
                teks_pilihan = "Tidak dijawab"
                tag_status = "kosong"
            elif pilihan == soal["jawaban"]:
                status = "BENAR"
                teks_pilihan = pilihan
                tag_status = "benar"
            else:
                status = "SALAH"
                teks_pilihan = pilihan
                tag_status = "salah"

            area.insert("end", f"{nomor}. {soal['soal']}\n")
            area.insert("end", f"   Jawaban Anda: {teks_pilihan} ")
            area.insert("end", f"({status})\n", tag_status)
            area.insert("end", f"   Jawaban benar: {soal['jawaban']}\n\n")

        area.config(state="disabled")

        ttk.Button(
            frame,
            text="Kembali ke Hasil",
            command=lambda: self.tampilkan_hasil(
                round(self.jawaban_benar / JUMLAH_SOAL * 100)
            )
        ).pack(pady=10)

    # -------------------------------------------------
    # STATISTIK PERKEMBANGAN BELAJAR
    # -------------------------------------------------

    def tampilkan_statistik(self):
        self.bersihkan()

        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        self.buat_judul(frame, "Statistik Perkembangan Belajar")

        data = ambil_statistik(self.user["id"])

        if data["total_kuis"] == 0:
            ttk.Label(
                frame,
                text="Belum ada data kuis. Silakan kerjakan kuis terlebih dahulu.",
                font=("Arial", 11)
            ).pack(pady=40)

            ttk.Button(
                frame,
                text="Kembali ke Menu",
                command=self.tampilkan_menu
            ).pack(pady=10)
            return

        frame_ringkasan = ttk.LabelFrame(
            frame,
            text="Ringkasan Pengerjaan Kuis",
            padding=12
        )
        frame_ringkasan.pack(fill="x", pady=(0, 12))

        akurasi = round(
            (data["total_benar"] / data["total_soal"]) * 100, 1
        ) if data["total_soal"] > 0 else 0

        item_ringkasan = [
            ("Total Kuis", f"{data['total_kuis']}x"),
            ("Rata-rata Nilai", f"{data['rata_rata']}"),
            ("Nilai Tertinggi", f"{data['tertinggi']}"),
            ("Nilai Terendah", f"{data['terendah']}"),
            ("Akurasi Jawaban", f"{akurasi}%")
        ]

        for idx, (judul_item, nilai_item) in enumerate(item_ringkasan):
            frame_ringkasan.columnconfigure(idx, weight=1)
            kotak = ttk.Frame(frame_ringkasan)
            kotak.grid(row=0, column=idx, padx=5)

            ttk.Label(kotak, text=judul_item, font=("Arial", 9)).pack()
            ttk.Label(
                kotak,
                text=nilai_item,
                font=("Arial", 14, "bold")
            ).pack(pady=(2, 0))

        frame_grafik = ttk.LabelFrame(
            frame,
            text="Grafik Perkembangan Nilai (10 Kuis Terakhir)",
            padding=10
        )
        frame_grafik.pack(fill="x", pady=(0, 12))

        lebar_canvas = 680
        tinggi_canvas = 170
        canvas = tk.Canvas(
            frame_grafik,
            width=lebar_canvas,
            height=tinggi_canvas,
            bg="white",
            highlightthickness=1,
            highlightbackground="#cccccc"
        )
        canvas.pack()

        riwayat_terakhir = data["perkembangan"][-10:]
        pad_kiri, pad_kanan = 45, 25
        pad_atas, pad_bawah = 20, 30
        area_w = lebar_canvas - pad_kiri - pad_kanan
        area_h = tinggi_canvas - pad_atas - pad_bawah

        for nilai_garis in (0, 50, 100):
            y = pad_atas + area_h - (nilai_garis / 100 * area_h)
            canvas.create_line(
                pad_kiri, y, lebar_canvas - pad_kanan, y,
                fill="#e6e6e6", dash=(3, 3)
            )
            canvas.create_text(
                pad_kiri - 10, y,
                text=str(nilai_garis),
                anchor="e",
                font=("Arial", 8),
                fill="#666666"
            )

        jumlah_titik = len(riwayat_terakhir)
        koordinat = []

        for i, (_, _, skor_item, _) in enumerate(riwayat_terakhir):
            if jumlah_titik == 1:
                x = pad_kiri + area_w / 2
            else:
                x = pad_kiri + (i / (jumlah_titik - 1)) * area_w
            y = pad_atas + area_h - (skor_item / 100 * area_h)
            koordinat.append((x, y, skor_item, i + 1))

        for i in range(len(koordinat) - 1):
            x1, y1, _, _ = koordinat[i]
            x2, y2, _, _ = koordinat[i + 1]
            canvas.create_line(x1, y1, x2, y2, fill="#1f6aa5", width=2)

        for x, y, skor_item, urutan in koordinat:
            canvas.create_oval(
                x - 4, y - 4, x + 4, y + 4,
                fill="#1f6aa5", outline="white", width=1
            )
            canvas.create_text(
                x, y - 10,
                text=str(skor_item),
                font=("Arial", 8, "bold"),
                fill="#1f6aa5"
            )
            canvas.create_text(
                x, tinggi_canvas - 12,
                text=f"Kuis {urutan}",
                font=("Arial", 8),
                fill="#555555"
            )

        frame_materi = ttk.LabelFrame(
            frame,
            text="Statistik per Materi",
            padding=8
        )
        frame_materi.pack(fill="both", expand=True)

        tabel = ttk.Treeview(
            frame_materi,
            columns=("materi", "jumlah", "rata", "tertinggi"),
            show="headings",
            height=4
        )
        tabel.heading("materi", text="Materi")
        tabel.heading("jumlah", text="Jumlah Kuis")
        tabel.heading("rata", text="Rata-rata Nilai")
        tabel.heading("tertinggi", text="Nilai Tertinggi")

        tabel.column("materi", width=250)
        tabel.column("jumlah", width=120, anchor="center")
        tabel.column("rata", width=130, anchor="center")
        tabel.column("tertinggi", width=130, anchor="center")
        tabel.pack(fill="both", expand=True)

        for materi_item, jml, rata, maks in data["per_materi"]:
            tabel.insert(
                "",
                "end",
                values=(materi_item, f"{jml}x", rata, maks)
            )

        bagian_bawah = ttk.Frame(self.root, padding=8)
        bagian_bawah.pack(fill="x")

        ttk.Button(
            bagian_bawah,
            text="Kembali ke Menu",
            command=self.tampilkan_menu
        ).pack()

    # -------------------------------------------------
    # RIWAYAT NILAI (PENCARIAN & FILTER)
    # -------------------------------------------------

    def tampilkan_riwayat(self):
        self.bersihkan()

        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        self.buat_judul(frame, "Riwayat Nilai Kuis")

        frame_filter = ttk.Frame(frame)
        frame_filter.pack(fill="x", pady=(0, 8))

        ttk.Label(frame_filter, text="Cari Materi:").pack(side="left", padx=(0, 5))
        self.entry_cari_riwayat = ttk.Entry(frame_filter, width=22)
        self.entry_cari_riwayat.pack(side="left", padx=(0, 12))

        ttk.Label(frame_filter, text="Kesulitan:").pack(side="left", padx=(0, 5))
        self.combo_filter_kesulitan = ttk.Combobox(
            frame_filter,
            values=["Semua", "Mudah", "Sedang", "Sulit"],
            state="readonly",
            width=12
        )
        self.combo_filter_kesulitan.current(0)
        self.combo_filter_kesulitan.pack(side="left", padx=(0, 12))

        ttk.Button(
            frame_filter,
            text="Terapkan",
            command=self.muat_ulang_riwayat
        ).pack(side="left", padx=(0, 5))

        ttk.Button(
            frame_filter,
            text="Reset",
            command=self.reset_filter_riwayat
        ).pack(side="left")

        self.entry_cari_riwayat.bind(
            "<KeyRelease>",
            lambda event: self.muat_ulang_riwayat()
        )
        self.combo_filter_kesulitan.bind(
            "<<ComboboxSelected>>",
            lambda event: self.muat_ulang_riwayat()
        )

        self.label_status_riwayat = ttk.Label(
            frame,
            text="",
            font=("Arial", 9, "italic")
        )
        self.label_status_riwayat.pack(anchor="w", pady=(0, 6))

        frame_tabel = ttk.Frame(frame)
        frame_tabel.pack(fill="both", expand=True)

        kolom = ("materi", "kesulitan", "skor", "benar", "tanggal")

        self.tabel_riwayat = ttk.Treeview(
            frame_tabel,
            columns=kolom,
            show="headings",
            height=13
        )

        self.tabel_riwayat.heading("materi", text="Materi")
        self.tabel_riwayat.heading("kesulitan", text="Kesulitan")
        self.tabel_riwayat.heading("skor", text="Nilai")
        self.tabel_riwayat.heading("benar", text="Jawaban Benar")
        self.tabel_riwayat.heading("tanggal", text="Tanggal")

        self.tabel_riwayat.column("materi", width=210)
        self.tabel_riwayat.column("kesulitan", width=95, anchor="center")
        self.tabel_riwayat.column("skor", width=75, anchor="center")
        self.tabel_riwayat.column("benar", width=120, anchor="center")
        self.tabel_riwayat.column("tanggal", width=165, anchor="center")

        scrollbar = ttk.Scrollbar(
            frame_tabel,
            orient="vertical",
            command=self.tabel_riwayat.yview
        )
        self.tabel_riwayat.configure(yscrollcommand=scrollbar.set)

        self.tabel_riwayat.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.muat_ulang_riwayat()

        bagian_bawah = ttk.Frame(self.root, padding=10)
        bagian_bawah.pack(fill="x")

        ttk.Button(
            bagian_bawah,
            text="Kembali ke Menu",
            command=self.tampilkan_menu
        ).pack()

    def muat_ulang_riwayat(self):
        for item in self.tabel_riwayat.get_children():
            self.tabel_riwayat.delete(item)

        kata_kunci = self.entry_cari_riwayat.get()
        kesulitan = self.combo_filter_kesulitan.get()

        hasil = ambil_riwayat(self.user["id"], kata_kunci, kesulitan)

        for materi, kesulitan_db, skor, benar, total, tanggal in hasil:
            self.tabel_riwayat.insert(
                "",
                "end",
                values=(
                    materi,
                    kesulitan_db,
                    skor,
                    f"{benar}/{total}",
                    tanggal
                )
            )

        if len(hasil) == 0:
            self.label_status_riwayat.config(
                text="Tidak ada riwayat yang sesuai dengan filter."
            )
        else:
            self.label_status_riwayat.config(
                text=f"Menampilkan {len(hasil)} data riwayat."
            )

    def reset_filter_riwayat(self):
        self.entry_cari_riwayat.delete(0, "end")
        self.combo_filter_kesulitan.current(0)
        self.muat_ulang_riwayat()

    # -------------------------------------------------
    # LEADERBOARD (TOP 10)
    # -------------------------------------------------

    def tampilkan_leaderboard(self):
        self.bersihkan()

        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        self.buat_judul(frame, "Leaderboard - Top 10 Nilai Terbaik")

        kolom = (
            "peringkat",
            "username",
            "materi",
            "kesulitan",
            "skor",
            "tanggal"
        )

        tabel = ttk.Treeview(
            frame,
            columns=kolom,
            show="headings",
            height=12
        )

        tabel.heading("peringkat", text="Peringkat")
        tabel.heading("username", text="Username")
        tabel.heading("materi", text="Materi")
        tabel.heading("kesulitan", text="Kesulitan")
        tabel.heading("skor", text="Nilai Terbaik")
        tabel.heading("tanggal", text="Tanggal")

        tabel.column("peringkat", width=80, anchor="center")
        tabel.column("username", width=130)
        tabel.column("materi", width=180)
        tabel.column("kesulitan", width=90, anchor="center")
        tabel.column("skor", width=95, anchor="center")
        tabel.column("tanggal", width=155, anchor="center")

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=tabel.yview
        )
        tabel.configure(yscrollcommand=scrollbar.set)

        tabel.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        data_leaderboard = ambil_leaderboard(10)

        for peringkat, (username, materi, kesulitan, skor, tanggal) in enumerate(
            data_leaderboard,
            start=1
        ):
            tabel.insert(
                "",
                "end",
                values=(
                    f"#{peringkat}",
                    username,
                    materi,
                    kesulitan,
                    skor,
                    tanggal
                )
            )

        bagian_bawah = ttk.Frame(self.root, padding=10)
        bagian_bawah.pack(fill="x")

        ttk.Button(
            bagian_bawah,
            text="Kembali ke Menu",
            command=self.tampilkan_menu
        ).pack()


# =====================================================
# MENJALANKAN APLIKASI
# =====================================================

if __name__ == "__main__":
    inisialisasi_database()

    root = tk.Tk()
    aplikasi = SmartQuiz(root)

    root.mainloop()
