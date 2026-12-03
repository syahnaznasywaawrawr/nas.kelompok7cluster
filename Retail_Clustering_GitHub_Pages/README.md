# Retail Location Intelligence — Kelompok 7
Dashboard deployment bagian Clustering (Chapter IV.D) dari penelitian Retail Location Risk & Opportunity Analysis. Aplikasi statis HTML/CSS/JavaScript, dapat langsung berjalan di GitHub Pages tanpa server Python, token, atau API eksternal.

## Deploy di GitHub Pages
1. Ekstrak ZIP. Buat repository baru (misalnya `retail-location-clustering`) di GitHub, pilih Public jika menggunakan GitHub Free. Periksa izin publikasi dataset kelompok sebelum upload.
2. Upload **isi** folder hasil ekstrak (index.html, style.css, model.js, app.js, folder data, scripts, README, dan .nojekyll) ke root repo, bukan ZIP dan bukan folder pembungkus.
3. Commit changes ke branch `main`.
4. Buka Settings > Pages > Build and deployment. Pilih Source = Deploy from a branch, Branch = main, Folder = /(root), lalu Save.
5. Setelah deployment berhasil, buka URL yang ditampilkan oleh Pages (biasanya `https://USERNAME.github.io/retail-location-clustering/`).
Dokumentasi resmi: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## Jalankan lokal
Dari folder yang berisi index.html: `python -m http.server 8000`, lalu buka http://localhost:8000. Jangan membuka index.html dengan file:// karena fetch data mungkin diblokir browser. Python hanya digunakan sebagai server file lokal; tidak diperlukan saat hosting di GitHub Pages.

## Model yang digunakan
Model utama notebook `Data_Analis_kelompok_7 (1).ipynb`, cell 188–189, 203–218, 229–236: K-Means Balanced, 3 cluster, random_state=42, n_init=20. Bobot 50% lima crime rate (masing-masing 0,10) dan 50% tiga indikator pasar (masing-masing 1/6); setelah log1p dan RobustScaler, fitur dikali akar bobot. Model mengalokasikan input ke centroid terdekat. 7.173 kota snapshot 2025: C0=332, C1=1.477, C2=5.364. Silhouette 0,3708 pada sampel 1.500. DBSCAN memiliki silhouette 0,4131 pada non-noise, tetapi min cluster share 0,29% tidak mencapai syarat 1%; Equal 0,3730 pada ruang balanced, tetapi dipilih balanced karena keseimbangan dimensi bisnis.

### Data dan reproduksibilitas
Data dan centroid direkonstruksi dari arsip hasil preparation kelompok `05_Data_Preparation_C7_C12_Output.zip` (file `clustering/01_Raw_Features.csv`, `master/01_Master_Dataset.csv`, parameter preprocessing). Dibandingkan dengan notebook terbaru: jumlah anggota, silhouette, skor median, dan beberapa contoh kota. Bukan ekspor langsung objek model yang berada di RAM Colab, karena file ipynb tidak menyimpan objek tersebut. Script `scripts/build_model.py` dapat merekonstruksi model dari arsip preparation asli: `pip install -r requirements.txt` lalu `python scripts/build_model.py PATH_ARSIP.zip`. Arsip preparation tidak dibundel, tidak diperlukan untuk menjalankan web. Model JSON menyimpan median, IQR, bobot dan centroid; cities.json menyimpan fitur dan hasil tiap kota; cities.csv adalah salinan yang dapat diperiksa. `node scripts/test_model.js` memeriksa inferensi pada seluruh data dan input tidak valid.

### Scope
Hanya Clustering, bukan Classification 2026, Regression, atau shortlist akhir 83 kota. Priority Expansion 332 kota adalah hasil segmentasi, bukan keputusan investasi. Score risk/opportunity merupakan rata-rata percentile fitur pada referensi 2025; simulasi input baru hanya memberi cluster serta jarak centroid, tidak menghitung skor relatif baru. Nilai crime rate per 100.000 penduduk FBI. Census Population dan annual growth 2024–2025; ACS income merupakan profil 2020–2024. Geographic boundary dan reporting coverage belum terverifikasi. Data tidak mengandung data penjualan, sewa, kompetitor, dan profitabilitas. Dashboard menggunakan data agregat kota; pastikan hak redistribusi data sebelum publikasi.

Sumber data penelitian: FBI Crime Table 8 / Crime Data Explorer (https://cde.ucr.cjis.gov/), U.S. Census Population Estimates (https://www.census.gov/programs-surveys/popest.html), ACS DP03/DP05 (https://data.census.gov/). Model dan data bersumber dari hasil penelitian Kelompok 7.
