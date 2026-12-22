while True:
    try:
        sayi1 = float(input("birinci sayıyı giriniz:"))
        sayi2 = float(input("ikinci sayıyı giriniz:"))
    except ValueError:
        print("adam gibi sayı gir lan")
        continue 

    islem = input("yapmak istediğiniz ilemi girin (+,-,*,/):")
    if islem == "+":
        print(sayi1 + sayi2)
    elif islem == "-":
        print(sayi1 - sayi2)
    elif islem =="*":
        print(sayi1 * sayi2)
    elif islem == "/":
        if sayi2 !=0:
            print(sayi1 / sayi2)
        else:
            print("sıfıra bölme yapılamaz")
    else:
        print("lütfen geçerli bir işlem giriniz")
    while True:
        reislem = input("tekrar işlem yapmak ister misiniz:").lower()
        if reislem == "evet":
            print("yeni soru")
            break
        elif reislem in["hayır" , "hayir"]:
            print("sistem kapatlıyor")
            quit()
        else:
            print("lütfen evet yada hayır şeklinde cevap veriniz")
            
        
                     
