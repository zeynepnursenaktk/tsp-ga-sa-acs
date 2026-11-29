# TSP: GA, SA, ACS ve 2-opt melezleri

Simetrik TSP üzerinde genetik algoritma (GA), tavlama benzetimi (SA), karınca kolonisi sistemi (ACS) ve bunların 2-opt melezlerinin **eşit değerlendirme bütçesi** ile karşılaştırması.

Bu depo bir ders araştırmasının kodu, ayarlama kayıtları ve ara raporudur. Final istatistiksel analiz ve tam test seti henüz bitmemiştir.

## Durum (ara rapor)

- Ayarlama tamam (`400` koşu).
- Dondurulmuş parametreler: `config/frozen_params.json`
- Test tamamlanan örnekler: `eil51`, `berlin52`, `st70`, `kroA100`, `ch150`, `tsp225`
- Devam eden / bekleyen: `a280`, `pcb442`, `rat783`, `pr1002`
- Ara rapor metni: [`Ara_Rapor.md`](Ara_Rapor.md)

## Kurulum

```bash
python -m pip install -r requirements.txt
```

Sistem Python ile çalıştırılabilir. Proje kökünden import için kök dizinde olun.

## Veri

TSPLIB aynası: `data/tsplib-mirror`  
Kaynak: [mastqe/tsplib](https://github.com/mastqe/tsplib)  
Atıf: Reinelt, G. (1991). TSPLIB—A Traveling Salesman Problem Library. *ORSA Journal on Computing*, 3(4), 376–384. https://doi.org/10.1287/ijoc.3.4.376

## Kod

| Klasör / dosya | İçerik |
|----------------|--------|
| `tspbench/` | Mesafe, GA, SA, ACS, 2-opt, plan, istatistik |
| `config/frozen_params.json` | Ayarlama kazananları |
| `runs/tune/` | Ayarlama JSON sonuçları |
| `runs/test/` | Test JSON sonuçları |
| `Adim2_Arastirma_Onerisi.md` | Araştırma önerisi |
| `Adim3_Kesifsel_Analiz.md` | Keşifsel analiz |
| `Adim4_Deney_Tasarimi.md` | Deney tasarımı |
| `eda/` | Adım 3 şekilleri / tablo |
| `scripts/eda_adim3.py` | EDA betiği |

## Dondurulmuş parametreler

| Aile | Parametreler |
|------|----------------|
| GA | pop=40, pc=1.0, pm=0.1 |
| SA | t0_factor=0.05, alpha=0.99 |
| ACS | m=10, beta=5.0 |

Melezler (`ga_2opt`, `sa_2opt`, `acs_2opt`) aynı saf aile parametrelerini kullanır.

## Bütçe

- Ayarlama: \(B = 200n\), tohumlar 1000–1004
- Test: \(B = 500n\), tohumlar 0–29 (yöntemler ve `rand_2opt`); `nn` tohum 0, bütçe 1

## Not

ACS tur kurma döngüsü `numba` ile hızlandırılmıştır; aynı tohumda kayıtlı `eil76` sonucu yeniden üretilerek doğrulanmıştır.
