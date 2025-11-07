Ringkasan singkat

Folder ini berisi artefak untuk pemeriksaan kebijakan autentikasi / password pada dua situs:

https://mfa-mypetra.projects.petra.ac.id/login

https://chat.studioimpactid.com/login

Tujuan: mengumpulkan bukti (network, DB, cookie, output skrip), menganalisis kebijakan autentikasi, dan membuat rekomendasi perbaikan.

Informasi siapa yang menjalankan

Pelaksana (Operator): Abiel Nathanael Georgius Pasaribu

Peran: Pemilik, Pengembang dan Security Tester

Email kontak: abielpasaribu@gmail.com

Tanggal eksekusi: 17-18 September 2025

Nomor telepon: 081338987883

PRIVACY & AUTHORIZATION

Anda adalah pemilik situs (atau memiliki otorisasi). Pastikan:

Hanya gunakan akun test (jangan gunakan akun user sebenarnya).

Jangan mempublikasikan password atau data pribadi pengguna nyata.

Jika bukti akan dikirimkan ke pihak ketiga, redaksi (mask) alamat email & ID pengguna.

Struktur folder:

impact_auth_policy_check_folder/my_petra
├─ evidence/ # semua screenshot & output disimpan di sini
│ ├─ 01_sso_network_redirect.png
│ ├─ 02_users_table_structure.png
│ ├─ 03_sample_hashes.txt
│ ├─ 04_cookies_after_login.png
│ └─ 05_rate_limit_output.txt
├─ scripts/
│ ├─ check_rate_limit.py
│ ├─ check_cookie_flags.py
│ └─ read_db_sample.sql
├─ tooling/
│ └─ impact_auth_policy_check.postman_collection.json
├─ report.md
└─ README.txt <-- file ini

impact_auth_policy_check_folder/chat_studio
├─ evidence/ # semua screenshot & output disimpan di sini
│ ├─ 01_sso_network_redirect.png
│ ├─ 02_users_table_structure.png
│ ├─ 03_sample_hashes.txt
│ ├─ 04_cookies_after_login.png
│ └─ 05_rate_limit_output.txt
├─ scripts/
│ ├─ check_rate_limit.py
│ ├─ check_cookie_flags.py
│ └─ read_db_sample.sql
├─ tooling/
│ └─ impact_auth_policy_check.postman_collection.json
├─ report.md
└─ README.txt <-- file ini

Prasyarat (apa yang diperlukan)

Akses ke server / hosting / phpMyAdmin atau akses database read-only.

Akun test biasa dan akun test admin (jangan gunakan akun produksi nyata).

Komputer dengan Chrome (atau browser lain) & fitur DevTools.

Python 3 terpasang (jika ingin menjalankan skrip).

(Opsional) Postman terinstal, OWASP ZAP jika mau jalankan baseline scan.

Hak untuk membuat/menyimpan file di folder impact_auth_policy_check_folder.

Akun test

User biasa: test_user@example.com
 / Password: TestUserPass123!

Admin test: admin_user@example.com
 / Password: AdminPass123!

Langkah-langkah reproduksi:

Persiapan

Pastikan folder impact_auth_policy_check_folder sudah ada.

Pastikan subfolder evidence/, scripts/, tooling/ ada.

Siapkan akun test (user & admin) dan catat kredensial di tempat aman (jangan di-commit ke VCS).

Tangkap bukti: Network Redirect ke Google SSO

Buka Chrome → buka halaman login target (mis. https://mfa-mypetra.projects.petra.ac.id/login
).

Tekan F12 → pilih tab Network → centang Preserve log.

Klik tombol Sign in with Google.

Di panel Network, cari request yang mengarah ke accounts.google.com atau yang berstatus 302.

Pilih request → tab Headers → screenshot yang menampilkan Request URL, Status, dan header Location.

Simpan screenshot sebagai: evidence/01_sso_network_redirect.png.

Tangkap bukti: Cookie flags setelah login

Login pakai akun test (form login biasa atau SSO yang berhasil).

Tekan F12 → pilih tab Application → di panel kiri buka Cookies → pilih domain.

Ambil screenshot yang menampilkan nama cookie, kolom HttpOnly, Secure, SameSite.

Simpan sebagai: evidence/04_cookies_after_login.png.

Alternatif CLI:

curl -i -X POST "https://chat.studioimpactid.com/login" \
  -d "email=test_user@example.com&password=TestUserPass123!" -L


Simpan output jika perlu.

