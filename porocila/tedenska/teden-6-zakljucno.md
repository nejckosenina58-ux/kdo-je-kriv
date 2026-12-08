# Zaključno poročilo skupine – »Kdo je kriv?«

**Obdobje projekta:** 16. 11. – 27. 12. 2026 · **Skupina:** Nace Gantar, Nejc Košenina, Žiga Korez · **Mentor:** prof. Matic Holobar

> Osnutek. Dopolnite ob koncu projekta.

## Potek dela po tednih
| Teden | Kaj smo naredili |
|---|---|
| 1 | Izbira teme E (detektivska igra), vloge, repozitorij, specifikacija, primerjava Claude / Grok / Gemini |
| 2 | Prototip: Flask strežnik, pravi AI odgovarja v vlogi, beležka dokazov |
| 3 | AI izmisli nov primer, koda preveri rešljivost; obravnava napak; celoten vmesnik |
| 4 | Varnost in zasebnost, samodejni testi, priročnik |
| 5 | _testiranje z uporabniki, popravki, video_ |
| 6 | _predstavitev, oznaka v1.0, oddaja_ |

## Glavni izzivi in rešitve
- **AI bi lahko izdal krivca** → AI dobi samo podatke ene osebe, resnica pride v navodila šele, ko jo koda odklene.
- **AI si izmišljuje dokaze** → model vrne seznam namigov v JSON, koda sprejme le dovoljene.
- **Nerešljivi primeri od AI** → `generator._preveri()` simulira igralca in zahteva popravek.
- **Brezplačna kvota** → več modelov po vrsti, prijazno sporočilo, ko je kvota porabljena.
- _dopolnite_

## Delitev dela
| Član | Vloga | Glavni prispevki |
|---|---|---|
| Nace Gantar | razvijalec AI | _…_ |
| Nejc Košenina | razvijalec vmesnika | _…_ |
| Žiga Korez | dokumentacija in testiranje | _…_ |

## Izkušnje z uporabo AI pri delu
Glej `porocila/dnevnik-ai.md` in `docs/ai-povzetek.md`. _Kratek skupni sklep: kaj je AI pospešil, kje je delal napake, kaj smo morali preveriti sami._

## Oddaja
- Repozitorij: https://github.com/nejckosenina58-ux/kdo-je-kriv (oznaka `v1.0`)
- Priročnik: `docs/prirocnik.pdf`
- Video: _povezava_
- Dnevnik uporabe AI: `porocila/dnevnik-ai.md`
