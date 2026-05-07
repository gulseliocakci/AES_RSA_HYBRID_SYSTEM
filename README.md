# aes-rsa-secure-store

> 🇹🇷 Türkçe açıklama aşağıda bulunmaktadır.

---

## 🇬🇧 English

### 🔐 Hybrid Encryption-Based Secure Purchase System

### 📌 About the Project

A Python application that demonstrates **hybrid cryptography** in a real-world scenario — a secure product purchase system. Product prices are encrypted using **AES** (symmetric), and the AES key itself is protected using **RSA** (asymmetric). Each user has their own RSA key pair, ensuring that only the rightful owner can decrypt their purchase data.

### ✨ Features

- 👤 **User Registration & Login** — Credential-based authentication with per-user RSA key pair generation
- 🔑 **RSA Key Management** — 2048-bit RSA public/private key pairs stored as `.pem` files
- 🛒 **Secure Purchase** — Product prices encrypted with AES before being saved to disk
- 🔒 **Hybrid Encryption** — AES key is further encrypted with the user's RSA public key
- 👁️ **Price Decryption** — Only the owner can decrypt and view their product prices using their RSA private key

### 🧩 Cryptography Methods

**🔑 AES (Advanced Encryption Standard)**
- Symmetric encryption algorithm
- Used to encrypt product prices — fast and efficient for data encryption
- CBC mode with random IV and PKCS7 padding

**🔐 RSA (Rivest–Shamir–Adleman)**
- Asymmetric encryption algorithm
- Used to encrypt the AES key — ensures only the user with the private key can decrypt
- 2048-bit key size with PKCS1_OAEP padding

### 🧠 How It Works

```
[Registration]
User registers → RSA key pair generated → keys saved as .pem files

[Purchase]
User selects product
        ↓
Random AES key generated → encrypts product price (CBC mode)
        ↓
AES key encrypted with user's RSA public key
        ↓
Encrypted price + encrypted AES key + IV saved to orders.txt

[View Price]
User requests price
        ↓
RSA private key decrypts AES key
        ↓
AES key decrypts product price → displayed to user
```

### 📂 File Structure

```
aes-rsa-secure-store/
├── project.py                      # Main application
├── users.txt                       # Registered users (username, password)
├── orders.txt                      # Encrypted purchase records
└── users/
    ├── username_private.pem        # RSA private key (per user)
    └── username_public.pem         # RSA public key (per user)
```

### 🛠️ Installation & Usage

**Prerequisites**
```bash
pip install pycryptodome
```

**Run**
```bash
python project.py
```

**Flow**
```
1) Register    → creates RSA key pair
2) Login       → loads your RSA keys
3) Buy product → price encrypted & saved
4) View orders → price decrypted with your private key
```

### 🔬 Libraries Used

| Library | Purpose |
|---|---|
| `pycryptodome` | Cryptography toolkit |
| `Crypto.Cipher.AES` | AES encryption/decryption |
| `Crypto.PublicKey.RSA` | RSA key generation |
| `Crypto.Cipher.PKCS1_OAEP` | RSA encryption scheme |
| `Crypto.Util.Padding` | PKCS7 padding for AES |

---

## 🇹🇷 Türkçe

### 🔐 Hibrit Şifreleme Tabanlı Güvenli Satın Alma Sistemi

### 📌 Proje Hakkında

Gerçek dünya senaryosunda **hibrit kriptografiyi** gösteren bir Python uygulaması. Ürün fiyatları **AES** (simetrik) ile şifrelenirken, AES anahtarı **RSA** (asimetrik) ile korunmaktadır. Her kullanıcının kendine özgü RSA anahtar çifti bulunur; bu sayede yalnızca yetkili kullanıcı kendi satın alma verilerini çözebilir.

### ✨ Özellikler

- 👤 **Kullanıcı Kaydı & Girişi** — Kimlik doğrulama ve kullanıcı başına RSA anahtar çifti üretimi
- 🔑 **RSA Anahtar Yönetimi** — 2048-bit RSA public/private anahtar çiftleri `.pem` dosyaları olarak saklanır
- 🛒 **Güvenli Satın Alma** — Ürün fiyatları diske kaydedilmeden önce AES ile şifrelenir
- 🔒 **Hibrit Şifreleme** — AES anahtarı kullanıcının RSA public anahtarıyla ek olarak şifrelenir
- 👁️ **Fiyat Çözme** — Yalnızca anahtar sahibi RSA private anahtarıyla fiyatı görebilir

### 🧩 Kullanılan Kriptografi Yöntemleri

**🔑 AES (Advanced Encryption Standard)**
- Simetrik şifreleme algoritması
- Ürün fiyatlarını şifrelemek için kullanılır — büyük veri için hızlı ve verimli
- CBC modu, rastgele IV ve PKCS7 padding

**🔐 RSA (Rivest–Shamir–Adleman)**
- Asimetrik şifreleme algoritması
- AES anahtarını şifrelemek için kullanılır
- 2048-bit anahtar boyutu, PKCS1_OAEP padding

### 🧠 Sistem Nasıl Çalışır?

```
[Kayıt]
Kullanıcı kaydolur → RSA anahtar çifti üretilir → .pem dosyaları kaydedilir

[Satın Alma]
Kullanıcı ürün seçer
        ↓
Rastgele AES anahtarı üretilir → ürün fiyatı şifrelenir (CBC modu)
        ↓
AES anahtarı kullanıcının RSA public anahtarıyla şifrelenir
        ↓
Şifreli fiyat + şifreli AES anahtarı + IV → orders.txt'e kaydedilir

[Fiyat Görüntüleme]
Kullanıcı fiyat talep eder
        ↓
RSA private anahtar → AES anahtarını çözer
        ↓
AES anahtarı → ürün fiyatını çözer → kullanıcıya gösterilir
```

### 📂 Dosya Yapısı

```
aes-rsa-secure-store/
├── project.py                      # Ana uygulama
├── users.txt                       # Kayıtlı kullanıcılar (kullanıcı adı, şifre)
├── orders.txt                      # Şifreli satın alma kayıtları
└── users/
    ├── kullanici_adi_private.pem   # RSA private anahtar (kullanıcı başına)
    └── kullanici_adi_public.pem    # RSA public anahtar (kullanıcı başına)
```

### 🛠️ Kurulum & Kullanım

**Gereksinimler**
```bash
pip install pycryptodome
```

**Çalıştırma**
```bash
python project.py
```

**Akış**
```
1) Kayıt Ol    → RSA anahtar çifti oluşturulur
2) Giriş Yap   → RSA anahtarların yüklenir
3) Ürün Al     → fiyat şifrelenip kaydedilir
4) Ürünlerim   → fiyat private anahtarla çözülür
```

### 🔬 Kullanılan Kütüphaneler

| Kütüphane | Kullanım Amacı |
|---|---|
| `pycryptodome` | Kriptografi araç seti |
| `Crypto.Cipher.AES` | AES şifreleme/çözme |
| `Crypto.PublicKey.RSA` | RSA anahtar üretimi |
| `Crypto.Cipher.PKCS1_OAEP` | RSA şifreleme şeması |
| `Crypto.Util.Padding` | AES için PKCS7 padding |

---
