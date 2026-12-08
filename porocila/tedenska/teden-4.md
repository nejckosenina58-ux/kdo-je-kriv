# Tedensko poročilo – teden 4 (dokončanje, varnost in zasebnost, priročnik)

**Obdobje:** 7. 12. – 13. 12. 2026 · **Pripravil:** Žiga Korez

## Odločitve glede varnosti in zasebnosti
| Tema | Odločitev | Kje v kodi / dokaz |
|---|---|---|
| API ključi | Samo v `.env` (v `.gitignore`) oziroma v spremenljivkah okolja na Renderju. | `.gitignore`, `.env.example` |
| Ključi v zgodovini | Preiskali smo `git log -p --all` za vzorce ključev (`AIza`, `sk-ant`, `xai-`): ni zadetkov (8. 12. 2026). | testni primer T34 |
| Osebni podatki v AI | Pred pošiljanjem se odstranijo e-pošta, telefonske številke in EMŠO. V AI gre samo vprašanje in opis vloge izmišljene osebe. | `odstrani_osebne_podatke()` v `igra/ai.py`, testi T30–T32 |
| Dolžina vprašanja | Največ 500 znakov (vmesnik in strežnik). | `templates/index.html`, `igra/ai.py` |
| Shranjevanje | Pogovori so samo v pomnilniku, ne na disku. Ni prijave, ni piškotkov za sledenje. Glas in slike se ne snemajo. | `app.py` (`IGRE`) |
| Opozorilo uporabniku | Na vrhu zaslona je ves čas: »Osumljence igra umetna inteligenca, ki se lahko moti …« | `templates/index.html` |
| Rešitev ne uide | AI ne pozna krivca, dokler koda ne odklene skrivnosti; beležko vodi koda. | `igra/prompti.py`, `igra/stanje.py`, testi T4–T6 |
| Napake AI | Igra ne pade, uporabnik dobi prijazno sporočilo. | testi T20–T25 |

## Opravljeno
- Samodejni testi `testi/test_igra.py` (25 testov, vsi uspešni 8. 12. 2026).
- Uporabniški priročnik, vseh 8 poglavij: `docs/prirocnik.pdf` (vir `docs/prirocnik.html`).
- Skice vmesnika: `docs/skice/wireframe.md`.
- Predloga za prijavo napak na GitHub Issues (`.github/ISSUE_TEMPLATE/napaka.md`).

## Še odprto
- Ponovna objava na Renderju (glej znane težave v tednu 3).
- Ročni testi s pravim AI (testni primeri s statusom ⏳).
- Zaslonski posnetki v priročniku so posneti na lokalni različici; po objavi jih zamenjajte s posnetki pravega pogovora z AI.
