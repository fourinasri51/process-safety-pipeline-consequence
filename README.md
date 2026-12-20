# Pipeline Gas Leakage: Dispersion and Consequence Modeling

## Deskripsi Proyek

Proyek ini mengembangkan model komputasi berbasis **first principles** untuk analisis awal konsekuensi kebocoran gas alam pada sistem perpipaan. Model mengintegrasikan estimasi laju pelepasan gas, dispersi atmosfer, radiasi termal jet fire, serta estimasi konsekuensi ledakan.

Proyek disusun sebagai bagian dari pemodelan komputasi bidang **Process Safety**. Implementasi menggunakan Python dan Jupyter Notebook agar dapat direproduksi melalui Google Colab maupun lingkungan Python lokal.

## Tujuan

1. Mengestimasi laju kebocoran gas melalui bukaan pada pipa bertekanan.
2. Memperkirakan konsentrasi gas pada sumbu plume menggunakan pendekatan Gaussian plume.
3. Mengestimasi fluks radiasi termal jet fire menggunakan pendekatan point-source.
4. Menghitung massa TNT ekuivalen dan menyediakan estimasi tekanan lebih ledakan ilustratif untuk analisis sensitivitas.
5. Menyajikan hasil perhitungan dalam tabel dan visualisasi untuk mendukung interpretasi konsekuensi.

## Ruang Lingkup dan Metodologi

| Modul | Metode | Keluaran utama |
|---|---|---|
| Gas discharge | Aliran gas kompresibel melalui orifice, kondisi choked dan unchoked | Laju pelepasan massa (kg/s) |
| Gas dispersion | Gaussian plume dengan parameter dispersi Pasquill–Gifford | Konsentrasi centerline (kg/m³) |
| Jet fire | Point-source radiation model | Radiasi termal (W/m²) |
| Explosion | TNT equivalent dan scaled distance Hopkinson–Cranz | Massa TNT ekuivalen (kg) dan scaled distance |
| TNO Multi-Energy illustration | Korelasi pedagogis untuk menunjukkan sensitivitas strength index dan scaled distance | Estimasi tekanan lebih ilustratif (Pa) |

### Asumsi dan batasan model

Model ditujukan untuk pembelajaran dan screening konsekuensi awal. Hasilnya bukan pengganti perangkat lunak analisis konsekuensi tervalidasi atau satu-satunya dasar pengambilan keputusan keselamatan.

- **Discharge:** gas dianggap ideal; kondisi hulu diperlakukan sebagai reservoir stagnasi; aliran diasumsikan isentropik; koefisien discharge konstan. Model belum mencakup blowdown dinamis, pressure loss sepanjang pipa, aliran dua-fasa, maupun perubahan ukuran bukaan.
- **Dispersion:** Gaussian plume mengasumsikan pelepasan tunak (steady-state), plume netral, dan kondisi atmosfer yang direpresentasikan oleh kelas stabilitas Pasquill–Gifford. Model tidak menangani dense-gas gravity spreading, reaksi kimia, deposisi, topografi kompleks, atau pengaruh bangunan secara eksplisit.
- **Jet fire:** model point-source merupakan pendekatan screening dan tidak merepresentasikan geometri nyala, flame tilt, flame impingement, maupun distribusi radiasi terperinci.
- **Explosion:** efisiensi ledakan untuk perhitungan TNT equivalent merupakan parameter asumsi skenario.
- **TNO Multi-Energy:** fungsi tekanan lebih dalam kode merupakan **korelasi pedagogis ilustratif, bukan implementasi kurva TNO Multi-Energy resmi**. Nilainya tidak boleh ditafsirkan sebagai prediksi tervalidasi. Analisis formal memerlukan kurva/diagram TNO yang sesuai dan pemilihan strength berdasarkan congestion, confinement, serta reaktivitas.

## Struktur Repositori

```text
process-safety-pipeline-consequence/
├── README.md
├── requirements.txt
├── data/
│   └── sample_scenarios.csv
├── src/
│   ├── __init__.py
│   ├── discharge.py
│   ├── dispersion.py
│   └── consequence.py
└── notebooks/
    └── 01_pipeline_leak_consequence.ipynb
```

## Lingkungan dan Dependensi

Python 3.10 atau lebih baru direkomendasikan. Dependensi utama:
- NumPy
- pandas
- Matplotlib
- SciPy

Daftar dependensi tersedia pada `requirements.txt`.

## Menjalankan Proyek

### Google Colab

Buka notebook melalui tautan berikut:

[01_pipeline_leak_consequence.ipynb – Google Colab](https://colab.research.google.com/github/fourinasri51/process-safety-pipeline-consequence/blob/main/notebooks/01_pipeline_leak_consequence.ipynb)

Notebook mendeteksi direktori proyek yang tersedia. Jika direktori repositori belum tersedia pada runtime Colab, notebook akan mengambil repositori publik ini melalui Git. Jalankan seluruh sel secara berurutan menggunakan **Runtime → Run all**.

### Lingkungan Python lokal

```bash
git clone https://github.com/fourinasri51/process-safety-pipeline-consequence.git
cd process-safety-pipeline-consequence
pip install -r requirements.txt
```

Buka notebook menggunakan Jupyter Notebook atau JupyterLab, kemudian jalankan seluruh sel dari awal hingga akhir.

## Data Skenario

Berkas `data/sample_scenarios.csv` berisi tiga skenario input ilustratif. Parameter meliputi properti gas, tekanan, temperatur, diameter kebocoran, kondisi angin dan atmosfer, parameter pembakaran, serta parameter ledakan.

Data merupakan **data contoh untuk demonstrasi komputasi**, bukan data fasilitas industri aktual.

## Keluaran

Notebook menghasilkan:
- tabel ringkasan laju pelepasan, konsentrasi, radiasi termal, dan parameter ledakan;
- klasifikasi screening radiasi termal berdasarkan ambang indikatif yang dicantumkan di notebook;
- grafik perbandingan antar-skenario;
- profil konsentrasi centerline terhadap jarak;
- berkas hasil perhitungan `results/scenario_results.csv`.

## Referensi

1. Crowl, D. A., & Louvar, J. F. *Chemical Process Safety: Fundamentals with Applications*. Pearson.
2. Mannan, S. (Ed.). *Lees' Loss Prevention in the Process Industries*. Elsevier.
3. Center for Chemical Process Safety (CCPS). *Guidelines for Consequence Analysis of Chemical Releases*. AIChE.
4. van den Bosch, C. J. H., & Weterings, R. A. P. M. (Eds.). *Methods for the Calculation of Physical Effects (Yellow Book)*, CPR 14E.
5. Dokumentasi resmi [NumPy](https://numpy.org/doc/), [pandas](https://pandas.pydata.org/docs/), dan [Matplotlib](https://matplotlib.org/stable/contents.html).

Referensi tersebut merupakan rujukan awal untuk konsep dan metode. Persamaan, korelasi, serta parameter yang digunakan pada implementasi perlu ditelusuri dan diverifikasi lebih lanjut sebelum digunakan untuk studi rekayasa formal.

## Catatan Penggunaan

Seluruh hasil perlu ditinjau berdasarkan asumsi, satuan, rentang validitas, dan keterbatasan masing-masing model. Validasi independen terhadap literatur, data eksperimen, atau perangkat lunak konsekuensi tervalidasi diperlukan sebelum penerapan di luar konteks pembelajaran.
