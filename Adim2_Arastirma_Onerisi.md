# Gezgin Satıcı Problemi için Metasezgisel Algoritmaların TSPLIB Örnekleri Üzerinde Deneysel Karşılaştırılması

**Araştırma önerisi ve analiz ön kaydı**  
Tarih: 27 Kasım 2026

Bu belge Adım 3’ten önce kilitlenir. Test örneği üzerinde koşu yapılmadan metin değişirse ek, tarih ve gerekçeyle belgenin sonuna yazılır. Test sonuçları görüldükten sonra hipotez, birincil metrik, bütçe, örnek listesi ve doğrulayıcı test ailesi değiştirilmez.

## 1. Problem ve motivasyon

Simetrik gezgin satıcı problemi, her düğüme bir kez uğrayıp başa dönen en kısa turu arar. Tur sayısı \((n-1)!/2\) olduğundan 51–1002 düğümlük örneklerde kesin çözüm, bu çalışmanın hesaplama çerçevesine sığmaz. Genetik algoritma (GA), tavlama benzetimi (SA) ve karınca kolonisi optimizasyonu (ACO) bu problemde sık karşılaştırılır. 2-opt, iki kenarı değiştirerek turu iyileştiren standart yerel aramadır [4].

Yan yana deneylerin çoğu eşit yineleme kullanır. ACO her yinelemede çok tur ürettiği için bu bütçe algoritmaları eşitlemez [6], [7]. 2-opt ise çoğunlukla yalnızca ACO’ya eklenir [3]. Bu öneri, saf ve 2-opt’lu üç algoritmayı eşit değerlendirme bütçesi, ayrı bir ayarlama kümesi ve deneyden önce yazılmış testlerle karşılaştırmayı taahhüt eder. Amaç, Lin–Kernighan veya Concorde ile yarışmak değildir.

## 2. Araştırma soruları ve hipotezler

- **AS1.** Eşit bütçede saf GA, SA ve ACO’nun ortalama yüzde sapması farklı mıdır?
- **AS2.** Aynı çekirdeğe 2-opt eklemek sapmayı düşürür mü; düşüş üç çekirdekte de var mıdır?
- **AS3.** Küçük (\(n \le 100\)), orta (\(101 \le n \le 500\)) ve büyük (\(n > 500\)) örneklerde sıralama değişir mi?
- **AS4.** Kalite sırası ile yüzde 5 sapmaya varış sırası örtüşür mü?

AS4 betimseldir; doğrulayıcı bir p-değeri üretilmez.

- **H1.** Saf ACO’nun ortalama sapması, saf GA ve saf SA’dan küçüktür.
- **H2.** Her çekirdekte hibritin ortalama sapması, saf sürümden küçüktür.
- **H3.** Küçük ve büyük katmanın sıralaması farklıdır.

Büyük katmanda iki örnek vardır. H3 bu nedenle doğrulayıcı iddia değildir; katman sıraları betimsel raporlanır.

Sıfır hipotezleri: altı yöntemin örnekler üzerindeki ortalama sıraları aynıdır (Friedman). Her çekirdekte saf ve hibrit sapma dağılımları aynıdır (Wilcoxon). Anlamlılık eşiği \(\alpha = 0{,}05\).

## 3. Veri kümesi

Kaynak Reinelt’in TSPLIB’idir [5]. Dosyalar, konu kartındaki `mastqe/tsplib` aynasından indirilir. Sürüm, indirme tarihi ve lisans Adım 3’te kayda geçirilir. Mesafe, dosyadaki `EDGE_WEIGHT_TYPE` ile `tsplib95` tarafından hesaplanır. Optimumlar, TSPLIB’de yayımlanmış tamsayı tur uzunluklarıdır.

**Test** (sonuç görülmeden kilitli): eil51 (426), berlin52 (7542), st70 (675), kroA100 (21282), ch150 (6528), tsp225 (3916), a280 (2579), pcb442 (50778), rat783 (8806), pr1002 (259045).

**Ayarlama:** eil76 (538), kroB100 (22141), lin105 (14379), pr152 (73682), att532 (27686). att532’nin mesafe tipi ATT’dir; hesap, kütüphanenin ATT kuralıyla yapılır. Ayarlama örneği testte, test örneği ayarlamada kullanılmaz.

Katmanlar: küçük — eil51, berlin52, st70, kroA100; orta — ch150, tsp225, a280, pcb442; büyük — rat783, pr1002.

## 4. Karşılaştırılacak yöntemler

Altı yöntem aynı permütasyon gösterimi ve aynı değerlendirme sayacıyla Python’da yazılır. Sayım kontrolü için hazır çözücü kütüphanesi kullanılmaz. NumPy ve SciPy kullanılır; sürümler `requirements.txt` içinde dondurulur.

