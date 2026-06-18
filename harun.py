dogum_yili=int(input("doğum yılın nedir?"))
yaş=2026-dogum_yili
if yaş>18:
    print(f"yaşın {yaş}. dükkana girebilirsin")
else:
    print(f"yaşın daha {yaş}. dükkana giremezsin kaybol buradan")
altin_fiyat = 6000.5
gumus_fiyat = 31.5

butce=float(input("yatırım yapmak istediğin toplam bütçe nedir?"))
secim=input("Hangi varlığa yatırım yapmak istersiniz? (altin/gumus yazın.)")
if secim=="altin":
    gram=butce/altin_fiyat
    print(f"paranızla tam {gram} Gram ALTIN alabilirsiniz.")
elif secim=="gumus":
    gram=butce/gumus_fiyat
    print(f"paranızla tam {gram} gram GÜMÜŞ alabilirsiniz.")
else:
    print("LÜTFEN GEÇERLİ BİR VARLIK GİRİNİZ.")