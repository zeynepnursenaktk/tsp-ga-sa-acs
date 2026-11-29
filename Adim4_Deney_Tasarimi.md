# Adım 4 — Deney tasarımı

Tarih: 27 Kasım 2026. Bu belge Adım 2’deki ön kaydı işletir. Hipotez, örnek listesi, bütçe ve doğrulayıcı test ailesi değişmedi. Test örneğinde koşu yoktur. Yarış kodu bu adımda yazılmadı.

İşletim ayrıntıları, testten önce Adım 2’nin Ek A’sına da işlendi. Gerekçe orada duruyor.

## 1. Değişkenler

Bağımsız değişken yöntemdir. Altı düzeyi vardır: GA, SA, ACS, GA+2-opt, SA+2-opt, ACS+2-opt. ACS, araştırma sorusundaki karınca kolonisi optimizasyonunun kilitli çeşididir.

Hiperparametre ikinci bağımsız değişkendir ve yalnız ayarlama örneklerinde seçilir. Seçilen tek vektör bütün test örneklerine aynen gider. Test sırasında yeniden ayarlanmaz.

Veri oranı diye bir faktör yoktur. Şehirlerin bir kısmını silmek problemi ve optimumu değiştirir. Her örnek tam dosyasıyla kullanılır.

Bağımlı değişkenler:

| Ölçüt | Rol | Nasıl okunur |
| --- | --- | --- |
| Yüzde sapma | Birincil | \(100 \times (L - L^\star) / L^\star\). Koşunun gördüğü en iyi tur |
| Ortalama ± standart sapma | Rapor | 30 koşunun sapması |
| Medyan ve en iyi sapma | Rapor | Aynı 30 koşu |
| Başarı | İkincil | Sapması yüzde 1’in altında olan koşu oranı |
| Duvar saati | İkincil | Koşu başına saniye, sonra ortalama ± standart sapma |
| Eşik süresi | İkincil | Sapmanın ilk kez yüzde 5’e ve yüzde 1’e indiği değerlendirme sayısı. İnemezse \(B\) |

Kontrol edilenler: aynı on test ve beş ayarlama dosyası, aynı tohumlar, aynı \(B = 500n\) sayımı, aynı mesafe fonksiyonu, aynı 2-opt kodu, aynı makine. Makinenin işlemci adı, ilk gerçek koşuda `runs/hardware.json` dosyasına yazılır. Koşular makineler arasında bölünmez.

## 2. Taban çizgisi ve karşılaştırılan yöntemler

Friedman’a yalnız altı yöntem girer. İki taban çizgisi referanstır.

**En yakın komşu.** Şehir 1’den başlar. Her adımda gidilmemiş en yakın şehir seçilir. Eşitlikte küçük kimlik kazanır. Tek turdur, zar yoktur. Friedman’da yoktur.

**Rastgele tur + 2-opt.** Tohumlar 0–29. Rastgele bir tur kurulur, sonra altı yöntemin hibritindekiyle aynı 2-opt çalışır. Hak \(B = 500n\) bitince durur. Yerel optimuma daha erken varırsa da durur. Friedman’da yoktur.

**GA.** Tur bir permütasyondur. Popülasyon rastgele turlardan kurulur. Her yeni tur 1 değerlendirmedir. Seçim, iadesiz 3’lü turnuvadır. Kazanan kısa turdur. Kuşak başına popülasyon eksi bir yavru üretilir. En iyi birey yavrulanmadan kopyalanır. Bu kopya yeniden ölçülmez. İki ebeveyn turnuvayla seçilir. \(p_c\) olasılıkla sıra çaprazlaması (OX) uygulanır. Aksi halde birinci ebeveyn kopyalanır. OX: iki kesim noktası, aradaki parça birinci ebeveynden, kalan şehirler ikinci ebeveynin sırasıyla, tekrarsız. Sonra \(p_m\) olasılıkla yavruya tam bir ters çevirme uygulanır. \(p_m\), şehir başına olasılık değildir.

**SA.** Rastgele turla başlar. Aday, uzunluğu en az 2 olan rastgele bir parçanın ters çevrilmesidir. Bu tek hamledir. Turun tamamını tarayan 2-opt değildir. Kısalsa kabul edilir. Uzarsa \(\exp(-\Delta / T)\) olasılığıyla kabul edilir. Başlangıç sıcaklığı \(T_0\), başlangıç tur uzunluğunun kilitli katsayısıdır. Her \(n\) adaydan sonra sıcaklık \(\alpha\) ile çarpılır. Reddedilen hamleden sonra tur yerinde kalır.

