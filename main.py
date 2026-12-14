
def and_gate(a, b): #AND işlemini yapan fonksiyon, a ve b 1 ise 1 döndürür. Diğer tüm durumlarda 0 döndürür.
    return int(bool(a) and bool(b))

def or_gate(a, b): #OR işlemi yapan fonksiyon, girdilerden ikisi de 0 ise 0 döndürür. Diğer durumlarda 1 döndürür.
    return int(bool(a) or bool(b))

def not_gate(a): #Girdinin mantiksal tersini alır (girdi 0 ise 1, 1 ise 0 döndürür)
    return int(not bool(a))

def xor_gate(a, b): #Xor işlemi yapan fonksiyon, girdiler birbirinden farkloysa 1 döndürür. Ayniysa 0 döndürür.
    return int(bool(a) != bool(b))


def half_adder(a,b):          #Half adder fonksiyonu girdi olarak 2 bit alir ve bu girdilerin toplami ile carry (elde) hesaplar. Eldeyi AND , toplami XOR ile hesaplar.
    toplam= xor_gate(a,b)
    carry= and_gate(a,b)
    return toplam, carry

def full_adder(a, b, c):                         #Full adder fonksiyonu girdi olarak 3 bit alir, a ve b girdi, c ise önceki basamaktan gelen carry'i ifade eder. 
    x, carry1 = half_adder(a,b)                  #once a ve b toplanir, bu toplamin sonucu x ve eldesi carry1
    toplam2, carry2 =half_adder(x, c)              #a ve b nin toplamindan elde edilen x ile 3. bit olan c toplanir, bu toplamin sonucu toplam2 ve eldesi carry2
    carry=or_gate(carry1, carry2)                 # yukarida yapilan 2 toplamdan elde edilen carry degerleri OR islemi ile birlestirilir 
    return toplam2,carry                           #toplam2(a , b ve c toplami) ve eldeyi return eder


def binary_girdi(metin):        
    metin= metin.strip()
    if len(metin) != 4 or any (char not in '01' for char in metin):
        raise ValueError(f"4 haneli ikilik sayı girin (örn. 1011), girilen: {metin!r}")
    return [int(char) for char in metin]


def dort_bit_toplayici(a_bitleri, b_bitleri):
    sonuc=[0,0,0,0] #sonucun yazilacagi 4 elemanli liste 
    carry3= 0 # elde degerini tutacak degisken
    print("Adım adım binary toplama: \n")
    print("-" * 40)
    for i in range(3, -1, -1): #dongu sagdan sola doner, range (3,-1,-1) sirasila i=3, 2 ,1 ,0 dondurur
        c_in= carry3 #onceki basamaktan gelen eldeyi al
        sonuc[i], carry = full_adder(a_bitleri[i], b_bitleri[i], c_in) # a ve b sayisinin "i. basamagindaki" bitler ile eldeyi toplayıp, toplam biti sonuc[i] 'e yazar
        carry3 = carry   # elde bir sonraki basamağa aktarılıyor
        basamak = 3 - i  #ekrana en sağdaki basamak 0, sola doğru artacak şekilde basamak numarası veriliyor
        print(f"Basamak {basamak}: a={a_bitleri[i]} b={b_bitleri[i]} cin={c_in} " 
              f"-> toplam={sonuc[i]} elde={carry}")
    print("-" * 40)
    return sonuc, carry3 #4 bitlik sonuc ve son elde


def main():
    while True:
        try:
            a = binary_girdi(input("\nBirinci sayı (4 bit, örn. 1011): "))
            b = binary_girdi(input("İkinci sayı  (4 bit, örn. 0110): "))
        except ValueError as hata:
            print(f"Uyarı: {hata}")
            continue  # hesaplamayı atla, tekrar sayı iste

        sonuc, carry = dort_bit_toplayici(a, b) #sayilarin toplami ve eldeyi hesapla

        sonuc_str = "".join(map(str, sonuc)) #diziden stringe donusturme
        print(f"4 bitlik sonuç      : {sonuc_str}")
        print(f"Nihai elde (taşma)  : {carry}")
        print(f"5 bitlik tam sonuç  : {carry}{sonuc_str}")  #elde ve 4 bitlik sonucu birlestirip 5 bitlik sonucu yazdirma
    

if __name__ == "__main__":
    main()






