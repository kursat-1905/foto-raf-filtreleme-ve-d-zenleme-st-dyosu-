# Fotoğraf Filtre ve Düzenleme Stüdyosu

Python, OpenCV ve Streamlit ile geliştirilmiş temel fotoğraf düzenleme uygulaması.

## Özellikler
- Fotoğraf yükleme (JPG/PNG)
- Parlaklık ve kontrast ayarı
- Gri tonlama
- Gauss bulanıklaştırma ve medyan filtre
- Canny kenar bulma
- Keskinleştirme
- 90°, 180° ve 270° döndürme
- Düzenlenmiş fotoğrafı PNG olarak indirme

## Kurulum
Python 3.10 veya üstü önerilir.

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Kullanılan yöntemler
- `cv2.convertScaleAbs`: Parlaklık ve kontrast düzenleme
- `cv2.cvtColor`: RGB/BGR ve gri renk uzayı dönüşümü
- `cv2.GaussianBlur`: Gauss bulanıklaştırma
- `cv2.medianBlur`: Medyan filtre ile gürültü azaltma
- `cv2.Canny`: Kenar tespiti
- `cv2.filter2D`: Keskinleştirme filtresi
- `cv2.rotate`: Görüntü döndürme

## Proje
Ders: Görüntü İşleme Teknikleri  
Proje konusu: 1. Fotoğraf Filtre ve Düzenleme Stüdyosu  
Arayüz: Streamlit  
İşleme: OpenCV (CPU üzerinde)

Not: Bu depo örnek bir proje iskeletidir. Teslim etmeden önce kendi bilgisayarınızda çalıştırıp ekran görüntüsü ve demo kaydı ekleyin.
