# Birru Fiverr Seller Kit

Plugin Claude untuk seller Fiverr layanan kreatif digital (3D modeling, anime illustration, graphic for stream). Dibuat oleh Birru Creative Ecosystem dan terbuka untuk umum: siapa pun dapat memasang dan memakainya untuk akun Fiverr sendiri.

## Isi plugin

| Skill | Fungsi | Pengguna |
|---|---|---|
| cs-inggris-pemula-3d | Balasan chat buyer 3D mengikuti 16 tahap SOP Chat Admin, dengan penjelasan | Admin baru akun 3D |
| cs-inggris-pemula-gfs | Balasan chat buyer GFS mengikuti SOP Chat Admin GFS, dengan penjelasan dan format BREAKDOWN | Admin baru akun Anime & GFS |
| cs-inggris-advance-3d | Balasan cepat sesuai arahan admin + terjemahan | Admin berpengalaman akun 3D |
| cs-inggris-advance-gfs | Terjemahan, maksud klien, dan opsi balasan | Admin berpengalaman akun Anime & GFS |
| cs-mira-headhunter-3d | Balasan untuk Mira (Template A–E) | Admin akun 3D |
| cs-mira-headhunter-gfs | Balasan untuk Mira (Template A–E) | Admin akun Anime & GFS |
| cek-gig-incognito | Posisi gig halaman 1–10 (original dan ads) + loves | Admin Marketing, Koordinator |
| riset-kompetitor-page1 | Kompetitor Indonesia di halaman 1 + analisis kenapa ramai | Admin Marketing, Koordinator |
| rnd-gig | Draft gig baru (judul, tag, deskripsi, paket, FAQ) | Admin Marketing, Koordinator |
| evaluasi-akun-fiverr-birru | Halaman artifact evaluasi mingguan per akun Fiverr: baca screenshot, diagnosa per gig, antrean update gig, riwayat, log perubahan, tab SEO gig dan CSing | Admin Marketing, Koordinator, pendamping |

Skill CS memakai file isian per akun di folder `references/` masing-masing skill (data akun, produk, dan harga). File tersebut berstatus BELUM DIISI; skill akan meminta admin mengisinya satu kali saat pertama dipakai. Angka di SOP hanya contoh.

## Cara pasang

### Aplikasi Claude (claude.ai dan desktop)

1. **Customize → Plugins → Add marketplace**, lalu masukkan `Ikprld15/birru-fiverr-seller-kit`.
2. Pasang plugin **birru-fiverr-seller-kit**, lalu nyalakan **Sync automatically**.
3. Untuk skill riset (cek-gig-incognito, riset-kompetitor-page1, rnd-gig): gunakan aplikasi Claude desktop.

### Claude Code

```
/plugin marketplace add Ikprld15/birru-fiverr-seller-kit
/plugin install birru-fiverr-seller-kit@birru-fiverr-seller-kit
```

## Halaman Evaluasi akun Fiverr

Ketik "evaluasi akun fiverr" beserta nama akun dan link profil publik. Satu halaman untuk satu akun Fiverr, dievaluasi setiap Jumat. Isinya Review akun (8 kotak screenshot dan aktivitas minggu ini), Laporan (alur buyer, 9 area dengan grafik, diagnosa per gig, antrean update gig, kalender aksi, unduh PDF), Riwayat mingguan, Log perubahan gig, SEO gig, CSing, dan Metode. Aturan bersumber dari Modul Diagnosa Performa Gig Fiverr, Modul Fiverr, dan Help Center Fiverr (`references/acuan-modul.md`).

## Ketentuan

1. Perubahan isi skill hanya dilakukan oleh pengelola di repository ini.
2. Pengguna tidak boleh membuat salinan skill dengan nama yang sama di akun pribadi.
3. Masukan perbaikan skill disampaikan ke pengelola beserta contoh kasusnya.

## Cara update (pengelola)

1. Edit file di folder `plugins/nifty-studio/skills/[nama-skill]/` (nama folder ini dipertahankan dari versi lama).
2. Naikkan `version` di `.claude-plugin/marketplace.json` dan `plugins/nifty-studio/.claude-plugin/plugin.json`, lalu catat di CHANGELOG.md.
3. Commit dengan pesan yang jelas, contoh `cs-inggris-pemula-3d: tambah aturan face rigging`.
4. Di Claude, buka marketplace lalu pilih **Check for updates**.
