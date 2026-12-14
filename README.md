# Kdo je kriv? – detektivska igra z AI osumljenci

Šolski projekt (6 tednov). Igralec zasliši štiri osumljence, ki jih igra jezikovni model, zbira dokaze in obtoži krivca.
Navodila za igralce brez tehničnega znanja so v uporabniškem priročniku ([`docs/prirocnik.pdf`](docs/prirocnik.pdf)). Ta README je namenjen razvijalcem.

## Ekipa
| Vloga | Ime |
|---|---|
| Razvijalec AI rešitve | _Nace Gantar_ |
| Razvijalec vmesnika | _Nejc Košenina_ |
| Skrbnik dokumentacije in testiranja | _Žiga Korez_ |
| Mentor | _Prof. Matic Holobar_ |

## Hiter zagon (razvojno okolje)
Potrebujete Python 3.10 ali novejšega.

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env        # Linux/macOS: cp .env.example .env
```
V `.env` vpišite svoj `GEMINI_API_KEY` (brezplačen ključ: https://aistudio.google.com/apikey). Vse osumljence igra AI (privzeto Google Gemini, seznam modelov v `GEMINI_MODEL`; podprta sta tudi Grok z `XAI_API_KEY` in Claude z `ANTHROPIC_API_KEY`), zato igra brez ključa ne deluje – vmesnik takrat pokaže rdeč trak »AI ni povezan«.

### Objava na Renderju (pravi AI)
V Render → *Environment* dodajte `GEMINI_API_KEY` (spremenljivko `AI_PONUDNIK` lahko izbrišete, ni več v uporabi). Nato *Manual Deploy*. Če je na strani rdeč trak »AI ni povezan«, ključ ni nastavljen.

```bash
python app.py
```
Nato odprite http://localhost:5000.
Public domena: https://kdo-je-kriv.onrender.com/

## Struktura
```
app.py               Flask strežnik in API (/api/nova-igra, /api/vprasaj, /api/pokazi, /api/obtozi)
igra/zgodba.py       klasični primer »Izginula ovojnica« (osumljenci, dokazi, krivec)
igra/generator.py    AI za vsako igro izmisli nov primer; koda preveri, da je rešljiv
gunicorn.conf.py     nastavitve za Render (daljša časovna omejitev za ustvarjanje primera)
igra/stanje.py       stanje igre: beležka, pokazani dokazi, odklepanje skrivnosti, obtožba
igra/prompti.py      sestavi navodila (system prompt) samo iz podatkov ene osebe
igra/ai.py           klic Gemini / Grok (OpenAI-združljiv API) ali Claude API, strukturiran JSON odgovor, obravnava napak
templates/index.html spletni vmesnik (HTML + JS, brez knjižnic)
docs/                specifikacija, priročnik (PDF in HTML vir), skice, zaslonski posnetki, povzetek AI, predstavitev
porocila/            dnevna in tedenska poročila, dnevnik uporabe AI
testi/               samodejni testi (test_igra.py), testni primeri, testiranje z uporabniki
.github/             predloge za Issues in pull requeste
```

## Testiranje
```bash
pip install pytest
python -m pytest testi -v
```
Samodejni testi (`testi/test_igra.py`) preverijo logiko igre, preverjanje primerov od AI, obravnavo napak AI in odstranjevanje osebnih podatkov. Klic AI je v testih zamenjan z lažnim, zato ne potrebujejo ključa ali interneta. Ročni testni primeri z rezultati so v `testi/testni-primeri.md`, testiranje z uporabniki v `testi/testiranje-z-uporabniki.md`. Napake beležimo v GitHub Issues (predloga *Napaka*).

## Dokumentacija
| Dokument | Pot |
|---|---|
| Specifikacija (1 stran) | `docs/specifikacija.md` |
| Skice vmesnika in potek igre | `docs/skice/wireframe.md` |
| Uporabniški priročnik | `docs/prirocnik.pdf` (vir: `docs/prirocnik.html`) |
| Kje je AI delovala dobro in kje se je motila | `docs/ai-povzetek.md` |
| Načrt predstavitve | `docs/predstavitev.md` |
| Dnevna in tedenska poročila, dnevnik uporabe AI | `porocila/` |

PDF priročnika ponovno ustvarite z Chromom (ali v brskalniku: Natisni → Shrani kot PDF):
```bash
chrome --headless --no-pdf-header-footer --print-to-pdf=docs/prirocnik.pdf docs/prirocnik.html
```

## Kako deluje AI del
1. `prompti.sestavi_navodila()` sestavi navodila za izbranega osumljenca: značaj, alibi, dejstva z oznakami (`[N3]`) in namig, da nekaj prikriva. Kdo je krivec, ne piše nikjer.
2. Ko igralec osumljencu pokaže vse dokaze, ki jih skrivnost zahteva (`odklene`), `Igra.odklenjene_skrivnosti()` vrne to skrivnost. Šele takrat gre njena resnica v navodila.
3. Model vrne JSON po shemi (Gemini in Grok: `response_format` z `json_schema`; Claude: `output_config.format`): `{"odgovor": "...", "razkriti_namigi": ["N3"]}`.
4. `Igra.dodaj_namige()` sprejme samo namige, ki jih ta oseba v tem trenutku sme razkriti. Če si model kaj izmisli, ne pride v beležko.

Nastavitve klica: `effort: "low"` (kratki pogovorni odgovori), časovna omejitev iz `AI_CASOVNA_OMEJITEV`, 1 ponovni poskus. Pri modelih, ki to podpirajo, je vklopljen strežniški nadomestni model ob zavrnitvi (`fallbacks: "default"`). Izklopite ga z `AI_NADOMESTNI_MODEL=0`.

## Obravnava napak
Vsaka napaka (časovna omejitev, ni povezave, napačen ključ, preveč zahtev, zavrnitev, prazen ali neveljaven odgovor) se v `igra/ai.py` pretvori v `AINapaka` s slovenskim sporočilom za igralca. Strežnik vrne kodo 503, vmesnik pa sporočilo pokaže v pogovoru. Igra ne pade.

## Varnost
- `.env` je v `.gitignore`. Ključev nikoli ne pišemo v kodo.
- `odstrani_osebne_podatke()` pred pošiljanjem v AI zamenja e-pošto, telefonske številke in EMŠO.
- Igra ne shranjuje pogovorov na disk. Ob ponovnem zagonu strežnika se izbrišejo.

## Delo z Gitom
- `main` vsebuje vedno delujočo različico. Vsak razvija na svoji veji (`ai/...`, `vmesnik/...`, `docs/...`).
- Vsaka sprememba gre v `main` prek pull requesta, ki ga pregleda še en član ekipe.
- Napake in naloge beležimo v GitHub Issues.

## Nov primer v vsaki igri
Gumb **Nov primer** od AI zahteva nov primer (naključen kraj in dogodek iz `igra/generator.py`). AI vrne JSON po shemi `SHEMA_PRIMERA`, `_preveri()` pa ga preveri: 4 osumljenci, vsak namig ima enega lastnika, skrivnosti se odklepajo z namigi drugih oseb, krivčevo priznanje je dosegljivo (koda simulira igralca). Če primer ni veljaven, AI dobi razlog in ga popravi (do 3 poskusi). Če ne uspe, se igra klasični primer z opozorilom. Gumb **Klasični primer** ali `ZGODBA=privzeta` v `.env` vedno igra »Izginula ovojnica«.

Manjše napake AI koda popravi sama, namesto da zavrže primer: če ima namig dva lastnika, ima priznanje prednost pred prosto povedanim dejstvom, podvojena dejstva pa se odstranijo. Ustvarjanje primera ni časovno omejeno: igra počaka, dokler AI ne odgovori (klasični primer se igra le, če AI vrne napako). `AI_CASOVNA_OMEJITEV` velja samo za odgovore osumljencev, in sicer za vse modele skupaj.

Za portrete AI pri vsakem osumljencu navede še `spol` in `starost`. Vmesnik iz njih in iz imena nariše portret (SVG v `templates/index.html`, funkcija `portret()`), zato ne potrebuje zunanjih slik in je isti osumljenec vedno enak. Opis primera je ves čas dosegljiv pod »📋 Opis primera« in v pasu nad pogovorom.

Celoten primer (tudi krivec) ostane na strežniku; vsak osumljenec v pogovoru dobi le svoje podatke.

**Omejitve brezplačnega Gemini paketa:** približno 20 zahtev na dan za vsak model. Zato `GEMINI_MODEL` vsebuje seznam modelov, ločen z vejicami: ko enemu poteče kvota ali je preobremenjen, igra uporabi naslednjega.

## Pisanje klasične zgodbe
Klasični primer spreminjate v `igra/zgodba.py`. Vsak namig v `NAMIGI` mora imeti točno enega lastnika: ali ga oseba pove prosto (v `dejstva`) ali je `nov_namig` neke skrivnosti. Vsaka skrivnost v `odklene` potrebuje namige, ki jih igralec lahko dobi pri **drugih** osebah, sicer igre ni mogoče rešiti.
