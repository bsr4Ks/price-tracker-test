import time
from bs4 import BeautifulSoup

def main():
    filename = "test.html"
    tracker(filename=filename)
... 

def read_html(filename="test.html"):
    with open(filename, "r", encoding="utf-8") as fl:
        ct = fl.read()
    return BeautifulSoup(ct, "html.parser")
...

def find_by_id(soup, id):
    return soup.find(id=id).text
...

def tracker(filename):
    prv_price = None
    while True:
        try:
            soup = read_html(filename)
            price = find_by_id(soup, "fiyat")
            product = find_by_id(soup, "urun_adi")
            checker(product, price, price if prv_price == None else prv_price)
            prv_price = price
            print("-" * 30) # Görsel ayırıcı
            time.sleep(10) # 10 saniye bekle ve tekrar başa dön
        except KeyboardInterrupt:
            print("\nSistem kullanıcı tarafından durduruldu.")
            break
        except Exception as e:
            print(f"Bir hata oluştu: {e}")
            time.sleep(5)   # Hata olursa 5 saniye bekle ve tekrar dene    
...

def checker(product, price, previous=80000):
    print(f"{product} şu anki fiyatı: {price} TL")
    if int(price) < int(previous):
        print("MÜJDE! Fiyat düştü, bildirim gönderiliyor...")
...    


main()