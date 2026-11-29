# Adım 3 — Veri setini edinme ve keşifsel analiz

Tarih: 27 Kasım 2026. Bu adımda algoritma çalıştırılmadı. Test ve ayarlama bölmesi Adım 2’de kilitlenmiş haliyle duruyor. Betimleme sonucunda örnek listesinden eleme yapılmadı.

## 1. Kaynak, sürüm, lisans, atıf

İndirme adresi, konu kartındaki depodur: https://github.com/mastqe/tsplib

Yerel kopya `data/tsplib-mirror` altındadır.

| Alan | Değer |
| --- | --- |
| İndirme tarihi | 27 Kasım 2026 |
| Dal | master |
| Commit | `775541365dc3f7f3cd6faa8d0e206036d2c45e0e` |
| Commit tarihi | 12 Nisan 2017, ileti: `fix dsj1000 solution` |
| Depo lisansı | Yok. GitHub lisans alanı boş, depoda `LICENSE` dosyası yok |
| Kapsam | Yalnız simetrik TSP. README böyle yazıyor |

README, dosyaların Heidelberg TSPLIB95 arşivinden geldiğini söyler ve şu atfı verir: Reinelt, G. (1991). TSPLIB—A traveling salesman problem library. *ORSA Journal on Computing*, 3(4), 376–384. DOI: 10.1287/ijoc.3.4.376.

Resmi tarif (TSPLIB 95, `tsp95.pdf`) kütüphaneyi örnek problem derlemesi olarak anlatır. Bu oturumda açılan tarifte “kamu malı” ya da ayrı bir izin cümlesi yoktur. Bu yüzden lisans uydurulmadı. Bildiride atıf Reinelt (1991) olacak. Depo bir aynadır; asıl kaynak Heidelberg TSPLIB95’tir.

Okuma aracı: Python 3.12.9, sanal ortamda `tsplib95` 0.7.1, NumPy 2.5.5, Matplotlib 3.11.2. Sürümler `requirements.txt` içindedir. Betik: `scripts/eda_adim3.py`. Çıktılar: `eda/tablo_ornekler.csv` ve üç şekil.

## 2. Bölme, analizden önce duruyor

On test ve beş ayarlama örneği Adım 2’de seçildi. Bu adımda yeni örnek eklenmedi, örnek çıkarılmadı, düğme ayarı yapılmadı.

Mesafe, dosyadaki `EDGE_WEIGHT_TYPE` ile hesaplanır. Ortak bir ölçek uydurulmaz. Ayarlama örneklerinden öğrenilip teste taşınan bir dönüşüm yoktur. Kenar istatistikleri yalnızca betimlemedir. Ayarlama, ön kayıtlı ızgarayla ve yalnız ayarlama örneklerinde yapılacaktır. Bu tablo o seçime girdi olmayacaktır.

`tsp225` ile `ts225` ayrı problemlerdir. Kilitli olan `tsp225` (optimum 3916). `ts225` (126643) kullanılmadı.

## 3. Ne var, ne eksik?

On beş dosyanın hepsi yerinde. Hepsi `TYPE : TSP`. Eksik düğüm kimliği yok. Okunan düğüm sayısı `DIMENSION` ile aynı.

Mesafe tipi: 14 örnek `EUC_2D`, bir örnek `ATT`. ATT olan tek örnek ayarlama kümesindeki `att532`. Test kümesinin tamamı `EUC_2D`.

Her örnekte 400 rastgele kenar, `tsplib95` sonucuyla karşılaştırıldı. Uyuşmazlık 0. Aynı 400 kenarın ters yönü de aynı uzunlukta. Simetri bu örneklemde bozulmuyor.

Ön kayıtlı optimumların 15’i de depodaki `solutions` dosyasıyla aynı.

| Örnek | Rol | Katman | Düğüm | Mesafe | Optimum |
| --- | --- | ---: | --- | ---: | ---: |
| eil51 | test | küçük | 51 | EUC_2D | 426 |
| berlin52 | test | küçük | 52 | EUC_2D | 7542 |
| st70 | test | küçük | 70 | EUC_2D | 675 |
| eil76 | ayarlama | küçük | 76 | EUC_2D | 538 |
| kroA100 | test | küçük | 100 | EUC_2D | 21282 |
| kroB100 | ayarlama | küçük | 100 | EUC_2D | 22141 |
| lin105 | ayarlama | orta | 105 | EUC_2D | 14379 |
| ch150 | test | orta | 150 | EUC_2D | 6528 |
| pr152 | ayarlama | orta | 152 | EUC_2D | 73682 |
| tsp225 | test | orta | 225 | EUC_2D | 3916 |
| a280 | test | orta | 280 | EUC_2D | 2579 |
| pcb442 | test | orta | 442 | EUC_2D | 50778 |
| att532 | ayarlama | büyük | 532 | ATT | 27686 |
| rat783 | test | büyük | 783 | EUC_2D | 8806 |
| pr1002 | test | büyük | 1002 | EUC_2D | 259045 |