Tangkap bukti: Struktur table users & contoh hash (phpMyAdmin)

Login ke phpMyAdmin (atau gunakan client DB yang Anda punya).

Pilih database aplikasi, buka tabel users / accounts.

Klik tab Structure → screenshot → simpan sebagai evidence/02_users_table_structure.png.

Klik Browse → salin 1–3 nilai kolom password (redact sebagian bila sensitif) → simpan teks ke evidence/03_sample_hashes.txt.

Jika menggunakan SQL:

DESCRIBE users;
SELECT id, email, password FROM users LIMIT 3;


Simpan hasilnya ke file teks.

Jalankan skrip rate-limit (aman)

Masuk ke folder scripts:

cd impact_auth_policy_check_folder/scripts


Pastikan file check_rate_limit.py berisi (contoh script):

import requests, time
BASE = "https://chat.studioimpactid.com/login"   # ganti sesuai target
MAX_ATTEMPTS = 10
DATA = {"email": "nonexistent_user@example.com", "password": "WrongPassword123!"}
s = requests.Session()
for i in range(1, MAX_ATTEMPTS+1):
    r = s.post(BASE, data=DATA, allow_redirects=False)
    print(f"Attempt {i}: status={r.status_code}")
    for h in ("Retry-After","X-RateLimit-Limit","X-RateLimit-Remaining","X-RateLimit-Reset"):
        if h in r.headers:
            print("  ", h, ":", r.headers[h])
    time.sleep(1)


Jalankan:

python3 check_rate_limit.py > ../evidence/05_rate_limit_output.txt


Periksa evidence/05_rate_limit_output.txt untuk hasil.

(Opsional) Import & jalankan Postman collection

Buka Postman → Import → pilih file tooling/impact_auth_policy_check.postman_collection.json.

Set environment variable base_url ke target (mis. https://chat.studioimpactid.com
).

Jalankan request Start SSO (GET) dan Login (form) untuk melihat headers / redirect.

(Opsional) Jalankan ZAP baseline (non-intrusive)

Jika ZAP terpasang: jalankan

zap-baseline.py -t https://chat.studioimpactid.com -r ../evidence/zap_report.html


Simpan laporan di evidence/zap_report.html.

Susun laporan

Buka report.md template dan isi: temuan, deskripsi, bukti (file di evidence/), rekomendasi.

Konversi ke Word jika perlu:

Opsi 1: buka report.md di Microsoft Word lalu Save As → .docx.

Opsi 2: jika punya pandoc: pandoc report.md -o report.docx.

Panduan redaksi bukti

Saat menyalin hash/password: redact sebagian (contoh: $2y$12$abcdefghijklmnop... → simpan hanya prefix & 6 karakter).

Saat screenshot phpMyAdmin: redaksi alamat email atau user jika itu akun nyata.

Nama file bukti harus sesuai template di atas (01_..., 02_..., dst).

Checklist hasil akhir (sebelum menutup proyek)

 evidence/ minimal berisi: 01_sso_network_redirect.png, 02_users_table_structure.png, 03_sample_hashes.txt, 04_cookies_after_login.png, 05_rate_limit_output.txt

 Semua file tersimpan di impact_auth_policy_check_folder (struktur lengkap).

 report.md terisi & report.docx (opsional) dibuat.

 Semua password & data sensitif di-redact.

 Email/komunikasi: jika perlu, kirimkan ringkasan ke tim / pemilik hosting.

Masalah umum & solusinya

DevTools tidak menunjukkan redirect: pastikan Preserve log dicentang dan Anda mengklik tombol SSO sekali lagi.

Tidak bisa akses phpMyAdmin: minta akses read-only ke DBA atau gunakan script read-only DB user.

Skrip Python error: pastikan Python 3 & modul requests terpasang (pip3 install requests).

Postman tidak menunjukkan redirect: cek pengaturan Follow Redirects (nonaktifkan bila ingin melihat 302).

Catatan keamanan & etika

Jangan jalankan active scans/attacks (burp active scan, fuzzing) tanpa prosedur persetujuan tambahan meskipun Anda pemilik — terutama jika server produksi melayani pengguna.

Simpan bukti di lokasi yang aman, batasi akses hanya untuk tim yang berwenang.

Tanda tangan / verifikasi

Pelaksana: Abiel Nathanael Georgius Pasaribu (tanda tangan / ketik nama)

Tanggal: 18 September 2025

Kontak saya: abielpasaribu@gmail.com

--- End of README.txt