**ACS.** Dorigo ve Gambardella’nın karınca kolonisi sistemidir. \(\alpha = 1\), \(\rho = 0{,}1\), \(q_0 = 0{,}9\), \(\xi = 0{,}1\). Başlangıç feromonu \(\tau_0 = 1/(n L_{NN})\). \(L_{NN}\), en yakın komşu turunun uzunluğudur ve bütçe saatinden önce bir kez hesaplanır. Bu hesap aramadan sayılmaz. Her karınca rastgele bir şehirden başlar. \(q_0\) olasılıkla, gidilmemiş şehirler arasında \(\tau_{ij} \eta_{ij}^{\beta}\) en büyük olan kenarı seçer. Aksi halde olasılık bu çarpımla orantılıdır. \(\eta_{ij} = 1/d_{ij}\). Mesafe 0 ise bölme yapılmaz. O kenar, bir uç bulunulan şehir ve diğeri gezilmemişse hemen seçilir. Bu durum `a280` içindeki 171 ve 172 numaralı düğümler içindir. Karınca bir kenardan geçince yerel güncelleme \(\tau \leftarrow (1-\xi)\tau + \xi \tau_0\) yapılır. Tur tamamlanınca uzunluğu 1 değerlendirmedir. Kuruluş sırasındaki kenar okumaları değerlendirme sayılmaz. Global güncelleme yalnız o ana kadarki en iyi turun kenarlarına uygulanır: \(\tau \leftarrow (1-\rho)\tau + \rho / L_{en\,iyi}\).

**Hibrit.** GA’da her yeni yavru, SA’da her kabul edilen tur, ACS’te her karınca turu, aynı 2-opt ile yerel optimuma veya hak bitene kadar iyileştirilir. Reddedilen SA hamlesine 2-opt uygulanmaz. Elit kopyaya ikinci kez uygulanmaz. Don’t-look bits yoktur.

2-opt ilk iyileştirmedir. Tur \(p_0,\ldots,p_{n-1}\) olsun. \(i < j\) için \(j \ge i+2\) ve sarma komşuluğu hariç, \(\Delta = d(p_i,p_j) + d(p_{i+1},p_{j+1}) - d(p_i,p_{i+1}) - d(p_j,p_{j+1})\) hesaplanır. İndisler tur boyunda mod \(n\) ile alınır. \(\Delta < 0\) ise \(i+1\) ile \(j\) arasındaki parça ters çevrilir ve tarama başa döner. Her \(\Delta\) hesabı, kabul edilmese de 1 değerlendirmedir. Bir tam geçişte iyileşme yoksa yerel optimumdur.

Kaydedilen sonuç, koşu boyunca görülen en kısa turdur. Son tur olmak zorunda değildir.

## 3. Hiperparametreler

Ayarlama, test dosyasına dokunmaz. Tohumlar 1000–1004. Bütçe \(200n\). Izgara:

| Yöntem | Denenen | Sabit |
| --- | --- | --- |
| GA | popülasyon 40 veya 80; \(p_c\) 0,8 veya 1,0; \(p_m\) 0,02 veya 0,1 | turnuva 3, bir elit |
| SA | \(T_0\) katsayısı 0,05 veya 0,2; \(\alpha\) 0,99 veya 0,995 | sıcaklık başına \(n\) aday |
| ACS | karınca sayısı 10 veya 20; \(\beta\) 2 veya 5 | \(\alpha, \rho, q_0, \xi, \tau_0\) |

Hibrit, kendi çekirdeğinin kazanan vektörünü kullanır. Hibrit için ayrı ızgara yoktur. Böylece 2-opt farkı, düğme farkıyla karışmaz.

Seçim ölçütü, beş ayarlama örneğinde ortalama sapmanın ortalama sırasıdır. Beraberlikte daha küçük ortalama sapma alınır. Kazanan vektör `config/frozen_params.json` dosyasına yazılır. Bundan sonra ızgara büyümez ve testte açılmaz.

Bu ızgarada GA için 8, SA için 4, ACS için 4 vektör vardır. Beş örnek ve beş tohumla ayarlama yükü sınırlıdır. Daha geniş arama, test görüldükten sonra yapılmayacaktır.

## 4. Koşu düzeni ve tekrarlanabilirlik

Test düzeni şöyledir. Önce ayarlama biter ve vektör dondurulur. Sonra her test örneği, her altı yöntem ve 0’dan 29’a kadar her tohum için bir koşu yapılır. Aynı tohum altı yöntemde de ortaktır. Eşleştirilmiş test bu yüzden geçerlidir.

Rastgelelik yalnız `numpy.random.Generator(tohum)` ile üretilir. Python’un kendi rastgeleliği ve küme karışması kullanılmaz. `PYTHONHASHSEED` 0 olur.

Bir değerlendirme, tamamlanmış bir turun uzunluğu ya da bir 2-opt / SA adayının \(\Delta\) hesabıdır. Testte hak \(B = 500n\). Mesafe matrisi koşudan önce kurulur. Kuruluş, arama hakkı değildir. Okuma, TSPLIB `nint` kuralıdır. Adım 3’te `tsplib95` 0.7.1 ile 400’er kenarda doğrulandı.

Hak ortasında durulursa eldeki en iyi tur saklanır. Çöken koşu aynı tohumla, aynı makinede yeniden çalışır. Kötü sonuç silinmez. Yayınlanmış optimumun altına inen tur silinmez. Sapma eksi yazılır ve mesafe fonksiyonu ayrıca denetlenir.

