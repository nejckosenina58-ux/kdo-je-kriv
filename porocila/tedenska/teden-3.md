# Tedensko poročilo – teden 3 (funkcionalnosti in uporabniški vmesnik)

**Obdobje:** 30. 11. – 6. 12. 2026 · **Pripravil:** Žiga Korez

> Osnutek, sestavljen iz zgodovine commitov in stanja kode. Preverite in dopolnite ležeče dele.

## Opravljeno
- **AI:** vsaka napaka (časovna omejitev, ni povezave, napačen ključ, preveč zahtev, zavrnitev, prazen ali neveljaven odgovor) se v `igra/ai.py` pretvori v `AINapaka` s slovenskim sporočilom; strežnik vrne kodo 503, igra ne pade. Navodila preprečujejo ponavljanje istih stavkov (`_opomba_ponovitve`).
- **AI generator primerov:** `igra/generator.py` od AI zahteva primer po shemi `SHEMA_PRIMERA`, koda preveri rešljivost (simulira igralca) in ob napaki zahteva popravek (do 3 poskusi). Če ne uspe, se igra klasični primer z opozorilom.
- **Vmesnik:** trije stolpci (osumljenci, pogovor, beležka), gumbi Klasični primer / Nov primer / Obtoži, rdeč trak »AI ni povezan«, opozorilo, da se AI lahko moti, prilagoditev za zaslone pod 900 px.
- **Dokumentacija:** README (zagon, struktura, delovanje AI, obravnava napak, varnost), nastavitve so ločene od kode (`.env`, `gunicorn.conf.py`).

Zaslonski posnetki: `docs/slike/01-zacetek.png` … `06-rezultat.png`.

## Znane težave
1. Javna različica na Renderju (https://kdo-je-kriv.onrender.com/) teče na **stari različici z demo načinom**: odgovori se začnejo z »(demo)«, gumba »Klasični primer« ni. Potreben je *Manual Deploy* in nastavitev `GEMINI_API_KEY` na Renderju.
2. Brezplačna kvota Gemini se hitro porabi (pomembno za informativni dan).
3. Igre so shranjene v pomnilniku, zato ponovni zagon strežnika (Render po mirovanju) izbriše igro.
4. Primer, ki ga izmisli AI, je lahko rešljiv, a manj logičen od klasičnega.

## Načrt za teden 4
- Ponovna objava na Renderju in preverjanje, da teče prava različica.
- Preverba zasebnosti (kaj gre v AI), preverba zgodovine commitov za ključe.
- Osnutek uporabniškega priročnika.