- **GA.** Turnuva seçimi (\(k = 3\)), bir elit birey, sıra çaprazlaması (OX), ters çevirme mutasyonu.
- **SA.** Komşuluk, tek bir rastgele ters çevirmedir; kabul Metropolis kuralıyledir. Tam 2-opt taraması saf SA’nın komşuluğu değildir.
- **ACO.** Operasyonel tanım Ant Colony System’dir [2]. Sabitler: \(\alpha = 1\), \(\rho = 0{,}1\), \(q_0 = 0{,}9\), \(\tau_0 = 1/(n L_{NN})\).
- **Hibritler.** Yeni tam tur üretildikten sonra ilk iyileştirmeli 2-opt, yerel optimuma veya bütçe bitene kadar çalışır. Aynı işlev üç hibritte ortaktır. Don’t-look bits kullanılmaz.

Friedman’a girmeyen taban çizgileri: deterministik en yakın komşu; 30 tohumla rastgele turdan tam 2-opt.

## 5. Deney planı ve metrikler

Bir değerlendirme, bir tam tur uzunluğu ya da bir 2-opt adayının mesafe farkıdır. Her test koşusu \(B = 500n\) değerlendirmede durur. Test tohumları 0–29 olup altı yöntemde ortaktır. Ayarlama tohumları 1000–1004, ayarlama bütçesi \(200n\) dir.

Ayarlama, testten önce algoritma başına tek vektöre indirilir ve bu vektör tüm boyutlara aynen uygulanır. Izgara sonradan büyütülmez.

| Algoritma | Ayarlanan | Sabit |
| --- | --- | --- |
| GA | popülasyon {40, 80}; çaprazlama {0,8, 1,0}; mutasyon {0,02, 0,1} | turnuva 3, elitizm 1, OX, ters çevirme |
| SA | \(T_0 \in \{0{,}05,\ 0{,}2\} \times L_0\); \(\alpha \in \{0{,}99,\ 0{,}995\}\) | her sıcaklıkta \(n\) aday, ters çevirme |
| ACS | karınca {10, 20}; \(\beta \in \{2,\ 5\}\) | \(\alpha, \rho, q_0, \tau_0\) yukarıdaki gibi |

Seçim ölçütü, beş ayarlama örneğinde ortalama sapmanın ortalama sırasıdır. Beraberlikte daha küçük ortalama sapma alınır.

Birincil ölçüt, bütçe sonundaki yüzde sapmadır: \(100 \times (L - L^\star) / L^\star\). Friedman’a giren değer, 30 koşunun aritmetik ortalamasıdır. En iyi, medyan ve standart sapma da raporlanır. Başarı, sapmanın yüzde 1’in altında olmasıdır. İkincil ölçütler duvar saati ile sapmanın ilk kez yüzde 5’e ve yüzde 1’e indiği değerlendirme sayısıdır; ulaşılmazsa değer \(B\)’de sansürlenir. Yakınsama eğrisi, bütçenin yüzde biri aralıkla kaydedilir.

Çöken koşu aynı tohumla yinelenir. Sonuç kötü diye koşu silinmez. Yayınlanmış optimumun altına inilirse mesafe fonksiyonu denetlenir; koşu silinmez, sapma eksi işaretle yazılır.

## 6. İstatistiksel analiz planı

Doğrulayıcı aile 1: 10 örnek ve 6 yöntem üzerinde Friedman testi. Anlamlıysa 15 çift için Wilcoxon işaretli sıra testi ve Holm düzeltmesi [1], [8]. Etki büyüklüğü Vargha–Delaney \(A_{12}\) dir. Eşikler 0,56 (küçük), 0,64 (orta) ve 0,71 (büyük) olarak kilitlenmiştir [9]. p-değeri tek başına yorumlanmaz.

Doğrulayıcı aile 2: üç eşleştirilmiş Wilcoxon (GA ile GA+2-opt, SA ile SA+2-opt, ACO ile ACO+2-opt) ve bu üç test üzerinde Holm. Testler çift yönlüdür. Yön, medyan farkın işaretinden okunur.

Katman sıraları ayrı hesaplanır. H3, büyük katmanda \(n = 2\) olduğu için doğrulayıcı iddia değildir. AS4’te kalite sırası ile yüzde 5 eşiğine varış sırası yan yana konur. Süre ve başarı ikincildir; birincil sonucu değiştirmez. Plan dışı test yapılacaksa raporda keşifsel diye işaretlenir ve sonuç iddiasına girmez.

## 7. Zaman planı

Hafta 3 bu öneridir. Onaydan sonra Hafta 3–4 veri indirme ve betimleme, Hafta 4–5 kodun küçük bir işlev sınaması. Bu sınama test örneğinde skor üretmez. Bütçe, ancak test örneği çalıştırılmadan ve kayıt düşülerek değiştirilebilir. Hafta 5–6 ayarlama, Hafta 6–8 test, Hafta 7 ara rapor, Hafta 8–9 ablasyon grafikleri, Hafta 9–12 bildiri. Bu öneri onaylanmadan test koşusu başlatılmaz.

