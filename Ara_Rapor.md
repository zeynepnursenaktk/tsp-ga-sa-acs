# Eşit Değerlendirme Bütçesi Altında GA, SA ve ACS ile 2-opt Melezlerinin TSP Üzerinde Karşılaştırılması

**Ara Rapor** (final makale değildir)

**GitHub (public):** https://github.com/zeynepnursenaktk/tsp-ga-sa-acs-benchmark

---

## Öz

Bu çalışma, simetrik TSPLIB örneklerinde genetik algoritma (GA), tavlama benzetimi (SA) ve karınca kolonisi sistemi (ACS) ile bunların 2-opt melezlerini eşit tur değerlendirme bütçesi altında karşılaştırmayı amaçlar. Ayarlama beş örnekte tamamlanmış; kazanan parametreler dondurulmuştur. Test kümesinin bir kısmı koşulmuş, büyük örnekler ve nihai istatistiksel analiz devam etmektedir. Bu belge final makale değil, ara rapordur.

## 1. Giriş ve araştırma sorusu

Eşit yineleme sayısı, her yinelemede birden fazla tur üreten ACO türevlerini avantajlı kılar. Bu yüzden ortak ölçü **değerlendirme sayısıdır**. Araştırma sorusu: \(B = 500n\) bütçede saf GA, SA, ACS ile GA+2-opt, SA+2-opt, ACS+2-opt çözüm kalitesi, süre ve yakınsama açısından nasıl sıralanır; sıralama şehir büyüdükçe değişir mi?

## 2. Yöntem

### 2.1 Veri

- Kaynak: [mastqe/tsplib](https://github.com/mastqe/tsplib) aynası (`data/tsplib-mirror`)
- Yalnız simetrik TSP
- Mesafe: `EDGE_WEIGHT_TYPE` (EUC_2D / ATT), TSPLIB `nint` kuralı

**Ayarlama (tamam):** eil76, kroB100, lin105, pr152, att532  
**Test:** eil51, berlin52, st70, kroA100, ch150, tsp225, a280, pcb442, rat783, pr1002

### 2.2 Yöntemler

Altı Friedman yöntemi: GA, SA, ACS, GA+2-opt, SA+2-opt, ACS+2-opt.  
Baz çizgileri (Friedman dışı): en yakın komşu (NN, şehir 1’den), rastgele tur + aynı 2-opt.

Melezler ayrı hiperparametre ızgarası açmaz; ilgili saf ailenin kazanan parametre vektörünü kullanır.

### 2.3 Bütçe ve tohumlar

- Bir değerlendirme = bir tamamlanmış tur uzunluğu veya bir 2-opt/SA aday farkı
- Ayarlama: \(B = 200n\), tohumlar 1000–1004
- Test: \(B = 500n\), tohumlar 0–29 (yöntemler ve rand_2opt); NN tohum 0, bütçe 1

### 2.4 Seçim kuralı

Ayarlamada her hücrede beş tohuma ait yüzde sapmanın ortalaması alınır. Beş örnekte ortalama sapmanın **ortalama sırası** en küçük olan vektör seçilir. Beraberlikte daha küçük ortalama sapma; o da eşitse ızgara sırası.

### 2.5 Birincil ölçü

Bilinen optimuma yüzde sapma: \(100 \times (L - L^*) / L^*\) (koşuda görülen **en iyi** tur).

### 2.6 Uygulama

Kod paketi: `tspbench/`. Sonuçlar: `runs/`. Dondurulmuş parametreler: `config/frozen_params.json`.

## 3. Ayarlama sonucu

| Aile | Parametreler | Ort. sıra | Ort. gap (%) |
|------|----------------|-----------|--------------|
| GA | pop=40, pc=1.0, pm=0.1 | 1.2 | 123.712 |
| SA | t0_factor=0.05, alpha=0.99 | 1.0 | 681.022 |
| ACS | m=10, beta=5.0 | 1.8 | 1.722 |

**Ara yorum:** Prova bütçesinde ACS açık ara daha iyi turlar bulmuştur. GA zayıf, SA çok zayıftır. SA için sıra 1.0, yalnızca kendi dört ayarlık ızgarası içindeki birinciliği gösterir; tüm yöntemlerin birincisi anlamına gelmez.

## 4. Test ilerleme durumu

**Tamamlanan test örnekleri:** eil51, berlin52, st70, kroA100, ch150, tsp225  

Her örnekte 211 koşu (6 yöntem × 30 tohum + 1 NN + 30 rand_2opt).

**Bekleyen / devam eden:** a280, pcb442, rat783, pr1002; Friedman / Wilcoxon / Holm tabloları; süre ve yakınsama özetleri; final IMRaD makalesi.

Ham kayıtlar: `runs/test/`

## 5. Sınırlılıklar

- Bu PDF / belge **ara rapordur**; nihai sıralama ve anlamlılık testleri henüz yoktur.
- Büyük \(n\) üzerinde ACS pahalıdır. ACS tur kurma döngüsü `numba` ile hızlandırılmış; aynı tohumda kayıtlı `eil76` uzunluğu yeniden üretilerek doğrulanmıştır.
- Kayıtlı JSON şemasında süre, hit5, hit1 ve yakınsama eğrileri Adım 4’ün tam şemasına göre henüz doldurulmamıştır.

## 6. Kaynakça

1. Reinelt, G. (1991). TSPLIB—A Traveling Salesman Problem Library. *ORSA Journal on Computing*, 3(4), 376–384. https://doi.org/10.1287/ijoc.3.4.376
2. Dorigo, M., & Gambardella, L. M. (1997). Ant Colony System: A Cooperative Learning Approach to the Traveling Salesman Problem. *IEEE Transactions on Evolutionary Computation*, 1(1), 53–66.
3. TSPLIB verisi: https://github.com/mastqe/tsplib
4. Bu çalışmanın kodu ve kayıtları: https://github.com/zeynepnursenaktk/tsp-ga-sa-acs-benchmark
