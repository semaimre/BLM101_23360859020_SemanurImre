# 4 Bit Binary Toplayıcı

Bu projede Python ile iki tane 4 bitlik ikilik sayıyı toplayan bir program yazdım. Toplamayı Python'un `+` operatörüyle doğrudan yapmak yerine, mantık devreleri dersindeki gibi kapılardan başlayıp adım adım kurdum:

**Mantık kapıları → Half Adder → Full Adder → 4 Bit Toplayıcı**

## Nasıl Çalıştırılır?

Bilgisayarda Python 3 olması yeterli, ek bir kütüphane gerekmiyor.

```bash
python main.py
```

Program sırayla iki sayı ister. Sonucu yazdıktan sonra tekrar başa döner. Çıkmak için `Ctrl + C` yapmak gerekiyor.

![Programın çalıştırılması](gorseller/01_calistirma.png)

## 1. Mantık Kapıları

En temelde dört tane kapı fonksiyonu var. Hepsi sonucu 0 veya 1 olarak döndürüyor.

| a | b | AND | OR | XOR |
|---|---|-----|----|-----|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

`not_gate` ise girdiyi tersine çeviriyor (0 ise 1, 1 ise 0). Toplayıcıda kullanmadım ama temel kapılardan biri olduğu için ekledim.

![Mantık kapıları kodu](gorseller/02_mantik_kapilari.png)

## 2. Half Adder (Yarım Toplayıcı)

İki biti toplar ve iki şey döndürür:

- **Toplam:** `a XOR b`
- **Elde (carry):** `a AND b`

Mesela 1 + 1 işleminde toplam 0, elde 1 olur (ikilikte `10`). Half adder'ın eksiği, önceki basamaktan gelen eldeyi hesaba katamaması.

![Half adder kodu](gorseller/03_half_adder.png)

## 3. Full Adder (Tam Toplayıcı)

Bu sefer üç bit toplanıyor: `a`, `b` ve önceki basamaktan gelen elde `c`. İki half adder ve bir OR kapısıyla yapılıyor:

1. Önce `a` ile `b` toplanır.
2. Çıkan toplam, `c` ile toplanır.
3. Bu iki işlemin herhangi birinden elde çıktıysa sonuç eldesi 1 olur (OR).

![Full adder kodu](gorseller/04_full_adder.png)

## 4. Girdi Kontrolü

`binary_girdi` fonksiyonu baştaki ve sondaki boşlukları siliyor, sonra girilen değerin tam 4 karakter olup olmadığına ve sadece 0 ile 1 içerip içermediğine bakıyor. Uygunsa `"1011"` yazısını `[1, 0, 1, 1]` listesine çeviriyor. Uygun değilse uyarı verip sayıları baştan istiyor.

![Hatalı girdi örneği](gorseller/05_hatali_girdi.png)

## 5. 4 Bit Toplama

`dort_bit_toplayici` fonksiyonu full adder'ı dört kere kullanıyor. Elle toplama yaptığımız gibi **sağdan sola** gidiyor (`i = 3, 2, 1, 0`). Her basamakta çıkan elde bir sonrakine aktarılıyor. Buna "ripple carry adder" deniyor.

Ekrandaki "Basamak 0" en sağdaki bit oluyor.

## Örnek

`1011` (11) + `0110` (6) işlemi:

| Basamak | a | b | cin | toplam | elde |
|---------|---|---|-----|--------|------|
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 1 | 0 | 1 |
| 3 | 1 | 0 | 1 | 0 | 1 |

4 bitlik sonuç `0001`, nihai elde `1`. İkisini birleştirince `10001` yani 17 oluyor.

4 bit en fazla 15'i (`1111`) gösterebildiği için sonuç bundan büyük çıkınca taşma oluyor ve son elde 5. bit olarak yazılıyor.

![Örnek çıktı](gorseller/06_ornek_cikti.png)