## 8. Riskler

Python’da 2-opt, pr1002’de yavaş olabilir. Hızlandırma, sayım tanımını değiştirmez. Tek parametre vektörü orta boyuta yaslanabilir; bu, boyut etkileşimini şişirmemek için bilinçli bir seçimdir. Büyük katmandaki iki örnek H3’ün gücünü düşürür. İç geçerlik tehdidi, OX, ters çevirme ve ACS seçimini tüm GA, SA veya ACO ailesine mal etmektir; operatörler bu yüzden kilitlenmiştir. Dış geçerlik simetrik TSPLIB ile sınırlıdır.

## Kaynaklar

[1] J. Demšar, “Statistical comparisons of classifiers over multiple data sets,” *J. Mach. Learn. Res.*, vol. 7, pp. 1–30, 2006.

[2] M. Dorigo and L. M. Gambardella, “Ant colony system: A cooperative learning approach to the traveling salesman problem,” *IEEE Trans. Evol. Comput.*, vol. 1, no. 1, pp. 53–66, 1997, doi: 10.1109/4235.585892.

[3] T. Stützle and H. H. Hoos, “MAX–MIN ant system,” *Future Gener. Comput. Syst.*, vol. 16, no. 8, pp. 889–914, 2000, doi: 10.1016/S0167-739X(00)00043-1.

[4] G. A. Croes, “A method for solving traveling-salesman problems,” *Oper. Res.*, vol. 6, no. 6, pp. 791–812, 1958, doi: 10.1287/opre.6.6.791.

[5] G. Reinelt, “TSPLIB—A traveling salesman problem library,” *ORSA J. Comput.*, vol. 3, no. 4, pp. 376–384, 1991, doi: 10.1287/ijoc.3.4.376.

[6] D. Tosoni, C. Galli, T. Hanne, and R. Dornberger, “Benchmarking metaheuristic optimization algorithms on travelling salesman problems,” in *Proc. ICSLT*, 2022, pp. 20–25, doi: 10.1145/3545922.3545926.

[7] M. A. A. Hossain and Z. Yılmaz Acar, “Comparison of new and old optimization algorithms for traveling salesman problem on small, medium, and large-scale benchmark instances,” *Bitlis Eren Üniv. Fen Bilim. Derg.*, vol. 13, no. 1, 2024, doi: 10.17798/bitlisfen.1380086.

[8] J. Derrac, S. García, D. Molina, and F. Herrera, “A practical tutorial on the use of nonparametric statistical tests as a methodology for comparing evolutionary and swarm intelligence algorithms,” *Swarm Evol. Comput.*, vol. 1, no. 1, pp. 3–18, 2011, doi: 10.1016/j.swevo.2011.02.002.

[9] A. Vargha and H. D. Delaney, “A critique and improvement of the CL common language effect size statistics of McGraw and Wong,” *J. Educ. Behav. Stat.*, vol. 25, no. 2, pp. 101–132, 2000.

[10] S. Kirkpatrick, C. D. Gelatt Jr., and M. P. Vecchi, “Optimization by simulated annealing,” *Science*, vol. 220, no. 4598, pp. 671–680, 1983, doi: 10.1126/science.220.4598.671.

## Ek A — 27 Kasım 2026, test koşusu yokken

Adım 3’teki betimleme ve Adım 4’teki işletim ayrıntısı hipotezleri, örnek listesini, bütçeyi ve doğrulayıcı test ailelerini değiştirmez. Şunlar, kod yazılmadan kilitlenir:

1. `a280` içinde iki düğümün mesafesi 0’dır. Karınca yönteminde sezgisel bilgi, mesafe 0 iken bölme yapmaz. O kenar, iki uçtan biri bulunulan şehir ve diğeri henüz gezilmemişse hemen seçilir. Bu kural test skoruna bakılarak konmadı. Formülün tanımsız kalmaması için kondu.
2. Rastgele turdan 2-opt taban çizgisi de \(B = 500n\) ile durur. “Tam” sözcüğü, aynı ilk-iyileştirme operatörünün yerel optimuma kadar gitmesi demektir. Hak bitince durur.
3. Cliff deltası, kilitli \(A_{12}\) değerinden \(\delta = 2A_{12} - 1\) diye yazılır. Ayrı bir test değildir. Yüzde 95 güven aralığı, on örneklik fark vektörünün 10 000 çiftli bootstrap yüzdelik aralığıdır. Tohum 20261127. Ret kararı bu aralıktan verilmez. Ret kararı Holm düzeltilmiş Wilcoxon’dadır.
4. Karınca kolonisi sisteminde yerel feromon katsayısı \(\xi = 0{,}1\) dir ve ayarlanmaz. Global güncelleme, o ana kadarki en iyi turu kullanır.
