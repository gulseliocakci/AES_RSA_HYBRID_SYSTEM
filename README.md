🔐 Hibrit Şifreleme Tabanlı Ürün Satın Alma Sistemi
📌 Proje Amacı

Bu projede, simetrik (AES) ve asimetrik (RSA) şifreleme algoritmaları birlikte kullanılarak güvenli bir ürün satın alma sistemi geliştirilmiştir.
Amaç, gerçek hayatta yaygın olarak kullanılan hibrit kriptografi yaklaşımını basit ve anlaşılır bir örnek üzerinden göstermektir.

🧩 Kullanılan Kriptografi Yöntemleri
🔑 AES (Advanced Encryption Standard)

Simetrik şifreleme algoritmasıdır.

Ürün fiyatları AES algoritması kullanılarak şifrelenmektedir.

Büyük veriler için hızlı ve verimlidir.

🔐 RSA (Rivest–Shamir–Adleman)

Asimetrik şifreleme algoritmasıdır.

AES anahtarı RSA algoritması ile şifrelenmektedir.

Her kullanıcıya özel public ve private anahtarlar üretilmektedir.

Bu yapı sayesinde hibrit şifreleme sistemi oluşturulmuştur.

🧠 Sistem Nasıl Çalışır?
1️⃣ Kullanıcı Kaydı

Kullanıcı adı ve şifre alınır.

Her kullanıcı için RSA public/private anahtar çifti üretilir.

Kullanıcı bilgileri users.txt dosyasında saklanır.

RSA anahtarları users/ klasörü altında .pem dosyaları olarak tutulur.

2️⃣ Kullanıcı Girişi

Kullanıcı adı ve şifre doğrulaması yapılır.

Giriş başarılı olursa kullanıcının RSA anahtarları yüklenir.

3️⃣ Ürün Satın Alma

Kullanıcı ürün seçimi yapar.

Ürün fiyatı:

Rastgele oluşturulan bir AES anahtarı ile şifrelenir.

AES anahtarı, kullanıcının RSA public anahtarı ile şifrelenir.

Şifreli fiyat ve şifreli AES anahtarı orders.txt dosyasına kaydedilir.

Dosyada açık (düz) fiyat bilgisi bulunmaz.

4️⃣ Satın Alınan Ürünleri Görüntüleme

Kullanıcı yalnızca kendi satın aldığı ürünleri görüntüleyebilir.

Fiyatı görmek istediğinde:

RSA private anahtarı ile AES anahtarı çözülür.

AES anahtarı kullanılarak ürün fiyatı çözülür ve ekrana yazdırılır.

5️⃣ Güvenlik Yaklaşımı

Fiyat bilgileri yalnızca şifreli olarak saklanır.

AES anahtarı RSA ile korunduğu için sadece ilgili kullanıcı fiyatı görüntüleyebilir.

Farklı bir kullanıcı, dosyalara erişse bile private anahtarı olmadığı için veriyi çözemez.

📂 Dosya Yapısı
project.py
users.txt
orders.txt
users/
 ├─ kullanici_adi_private.pem
 └─ kullanici_adi_public.pem

🧪 Kullanılan Kütüphaneler

Python

pycryptodome

AES

RSA

PKCS1_OAEP

🏁 Sonuç

Bu projede, AES ve RSA algoritmaları kullanılarak hibrit bir şifreleme sistemi başarıyla uygulanmıştır.
Veriler güvenli şekilde saklanmakta ve yalnızca yetkili kullanıcılar tarafından çözülebilmektedir.