# TSP: GA, SA, ACS ve 2-opt melezleri

Simetrik TSP üzerinde genetik algoritma (GA), tavlama benzetimi (SA), karınca kolonisi sistemi (ACS) ve bunların 2-opt melezlerinin eşit değerlendirme bütçesi ile karşılaştırması.

Bu depo kodu, dondurulmuş parametreleri ve ham koşu kayıtlarını içerir. Ayarlama tamamdır. Test kümesinin bir kısmı koşulmuştur; büyük örnekler ve nihai istatistiksel analiz devam etmektedir.

## Durum

- Ayarlama tamam (`400` koşu)
- Dondurulmuş parametreler: `config/frozen_params.json`
- Test tamamlanan: `eil51`, `berlin52`, `st70`, `kroA100`, `ch150`, `tsp225`, `a280`
- Bekleyen: `pcb442`, `rat783`, `pr1002`

## Kurulum

```bash
python -m pip install -r requirements.txt
```

Proje kökünden çalıştırın.

## Veri

TSPLIB aynası: `data/tsplib-mirror`  
Kaynak: [mastqe/tsplib](https://github.com/mastqe/tsplib)  
Atıf: Reinelt, G. (1991). TSPLIB—A Traveling Salesman Problem Library. ORSA Journal on Computing, 3(4), 376–384.

## Depo içeriği

| Yol | İçerik |
|-----|--------|
| `tspbench/` | Mesafe, GA, SA, ACS, 2-opt, planlama, istatistik |
| `config/frozen_params.json` | Ayarlama kazananları |
| `runs/tune/` | Ayarlama JSON sonuçları |
| `runs/test/` | Test JSON sonuçları |
| `eda/` | Keşifsel analiz çıktıları |
| `requirements.txt` | Bağımlılıklar |

## Dondurulmuş parametreler

| Aile | Parametreler |
|------|----------------|
| GA | pop=40, pc=1.0, pm=0.1 |
| SA | t0_factor=0.05, alpha=0.99 |
| ACS | m=10, beta=5.0 |

Melezler (`ga_2opt`, `sa_2opt`, `acs_2opt`) aynı saf aile parametrelerini kullanır.

## Bütçe

- Ayarlama: B = 200n, tohumlar 1000–1004
- Test: B = 500n, tohumlar 0–29 (yöntemler ve `rand_2opt`); `nn` tohum 0, bütçe 1

## Not

ACS tur kurma döngüsü `numba` ile hızlandırılmıştır; aynı tohumda kayıtlı `eil76` sonucu yeniden üretilerek doğrulanmıştır.