Her koşu şu dosyaya bir kayıt bırakır: `runs/test/{yontem}/{ornek}/seed_{k}.json`. İçinde tohum, tur uzunluğu, sapma, kullanılan değerlendirme, saniye, yüzde 5 ve yüzde 1 eşiklerine varış, yerel optimuma varılıp varılmadığı bulunur. Yakınsama eğrisi, hakkın yüzde biri aralıkla, o ana kadarki en iyi sapmayı tutar. Yüz nokta vardır.

Rapor satırı, 30 koşunun ortalaması ± örneklem standart sapmasıdır. Serbestlik derecesi paydası 1’dir.

## 5. İstatistiksel analiz

Birim, örnektir. Friedman tablosunun hücresi, o örnekteki 30 sapmanın aritmetik ortalamasıdır. Tablo 10 satır ve 6 sütundur. Küçük sapma iyidir.

Doğrulayıcı aile 1. Friedman testi, \(\alpha = 0{,}05\). Anlamlı değilse çiftlere ret kararı verilmez. Yalnız sıralar yazılır. Anlamlıysa 15 çiftin her birine Wilcoxon işaretli sıra testi uygulanır. Çift yönlüdür. Sonra Holm düzeltmesi: p değerleri küçükten büyüğe dizilir. Sıradaki değer \(\alpha / (15 - s + 1)\) eşiğinin altındaysa reddedilir ve bir sonrakine geçilir. İlk geçemeyende durulur. Ondan sonraki çiftler de reddedilmez. Sıfır fark varsa o çiftte test hesaplanmaz ve “fark yok” yazılır.

Doğrulayıcı aile 2. Üç ablasyon çifti: GA ile GA+2-opt, SA ile SA+2-opt, ACS ile ACS+2-opt. Aynı Wilcoxon. Holm’un paydası 3’tür. Yön, medyan farkın işaretinden okunur. Hibritin sapması küçükse işaret eksi tutulur.

Etki büyüklüğü, aynı on örneklik vektörde Vargha–Delaney \(A_{12}\) dir. \(A_{12}\), birinci yöntemin sapmasının daha küçük olduğu örnek oranı, beraberlikler yarımdır. 0,56 küçük, 0,64 orta, 0,71 büyük etkidir. Cliff deltası \(\delta = 2A_{12} - 1\) diye aynı sayıdan yazılır. İkinci bir sınav değildir.

Yüzde 95 aralık, on örneğin farklarının çiftli bootstrap yüzdelik aralığıdır. 10 000 tekrar, tohum 20261127. Aralık raporlanır. Aralık sıfırı dışarıda bıraksın ya da bırakmasın, ret kararı değişmez. Ret kararı Holm düzeltilmiş p değeridir. Eşleşmiş Cohen \(d_z\), farkların ortalamasının kendi standart sapmasına bölümüdür ve yalnız betimseldir. Sapmalar normal varsayılmadığı için doğrulayıcı ölçü değildir.

Aile 1 ve aile 2 dışında Friedman veya Wilcoxon yapılmayacak. Süre, başarı ve eşik süreleri ortalama ± standart sapma olarak yazılır. AS3 için üç katmanın ortalama sıraları yan yana konur. Büyük katmanda iki örnek olduğu için buradan ret kararı çıkmaz. AS4 için kalite sırası ile yüzde 5 eşiğine varış sırası yan yana konur. p değeri üretilmez.

Hesap, SciPy’nin Friedman ve Wilcoxon işlevleriyle yapılacaktır. Sürüm, ilk istatistik koşusunda `requirements.txt` içine dondurulur. Aynı girdi aynı sayıyı vermelidir. Ara rapor ve bildiri, bu json dosyalarından yeniden üretilir.

## 6. Geçerlik

İç geçerlik için operatörler kilitlidir. OX, tek ters çevirme ve ACS, bütün GA, SA veya ACO ailesinin yerine geçmez. Sonuçlar bu işletim için söylenir. 2-opt üç hibritte aynı işlevdir. Hibrit ayrı düğme almaz.

Dış geçerlik simetrik TSPLIB’in bu 15 örneğiyle sınırlıdır. `att532` yalnız ayarlamadadır. Testin tamamı Öklid’dir. Büyük katman iki örnektir.

Yapı geçerliği: birincil ölçü, yayımlanmış tamsayı optimuma yüzde sapmadır. Süre, makineye bağlı olduğu için birincil değildir. Değerlendirme sayısı, yineleme sayısının ACO’yu kayırmasını engellemek için kondu.

Sonuç geçerliği: 30 eşleşmiş tohum, Friedman ve Holm. p tek başına yazılmaz. Etki büyüklüğü ve aralık yanındadır. Plan dışı bakış, raporda keşifsel diye işaretlenir ve iddiaya girmez.

## 7. Bu adımda yapılmayan

Çözücü kodu yazılmadı. Ayarlama ve test koşulmadı. `frozen_params.json` henüz yoktur. Çünkü onu doldurmak, ayarlama koşusudur ve Adım 5’tir.
