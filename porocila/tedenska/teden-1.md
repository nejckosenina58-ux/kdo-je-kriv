# Tedensko poročilo – teden 1 (izbira teme, analiza, načrtovanje)

**Obdobje:** 16. 11. – 22. 11. 2026 · **Pripravil:** Žiga Korez (skrbnik dokumentacije)

## Izbrana tema
E – lastna ideja: detektivska igra »Kdo je kriv?«. Igralec zasliši osumljence, ki jih igra AI, in poišče krivca za izginulo ovojnico z maturitetnimi nalogami. Ker gre za lastno idejo, potrebujemo odobritev mentorja do konca tedna. _Status: odobreno dne ___ / čaka._

## Utemeljitev izbire AI
Preizkusili smo tri storitve. Vse tri so v kodi še vedno podprte (`igra/ai.py`), zato jih lahko zamenjamo z enim ključem v `.env`. Ocene hitrosti in kakovosti vpiše razvijalec AI po meritvah (_izmerjeno_):

| Merilo | Anthropic Claude (API) | Google Gemini (API) | xAI Grok (API) |
|---|---|---|---|
| Slovenščina in igranje vloge | _ocena_ | _ocena_ | xAI Grok: _ocena_ |
| Drži se navodil (ne izda skrivnosti) | _ocena_ | _ocena_ | _ocena_ |
| Odgovor v obliki JSON | da, vgrajeno (`output_config.format`) | da (`response_format` z `json_schema`) | da (`response_format` z `json_schema`) |
| Hitrost odgovora | _s_ | _s_ | _s_ |
| Cena / brezplačna kvota | plačljivo po porabi | brezplačen paket (približno 20 zahtev na dan za vsak model) | plačljivo po porabi |
| Zasebnost | podatki gredo v oblak | podatki gredo v oblak | podatki gredo v oblak |

**Izbira: Google Gemini** (`gemini-flash-latest`). Edini ima brezplačen paket, kar je za šolski projekt odločilno, podpira odgovor v obliki JSON po shemi in dobro govori slovensko. Slabost je dnevna omejitev zahtev, zato koda uporablja seznam več modelov (`GEMINI_MODEL`) in ob porabljeni kvoti preklopi na naslednjega. Claude in Grok ostajata rezervi. Demo način brez AI smo 17. 11. odstranili, ker AI mora biti bistveni del igre. Lokalnega modela (Ollama) nismo preizkusili _(razvijalec AI dopiše razlog in preveri ta odstavek)_.

## Sklepi uvodnega sestanka
- Vloge: Nace Gantar – AI, Nejc Košenina – vmesnik, Žiga Korez – dokumentacija in testiranje.
- Resnico primera hrani koda, AI dobi samo podatke svoje vloge.
- Spletni vmesnik (Flask in HTML), brez dodatne strojne opreme.

## Opravljeno
- [x] repozitorij na GitHubu
- [ ] mentor dodan kot sodelavec _(preveri: Settings → Collaborators)_
- [ ] odobritev lastne ideje (tema E) s strani mentorja
- [x] struktura map, `.env.example`, `.gitignore`, osnutek README
- [x] specifikacija na 1 stran (`docs/specifikacija.md`)
- [x] skica vmesnika (`docs/skice/wireframe.md`)
- [x] preizkus vsaj dveh AI storitev (Claude, Grok, Gemini)

## Načrt za teden 2
- AI: izboljšati navodila za osumljence in preveriti, da nihče ne izda skrivnosti pred časom (vsaj 20 poskusov »zvijačnih« vprašanj).
- Vmesnik: dokončati beležko z dokazi in gumb »Pokaži«, prilagoditi videz za telefon.
- Dokumentacija: seznam testnih primerov (`testi/testni-primeri.md`), osnutek poglavij priročnika.
