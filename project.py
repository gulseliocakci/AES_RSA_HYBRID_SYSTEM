from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import os

# ================== SABİT VERİLER ==================

PRODUCTS = {
    1: ("Laptop", "25000 TL"),
    2: ("Telefon", "18000 TL"),
    3: ("Kulaklık", "2500 TL")
}

# ================== KULLANICI ==================

def load_users():
    users = {}
    if os.path.exists("users.txt"):
        with open("users.txt", "r") as f:
            for line in f:
                u, p = line.strip().split(",")
                users[u] = p
    return users

def create_user_keys(username):
    os.makedirs("users", exist_ok=True)
    key = RSA.generate(2048)

    with open(f"users/{username}_private.pem", "wb") as f:
        f.write(key.export_key())

    with open(f"users/{username}_public.pem", "wb") as f:
        f.write(key.publickey().export_key())

def load_user_keys(username):
    with open(f"users/{username}_private.pem", "rb") as f:
        private_key = RSA.import_key(f.read())

    with open(f"users/{username}_public.pem", "rb") as f:
        public_key = RSA.import_key(f.read())

    return public_key, private_key

def register():
    users = load_users()
    print("\n=== Kayıt Ol ===")
    username = input("Kullanıcı adı: ")

    if username in users:
        print("❌ Kullanıcı zaten var")
        return

    password = input("Şifre: ")
    create_user_keys(username)

    with open("users.txt", "a") as f:
        f.write(f"{username},{password}\n")

    print("✅ Kayıt başarılı")

def login():
    users = load_users()
    print("\n=== Giriş Yap ===")
    username = input("Kullanıcı adı: ")
    password = input("Şifre: ")

    if username in users and users[username] == password:
        print("✅ Giriş başarılı")
        return username
    else:
        print("❌ Hatalı giriş")
        return None

# ================== HİBRİT ŞİFRELEME ==================

def hybrid_encrypt(price, public_key):
    aes_key = get_random_bytes(32)
    iv = get_random_bytes(16)

    cipher_aes = AES.new(aes_key, AES.MODE_CBC, iv)
    enc_price = cipher_aes.encrypt(pad(price.encode(), AES.block_size))

    cipher_rsa = PKCS1_OAEP.new(public_key)
    enc_aes_key = cipher_rsa.encrypt(aes_key)

    return enc_price, enc_aes_key, iv

def hybrid_decrypt(enc_price, enc_aes_key, iv, private_key):
    cipher_rsa = PKCS1_OAEP.new(private_key)
    aes_key = cipher_rsa.decrypt(enc_aes_key)

    cipher_aes = AES.new(aes_key, AES.MODE_CBC, iv)
    price = unpad(cipher_aes.decrypt(enc_price), AES.block_size)

    return price.decode()

# ================== SİPARİŞ ==================

def save_order(username, product, enc_price, enc_key, iv):
    with open("orders.txt", "a") as f:
        f.write(
            f"{username},{product},"
            f"{enc_price.hex()},"
            f"{enc_key.hex()},"
            f"{iv.hex()}\n"
        )

def buy_product(username, public_key):
    print("\n=== Ürünler ===")
    for i, (name, _) in PRODUCTS.items():
        print(f"{i}) {name}")

    choice = int(input("Ürün seçin: "))
    product, price = PRODUCTS[choice]

    enc_price, enc_key, iv = hybrid_encrypt(price, public_key)
    save_order(username, product, enc_price, enc_key, iv)

    print(f"✅ {product} satın alındı (fiyat şifreli)")

def load_user_orders(username):
    orders = []
    if not os.path.exists("orders.txt"):
        return orders

    with open("orders.txt", "r") as f:
        for line in f:
            u, product, ep, ek, iv = line.strip().split(",")
            if u == username:
                orders.append((
                    product,
                    bytes.fromhex(ep),
                    bytes.fromhex(ek),
                    bytes.fromhex(iv)
                ))
    return orders

def view_my_products(username, private_key):
    orders = load_user_orders(username)
    if not orders:
        print("❌ Hiç ürün yok")
        return

    print("\n=== Aldığım Ürünler ===")
    for i, (product, _, _, _) in enumerate(orders, 1):
        print(f"{i}) {product}")

    choice = int(input("Fiyatını görmek istediğiniz ürün: ")) - 1
    product, ep, ek, iv = orders[choice]

    price = hybrid_decrypt(ep, ek, iv, private_key)
    print(f"💰 {product} fiyatı: {price}")

# ================== ANA AKIŞ ==================

def main():
    try:
        while True:
            print("\n1) Kayıt Ol\n2) Giriş Yap\n0) Çıkış")
            secim = input("Seçim: ")

            if secim == "1":
                register()

            elif secim == "2":
                user = login()
                if not user:
                    continue

                public_key, private_key = load_user_keys(user)
                print(f"\n👤 Hoş geldiniz, {user}")

                while True:
                    print("\n1) Ürün Satın Al\n2) Aldığım Ürünler\n3) Çıkış Yap")
                    c = input("Seçim: ")

                    if c == "1":
                        buy_product(user, public_key)
                    elif c == "2":
                        view_my_products(user, private_key)
                    elif c == "3":
                        print("🔒 Çıkış yapıldı")
                        break

            elif secim == "0":
                print("👋 Program kapatıldı")
                break

    except KeyboardInterrupt:
        print("\n🛑 Ctrl+C ile güvenli çıkış")

if __name__ == "__main__":
    main()
