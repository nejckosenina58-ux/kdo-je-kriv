# Kje je AI v izdelku dobro delovala in kje se je motila

**Pripravil:** Nace Gantar (razvijalec AI) · _osnutek, dopolnite s svojimi opažanji iz testiranja_

## Kje ima AI v igri vlogo
1. **Igra osumljence** – odgovarja v vlogi, v slovenščini, iz podatkov ene same osebe (`igra/prompti.py`).
2. **Izmisli nov primer** – kraj, dogodek, štiri osumljence, dokaze, skrivnosti in krivca (`igra/generator.py`).

## Kaj smo prepustili kodi, ker se AI lahko moti
| Tveganje | Kaj naredi koda |
|---|---|
| AI izda krivca prezgodaj | AI resnice ne pozna; v navodila pride šele, ko igralec pokaže prave dokaze (`Igra.odklenjene_skrivnosti`). |
| AI si izmisli dokaz | Beležko vodi koda; sprejme samo namige, ki jih oseba v tem trenutku sme povedati (`Igra.dodaj_namige`). |
| AI sestavi nerešljiv primer | `_preveri()` preveri zgradbo in simulira igralca; ob napaki AI dobi razlog in primer popravi (do 3 poskusi). |
| AI ne vrne veljavnega JSON-a | Besedilo se pokaže, namigi pa ne pridejo v beležko. |
| AI se ne odzove | Prijazno sporočilo, igra teče naprej; pri Geminiju preklop na naslednji model. |

## Kje je AI delovala dobro
- _npr. igranje značaja (Tim govori v slengu, Mojca knjižno)_
- _npr. naravni odgovori na vprašanja, ki jih nismo predvideli_
- _…_

## Kje se je AI motila
- _npr. ponavljanje istih stavkov → dodali smo `_opomba_ponovitve`_
- _npr. primer od AI je imel namig pri dveh osebah → koda ga zavrne_
- _npr. omemba ure ali osebe, ki je ni v zgodbi_
- _…_

## Sklep
_2–3 stavki: ali bi AI uporabili znova in kaj bi naredili drugače._