Katman sayıları, testte 4 küçük, 4 orta, 2 büyük. Ayarlamada 2 küçük, 2 orta, 1 büyük. Büyük test katmanının iki örnekle sınırlı olduğu Adım 2’de yazılıydı. Betimleme bunu değiştirmiyor.

Boyutlar `eda/sekil_boyut.png` içindedir. En küçük 51, en büyük 1002 düğümdür. Ayarlama örnekleri bu aralığın içine serpilmiş durumdadır. 783 ve 1002 düğümlük iki test örneğinin ayarlama karşılığı yoktur. `att532` ayarlamanın en büyük örneğidir ve mesafe tipi de farklıdır. Tek parametre vektörünün büyük Öklid örneklere taşınması, Adım 2’de kabul edilen risktir.

## 4. Koordinatlar ve aykırı görünen noktalar

Eksik koordinat yok. Şekiller `eda/sekil_koordinatlar.png` dosyasındadır.

Geometri tek tip değil.

- `eil51` ve `kroA100` dağınık bulut.
- `tsp225` düzlemde TSP harflerini çizer.
- `pcb442` devre kartı izidir. Noktalar çizgiler boyunca dizilir.
- `pr1002` birkaç yoğun bölgeye ayrılır.
- `att532` coğrafi bir saçılımdır. Koordinatlar diğerlerinden çok daha geniştir. ATT formülü bu genişliği mesafeye çevirir.

Koordinat birimleri örnekten örneğe aynı şey değildir. `eil51` kabaca 5–70 birimlik bir karede durur. `berlin52` binli sayılara, `pr1002` on binlere çıkar. Ham koordinatı örnekler arasında standartlaştırmak, TSPLIB mesafesini bozar. Yapılmayacak olan budur.

Sağlam z puanı 3,5’i aşan koordinatlar hata sayılmadı.

- `berlin52`, düğüm 52, x = 1740. Listenin doğu ucundaki şehirdir.
- `att532`, düğüm 341, 363 ve 386. x değerleri 141, 10 ve 36. Bulutun batı ucudur.

`a280` içinde düğüm 171 ve 172 aynı noktadadır: (80, 25). Aralarındaki TSPLIB mesafesi 0’dır. Dosya bozuk değildir. Delme problemi aynı konuma iki uğrak koyabilir. İkisi de duruyor. Optimum 2579 değişmedi.

En yakın komşu uzaklığı, kendi örneğinin çeyrekler açıklığının 1,5 kat dışına düşen düğüm sayısı bazı listelerde yüksektir: `a280` 37, `pcb442` 43, `pr1002` 63, `att532` 29. Bu listeler ızgara, iz veya küme taşır. Komşu uzaklıkları sıkışıktır. Küçük bir boşluk bu kuralda “izole” görünür. Örnek atmak için gerekçe değildir.

## 5. Kenar uzunlukları

Kenarlar tamsayıdır. TSPLIB’in `nint` kuralı kullanıldı: pozitif sayıda en yakın tamsayı, `floor(x + 0.5)`. ATT’de resmi ek kural da uygulandı. `tsplib95` ile 400’er kenarlık kontrol bunu doğruladı.

Kenar ortalamaları örnekler arasında karşılaştırılmaz. `eil51` medyan kenarı 31, `pr1002` medyan kenarı 6259’dur. Fark, zorluk değil koordinat ölçeğidir.

Medyana bölününce `eil51`, `pcb442` ve `pr1002` benzer, tek tepeli bir kenar dağılımı verir (`eda/sekil_kenar.png`). Dağılımın şekli boyutla bozulmuyor. Zorluğu büyüten şey kenarın istatistiksel biçimi değil, düğüm sayısı ve yerleşimin düzenidir. Harf, kart izi ve küme, düzgün bir buluttan başka bir arama yüzeyi verir.

En kısa kenar `a280`’de 0’dır. Bunun nedeni yukarıdaki çakışık iki düğümdür. `st70` ve `rat783` için en kısa kenar 1’dir. Çakışık düğüm yoktur. Çok yakın iki şehirdir.

## 6. Bu adımdan çıkan karar

Ön kayıt değiştirilmiyor.

- On beş dosya açıldı, boyutlar ve optimumlar kilitli listeyle uyumlu.
- Eksik düğüm yok. Seçilen örneklerde asimetrik mesafe yok.
- `a280` içindeki sıfır mesafe, dosyanın parçası olarak kalacak.
- `att532` ayarlama kümesinde ve ATT olarak kalacak.
- Betimleme istatistikleri parametre seçimine ve test yorumuna girdi olmayacak.

Sonraki adım, onaydan sonra Adım 4: bu kilitli verinin üzerinde değişkenlerin, taban çizgisinin ve tekrarlanabilir koşu düzeninin deney tasarımı olarak yazılması. Bu adımda kod yalnızca betimleme üretir. Yarış kodu yoktur.
