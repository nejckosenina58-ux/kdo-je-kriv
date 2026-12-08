# Tedensko poročilo – teden 2 (prototip jedra: AI deluje od začetka do konca)

**Obdobje:** 23. 11. – 29. 11. 2026 · **Pripravil:** Žiga Korez

> Osnutek, sestavljen iz zgodovine commitov in stanja kode. Preverite in dopolnite ležeče dele.

## Kaj deluje
Prototip izvede celoten potek: igralec izbere osumljenca, vpraša → strežnik sestavi navodila samo iz podatkov te osebe → Gemini vrne JSON (`odgovor`, `razkriti_namigi`) → koda preveri namige in jih vpiše v beležko. Obtožba pokaže razplet.

Zgodovina (commiti):
- `3abbac1` (16. 11.) začetni projekt: Flask strežnik, klasični primer, spletni vmesnik.
- `cd9af78`, `00530aa` (17. 11.) osumljenci odgovarjajo s pravim AI, demo način odstranjen.
- `c4d6978`, `cc4d16d` (17. 11.) podpora za Grok in Google Gemini (brezplačen paket).
- `c2095b5` (17. 11.) vsaka igra dobi nov primer, ki ga izmisli AI.

Zaslonski posnetki delovanja: `docs/slike/`.

## Varnost ključev
API ključ je samo v `.env`, ki je v `.gitignore`. V repozitoriju je le `.env.example` z nadomestnim besedilom. Na Renderju je ključ nastavljen kot spremenljivka okolja.

## Spoznane omejitve AI
- **Kvota:** brezplačen Gemini paket dovoljuje približno 20 zahtev na dan za vsak model. Rešitev: seznam modelov v `GEMINI_MODEL`, ob porabljeni kvoti preklop na naslednjega.
- **Hitrost:** odgovor osumljenca traja nekaj sekund (_izmerjeno: … s_), nov primer do ene minute.
- **Natančnost:** model si včasih izmisli podrobnosti ali navede namig, ki ga oseba ne sme povedati. Zato beležko vodi koda (`Igra.dodaj_namige`).
- **Slovenščina:** _ocena razvijalca AI_.

## Načrt za teden 3
- AI: obravnava vseh napak (časovna omejitev, kvota, prazen odgovor), izboljšava navodil proti ponavljanju odgovorov.
- Vmesnik: gumbi Nov primer in Klasični primer, prilagoditev za telefon.
- Dokumentacija: seznam testnih primerov, README (namestitev, arhitektura).
