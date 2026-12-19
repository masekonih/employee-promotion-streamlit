# Employee Promotion Prediction App

Aplikasi web interaktif berbasis **Streamlit** untuk memprediksi peluang promosi karyawan menggunakan model **Logistic Regression** (`model_logreg.pkl`) dan lima encoder kategori (`label_encoder_department.pkl`, `label_encoder_region.pkl`, `label_encoder_education.pkl`, `label_encoder_gender.pkl`, `label_encoder_recruitment_channel.pkl`).

- **Live App:** `https://masekonih-promotion-app.streamlit.app`
- **Repository:** `https://github.com/masekonih/employee-promotion-streamlit`

## Ringkasan Pemodelan

- **Domain:** Human Capital / HR Analytics (prediksi peluang promosi karyawan)
- **Algoritma:** Logistic Regression (`model_logreg.pkl`)
- **Preprocessing:** Lima `LabelEncoder` terpisah (`department`, `region`, `education`, `gender`, `recruitment_channel`)
- **Pendekatan:** Klasifikasi berbasis profil demografis, masa kerja, pelatihan, penghargaan, dan penilaian tahun sebelumnya

## Isi Repositori

- `app.py` — Aplikasi web Streamlit untuk simulasi kelayakan promosi dan ringkasan profil karyawan.
- `model_logreg.pkl` — Model Logistic Regression terlatih.
- `label_encoder_*.pkl` — Lima file encoder kategori yang dipakai saat inferensi.
- `requirements.txt` — Daftar dependensi paket Python (`streamlit`, `pandas`, `joblib`, `scikit-learn`).

## 1. Tujuan, Cara Menjalankan & Versi Library

### Tujuan
Membantu tim Human Capital melakukan *screening* awal kandidat promosi berdasarkan profil demografis, riwayat pelatihan, masa kerja, penghargaan, dan nilai evaluasi tahun sebelumnya.

### Prasyarat Lingkungan
- **Python:** `3.12.x` (direkomendasikan untuk kompatibilitas Streamlit & scikit-learn)
- **Dependencies (`requirements.txt`):
  - `streamlit`
  - `pandas`
  - `joblib`
  - `scikit-learn`

### Menjalankan Secara Lokal
```bash
git clone [https://github.com/masekonih/employee-promotion-streamlit.git](https://github.com/masekonih/employee-promotion-streamlit.git)
cd employee-promotion-streamlit
pip install -r requirements.txt
streamlit run app.py
```

> Catatan artefak: Pastikan seluruh file `.pkl` (`model_logreg.pkl` dan 5 encoder) berada di direktori yang sama dengan `app.py`

## 2. Data Dictionary

| Kolom / Input | Tipe di UI | Rentang / Kategori | Makna Bisnis |
| :--- | :--- | :--- | :--- |
| `department` | Selectbox | 9 departemen (mis. *Sales & Marketing*, *Operations*, *Technology*, *Analytics*) | Unit kerja karyawan |
| `region` | Selectbox | `region_1` – `region_34` (default `region_7`) | Wilayah/lokasi penempatan |
| `education` | Selectbox | *Bachelor's*, *Master's & above*, *Below Secondary* | Jenjang pendidikan |
| `gender` | Radio | `m` (*Male*), `f` (*Female*) | Jenis kelamin |
| `recruitment_channel` | Selectbox | `sourcing`, `referred`, `other` | Kanal rekrutmen |
| `no_of_trainings` | Slider | `1` – `10` | Jumlah pelatihan yang diikuti |
| `age` | Slider | `18` – `60` tahun | Usia karyawan |
| `previous_year_rating` | Slider | `1.0` – `5.0` | Penilaian kinerja tahun lalu |
| `length_of_service` | Slider | `1` – `40` tahun | Masa kerja |
| `awards_won` | Toggle | `0` / `1` (*No* / *Yes*) | Status peraih penghargaan |
| `avg_training_score` | Slider | `0` – `100` | Rata-rata skor pelatihan |

- **Output Model:** Kelas prediksi promosi (`1` = diprediksi promosi, `0` = belum diprediksi promosi) beserta probabilitas promosi (`predict_proba[:, 1]`)

## 3. Asumsi dan Keterbatasan

- **Bukan keputusan HR final:** Output model berfungsi sebagai pendukung keputusan awal, bukan pengganti *calibration meeting*, penilaian kompetensi perilaku, atau kebijakan kuota organisasi.
- **Ketergantungan pada artefak encoder:** Setiap kategori input harus sesuai dengan kelas yang dikenal oleh masing-masing `LabelEncoder` saat pelatihan; kategori baru yang tidak terlihat dapat memicu *error* saat `transform`
- **Linearitas Logistic Regression:** Hubungan non-linear atau interaksi kompleks antar fitur HR mungkin kurang tertangkap dibanding model *tree-based* / *ensemble*.
- **Kebersihan teks UI:** Pada `app.py`, ada beberapa detail kecil yang bisa dirapikan di pembaruan berikutnya (mis. `format_func` `region` yang memakai `replace("", "")` alih-alih `"_"`, serta label ringkasan `Ago`)

## 4. Hasil Evaluasi Model dan Cara Membacanya

- **Cara membaca probabilitas:** Gunakan nilai *Promotion Probability* bersama status `0/1` untuk memprioritaskan kandidat yang berada di area *borderline*
- **Metrik validasi notebook:** Cantumkan angka aktual dari *notebook* pelatihan (seperti *ROC-AUC*, *Precision/Recall* kelas promosi, dan *Confusion Matrix*) agar pembaca memahami *trade-off* antara *false positive* (promosi kurang tepat) dan *false negative* (talenta potensial terlewat).

## 5. Langkah Berikutnya Setelah Hand Over

1. **Konsolidasi pipeline:** Satukan *preprocessing* + *encoder* + model ke dalam satu *scikit-learn Pipeline* atau *ColumnTransformer* agar risiko *mismatch* artefak menurun.
2. **Pin versi di `requirements.txt`:** Cantumkan versi spesifik paket utama (terutama `scikit-learn`) untuk reproduktibilitas jangka panjang.
3. **Evaluasi & fair-HR audit:** Uji model alternatif (Random Forest, Gradient Boosting) dan tinjau potensi bias demografis sebelum dipakai pada proses HR nyata.
