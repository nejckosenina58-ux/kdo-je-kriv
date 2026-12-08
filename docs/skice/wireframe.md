# Skice vmesnika (wireframe) in potek igre

## Glavni zaslon (računalnik, širina nad 900 px)
```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ Kdo je kriv?   Opozorilo: AI se lahko moti …   [Klasični primer] [Nov primer] [Obtoži] │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ (rdeč trak »AI ni povezan« – samo, če strežnik nima ključa)                            │
├───────────────┬──────────────────────────────────────────────┬───────────────────────┤
│ OSUMLJENCI    │ ZASLIŠANJE: Tim Zupan (dijak 4.b)            │ BELEŽKA Z DOKAZI      │
│               │                                              │                       │
│ (BK) Bojan    │        Tim Zupan sede nasproti vas.          │ ┌───────────────────┐ │
│ (ML) Mojca    │                       ┌──────────────────┐   │ │ dokaz 1           │ │
│ [TZ] Tim  ◀── │                       │ moje vprašanje   │   │ │ [Pokaži izbranemu]│ │
│ (VH) Vesna    │  ┌──────────────────┐ └──────────────────┘   │ └───────────────────┘ │
│               │  │ odgovor osumljenca│                       │ ┌───────────────────┐ │
│               │  └──────────────────┘                        │ │ dokaz 2           │ │
│               │     ┌──────────────────────────┐             │ │ [Pokaži izbranemu]│ │
│               │     │ NOV DOKAZ V BELEŽKI      │ (zeleno)    │ └───────────────────┘ │
│               │     └──────────────────────────┘             │                       │
│               │ ┌──────────────────────────────┐ [Vprašaj]   │                       │
│               │ │ Vprašajte Tima …             │             │                       │
└───────────────┴──────────────────────────────────────────────┴───────────────────────┘
```
Na telefonu (širina pod 900 px) so trije stolpci postavljeni drug pod drugega: osumljenci, pogovor, beležka.

## Pogovorna okna
```
┌── Koga obtožujete? ───────────┐     ┌── Primer rešen / Napačna obtožba ──┐
│ Imate samo en poskus.         │     │ Krivec: Vesna Hribar               │
│ [Bojan] [Mojca] [Tim] [Vesna] │     │ razplet (2–4 stavki)               │
│ [Prekliči]                    │     │ Našli ste 3 od 4 ključnih dokazov. │
└───────────────────────────────┘     │ [Nov primer]                       │
                                      └────────────────────────────────────┘
```

## Potek igre
```
 začetek ──▶ AI napiše nov primer ──(ne uspe)──▶ klasični primer + opozorilo
              │ (ali gumb Klasični primer)
              ▼
 izberi osumljenca ──▶ vprašaj ──▶ AI odgovori v vlogi ──▶ koda preveri namige ──▶ nov dokaz v beležko
      ▲                                                                                │
      └────────────── pokaži dokaz drugemu osumljencu ◀────────────────────────────────┘
                         │ (vsi potrebni dokazi pokazani)
                         ▼
                 koda odklene skrivnost ──▶ osumljenec prizna, morda nov dokaz
                         │
                         ▼
                 Obtoži (en poskus) ──▶ razplet + število najdenih ključnih dokazov
```

Napake AI (ni povezave, časovna omejitev, kvota, prazen odgovor) se v pogovoru pokažejo kot rdeče okence **NAPAKA**. Igra teče naprej.

Zaslonski posnetki končnega vmesnika so v `docs/slike/`.
