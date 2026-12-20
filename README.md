# Pipeline Gas Leak – Process Safety Consequence Screening

Model komputasi berbasis first principles untuk studi akademik:
1. Gas discharge melalui orifice.
2. Dispersi atmosfer menggunakan Gaussian plume.
3. Radiasi termal jet fire dengan pendekatan point-source.
4. Ledakan menggunakan TNT equivalent dan ilustrasi korelasi TNO Multi-Energy.

## Struktur
```text
.
├── README.md
├── requirements.txt
├── data/sample_scenarios.csv
├── src/
│   ├── __init__.py
│   ├── discharge.py
│   ├── dispersion.py
│   └── consequence.py
└── notebooks/01_pipeline_leak_consequence.ipynb
```

## Menjalankan di Google Colab
1. Upload/push repository ini ke GitHub Public.
2. Buka notebook `notebooks/01_pipeline_leak_consequence.ipynb` di Google Colab.
3. Ganti `REPO_URL` pada sel pertama dengan URL repository publik.
4. Pilih **Runtime → Run all**.

Jika notebook dijalankan dari root repository secara lokal, modul dan CSV akan ditemukan otomatis. Tidak diperlukan upload file manual di tengah pipeline.

## Instalasi lokal
```bash
pip install -r requirements.txt
jupyter notebook
```

## Model dan batasan
- Discharge: gas ideal, reservoir stagnasi, aliran isentropik, koefisien discharge konstan.
- Dispersion: Gaussian plume steady-state untuk gas netral; bukan dense-gas model.
- Jet fire: point-source screening, bukan model flame geometry terperinci.
- TNT: efisiensi ledakan merupakan asumsi skenario.
- TNO: fungsi yang disertakan adalah korelasi pedagogis sederhana, **bukan kurva/implementasi TNO Multi-Energy resmi**. Jangan gunakan hasil ini untuk desain, penentuan zona aman, atau keputusan operasional.

Semua hasil perlu validasi independen terhadap literatur, data eksperimen, atau perangkat lunak konsekuensi tervalidasi sebelum penggunaan engineering.

## Referensi awal
- Crowl, D. A. & Louvar, J. F., *Chemical Process Safety: Fundamentals with Applications*.
- Lees, F. P., *Lees' Loss Prevention in the Process Industries*.
- CCPS, *Guidelines for Consequence Analysis of Chemical Releases*.
- van den Bosch, C. J. H. & Weterings, R. A. P. M. (eds.), *Methods for the Calculation of Physical Effects (Yellow Book)*, CPR 14E.
- NOAA / ALOHA technical documentation for consequence-model context.
- Dokumentasi NumPy, pandas, Matplotlib, dan SciPy.

## Lisensi
Tambahkan lisensi yang sesuai sebelum distribusi publik.
