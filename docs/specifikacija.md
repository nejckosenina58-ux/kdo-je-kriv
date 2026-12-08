# Specifikacija – »Kdo je kriv?« (1 stran)

**Skupina:** Nace Gantar (razvijalec AI), Nejc Košenina (vmesnik), Žiga Korez (dokumentacija in testiranje) · **Razred:** _4.x_ · **Mentor:** prof. Matic Holobar · **Tema:** E – lastna ideja (odobritev mentorja: _datum_)

## Kaj izdelek dela
Spletna detektivska igra. Igralec rešuje skrivnost. V vsaki igri AI izmisli nov primer (kraj, dogodek, štiri osumljence, dokaze in krivca), na voljo pa je tudi klasični primer »Izginula ovojnica« (iz zbornice je izginila ovojnica z maturitetnimi nalogami; osumljenci so hišnik, profesorica, dijak in knjižničarka). Igralec zasliši štiri osumljence. Vsakega igra AI s svojim značajem, alibijem in skrivnostmi. Igralec zbira dokaze v beležko in jih pokaže osumljencem. Ko pokaže prave dokaze, osumljenec prizna svojo skrivnost. Na koncu igralec obtoži enega osumljenca in izve razplet.

## Za koga
Dijaki in obiskovalci informativnega dne. Igra traja 10–20 minut in ne zahteva tehničnega znanja.

## Katero AI uporablja
Jezikovni model **Google Gemini** (`gemini-flash-latest`, brezplačen paket) prek OpenAI-združljivega API-ja (Python SDK `openai`). Kot rezerva sta podprta še xAI Grok in Anthropic Claude. AI ima dve nalogi: (1) igra osumljence v pogovoru, (2) za vsako igro izmisli nov primer, ki ga koda preveri (`igra/generator.py`). Utemeljitev izbire je v `porocila/tedenska/teden-1.md`.

## Ključni trik: resnico hrani koda, ne AI
- Kdo je kriv in kateri dokazi kaj odklenejo, hrani samo strežnik (`igra/zgodba.py` ali primer iz `igra/generator.py`).
- Vsak osumljenec dobi **samo svoje** podatke: alibi, kar ve, in namig, da nekaj prikriva. Resnice o svoji skrivnosti ne dobi.
- Ko igralec pokaže prave dokaze, **koda** doda resnico v navodila tega osumljenca. Šele takrat jo AI lahko pove.
- AI vrne odgovor v obliki JSON (`odgovor` in `razkriti_namigi`). Koda preveri, ali je oseba ta namig sploh smela povedati, in šele nato ga vpiše v beležko.

## Skica delovanja
```
 Igralec (brskalnik)                 Strežnik (Python/Flask)                        AI (Gemini)
 ┌──────────────┐  vprašanje   ┌──────────────────────────────────┐  navodila za   ┌───────────┐
 │ izbere osebo │ ───────────▶ │ 1. odstrani osebne podatke       │  to osebo +    │ odgovori  │
 │ vpraša /     │              │ 2. sestavi navodila samo iz      │  zgodovina     │ v vlogi   │
 │ pokaže dokaz │              │    podatkov te osebe             │ ─────────────▶ │ (JSON)    │
 │              │ ◀─────────── │ 3. preveri namige, posodobi      │ ◀───────────── │           │
 │ beležka      │  odgovor +   │    beležko (resnica na strežniku)│                └───────────┘
 │ obtožba      │  nov dokaz   │ 4. ob napaki prijazno sporočilo  │
 └──────────────┘              └──────────────────────────────────┘
```

## Varnost in zasebnost
API ključ je v datoteki `.env` (ni na GitHubu). Igra ne snema glasu ali slik. Pred pošiljanjem v AI odstrani e-pošto, telefonske številke in EMŠO. Na zaslonu je ves čas opozorilo, da se AI lahko moti. Ob izpadu AI igra ne pade, ampak pokaže prijazno sporočilo.

Skice vmesnika in potek igre: `docs/skice/wireframe.md`.
