"""Samodejni testi delov igre, ki ne potrebujejo pravega AI.

Zagon (iz korenske mape projekta):  python -m pytest testi -v

Klic AI je v testih zamenjan z lažnim (monkeypatch), zato testi ne porabijo kvote
in delujejo brez internetne povezave in brez ključa.
"""

import copy
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import app as aplikacija  # noqa: E402  (najprej: app naloži .env, fiksture nato ključe odstranijo)
from igra import ai, generator  # noqa: E402
from igra.ai import AINapaka, odstrani_osebne_podatke  # noqa: E402
from igra.prompti import sestavi_navodila  # noqa: E402
from igra.stanje import Igra  # noqa: E402
from igra.zgodba import privzeta_zgodba  # noqa: E402


# --- pomožno ---------------------------------------------------------------------
@pytest.fixture
def brez_kljuca(monkeypatch):
    for k in ("GEMINI_API_KEY", "XAI_API_KEY", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(k, raising=False)


@pytest.fixture
def lazen_ai(monkeypatch):
    """Nastavi lažen ključ in zamenja klic AI. Vrne seznam, v katerega testi vpišejo odgovore."""
    monkeypatch.setenv("GEMINI_API_KEY", "testni-kljuc")
    odgovori = []
    poslano = []

    def lazen_klic(sistem, sporocila, shema, **kw):
        poslano.append({"sistem": sistem, "sporocila": copy.deepcopy(sporocila)})
        o = odgovori.pop(0)
        if isinstance(o, Exception):
            raise o
        return o

    monkeypatch.setattr(ai, "klic_json", lazen_klic)
    return odgovori, poslano


@pytest.fixture
def odjemalec():
    aplikacija.app.config["TESTING"] = True
    return aplikacija.app.test_client()


def json_odgovor(besedilo, namigi=()):
    return json.dumps({"odgovor": besedilo, "razkriti_namigi": list(namigi)})


# --- zasebnost -------------------------------------------------------------------
def test_odstrani_eposto():
    assert "[e-pošta odstranjena]" in odstrani_osebne_podatke("pišite na ana.novak@gmail.com")
    assert "@" not in odstrani_osebne_podatke("pišite na ana.novak@gmail.com")


def test_odstrani_telefon():
    for tel in ("041 123 456", "+386 41 123 456", "041-123-456"):
        assert "[telefon odstranjen]" in odstrani_osebne_podatke(f"kličite {tel}"), tel


def test_odstrani_emso():
    assert "[številka odstranjena]" in odstrani_osebne_podatke("EMŠO 0101006500006")


def test_navadno_besedilo_ostane():
    assert odstrani_osebne_podatke("Kje si bil ob 13.30?") == "Kje si bil ob 13.30?"


# --- logika igre -------------------------------------------------------------------
def test_izmisljen_namig_ne_pride_v_belezko():
    igra = Igra()
    # Tim sme povedati N3 in N4, ne pa N9 (priznanje krivke)
    assert igra.dodaj_namige("tim", ["N9", "N99", "N3"]) == ["N3"]
    assert [n["id"] for n in igra.belezka()] == ["N3"]


def test_skrivnost_se_odklene_samo_s_pravimi_dokazi():
    igra = Igra()
    assert igra.odklenjene_skrivnosti("vesna") == []
    igra.pokazani["vesna"].add("N4")
    assert igra.odklenjene_skrivnosti("vesna") == []          # manjka še N5
    igra.pokazani["vesna"].add("N5")
    assert len(igra.odklenjene_skrivnosti("vesna")) == 1
    assert "N9" in igra.dovoljeni_namigi("vesna")


def test_navodila_ne_izdajo_krivca():
    igra = Igra()
    for oseba in igra.osumljenci:
        navodila = sestavi_navodila(igra, oseba)
        assert "škatlo za odpis" not in navodila                # resnica krivke ni v navodilih
        assert "Krivka" not in navodila and "krivec" not in navodila.lower()


def test_resnica_pride_v_navodila_po_odklepu():
    igra = Igra()
    igra.pokazani["vesna"].update({"N4", "N5"})
    assert "škatlo za odpis" in sestavi_navodila(igra, "vesna")


def test_klasicni_primer_je_resljiv():
    igra = Igra()
    najdeni = {n for o in igra.osumljenci.values() for n in o["dejstva"]}
    spremenjeno = True
    while spremenjeno:
        spremenjeno = False
        for o in igra.osumljenci.values():
            for s in o["skrivnosti"]:
                if s["nov_namig"] and s["nov_namig"] not in najdeni and set(s["odklene"]) <= najdeni:
                    najdeni.add(s["nov_namig"])
                    spremenjeno = True
    assert najdeni == set(igra.namigi)


def test_obtozba():
    igra = Igra()
    r = igra.obtozi("tim")
    assert r["pravilno"] is False and r["krivec"] == "Vesna Hribar" and igra.konec
    assert Igra().obtozi("vesna")["pravilno"] is True


# --- preverjanje primera, ki ga izmisli AI ---------------------------------------------
def veljaven_ai_primer():
    """Primer v obliki, kot ga vrne AI (SHEMA_PRIMERA)."""
    z = privzeta_zgodba()
    osumljenci = []
    for oid, o in z["osumljenci"].items():
        s = o["skrivnosti"][0]
        osumljenci.append({
            "id": oid, "ime": o["ime"], "vloga": o["vloga"], "znacaj": o["znacaj"], "alibi": o["alibi"],
            "dejstva": [{"namig": n, "besedilo": b} for n, b in o["dejstva"].items()],
            "skrivnost": {"namig_prikrivanja": s["namig_prikrivanja"], "odklene": s["odklene"],
                          "resnica": s["resnica"], "nov_namig": s["nov_namig"] or ""},
        })
    p = z["primer"]
    return {**{k: p[k] for k in ("naslov", "kraj", "dogodek", "uvod", "razplet", "krivec")},
            "kljucni_namigi": p["kljucni_namigi"],
            "namigi": [{"id": n, "besedilo": b} for n, b in z["namigi"].items()],
            "osumljenci": osumljenci}


def test_generator_sprejme_veljaven_primer():
    rez = generator._preveri(veljaven_ai_primer())
    assert rez["primer"]["krivec"] == "vesna" and len(rez["osumljenci"]) == 4


def test_generator_zavrne_neresljiv_primer():
    p = veljaven_ai_primer()
    p["osumljenci"][3]["skrivnost"]["odklene"] = ["N4", "N9"]   # N9 dobiš šele od Vesne same
    with pytest.raises(ValueError):
        generator._preveri(p)


def test_generator_popravi_namig_z_dvema_lastnikoma():
    p = veljaven_ai_primer()
    p["osumljenci"][0]["dejstva"].append({"namig": "N3", "besedilo": "tudi Bojan ve za N3"})
    rez = generator._preveri(p)
    lastniki = [k for k, o in rez["osumljenci"].items() if "N3" in o["dejstva"]]
    assert len(lastniki) == 1                                   # podvojeno dejstvo je odstranjeno


def test_generator_popravi_namig_dejstvo_in_priznanje_iste_osebe():
    """Napaka s slike: »namig N8 ima dva lastnika (o1 in o1)«."""
    p = veljaven_ai_primer()
    p["osumljenci"][2]["dejstva"].append({"namig": "N5", "besedilo": "knjižnica je bila zaprta"})  # N5 je Timovo priznanje
    rez = generator._preveri(p)
    assert "N5" not in rez["osumljenci"]["tim"]["dejstva"]
    assert rez["osumljenci"]["tim"]["skrivnosti"][0]["nov_namig"] == "N5"


def test_generator_spol_in_starost():
    p = veljaven_ai_primer()
    p["osumljenci"][3]["spol"], p["osumljenci"][3]["starost"] = "z", 44
    o = generator._preveri(p)["osumljenci"]["vesna"]
    assert o["spol"] == "z" and o["starost"] == 44


def test_generator_ob_napaki_ai_popravi(monkeypatch):
    odgovori = [json.dumps({"napacno": True}), json.dumps(veljaven_ai_primer())]
    monkeypatch.setattr(generator, "klic_json", lambda *a, **k: odgovori.pop(0))
    assert generator.ustvari_primer()["primer"]["naslov"] == "Izginula ovojnica"


# --- obravnava napak AI --------------------------------------------------------------
def test_prazen_odgovor_ai(lazen_ai):
    odgovori, _ = lazen_ai
    odgovori.append("")
    with pytest.raises(AINapaka):
        ai.odgovori(Igra(), "tim", "Kaj si videl?")


def test_neveljaven_json_se_pokaze_kot_besedilo(lazen_ai):
    odgovori, _ = lazen_ai
    odgovori.append("Nič nisem videl.")
    besedilo, novi = ai.odgovori(Igra(), "tim", "Kaj si videl?")
    assert besedilo == "Nič nisem videl." and novi == []


def test_osebni_podatki_ne_gredo_v_ai(lazen_ai):
    odgovori, poslano = lazen_ai
    odgovori.append(json_odgovor("Ne poznam te osebe."))
    ai.odgovori(Igra(), "tim", "Ali poznaš ana.novak@gmail.com, tel. 041 123 456?")
    vsebina = poslano[0]["sporocila"][-1]["content"]
    assert "@" not in vsebina and "041" not in vsebina


def test_brez_kljuca_prijazna_napaka(brez_kljuca):
    with pytest.raises(AINapaka, match="GEMINI_API_KEY"):
        ai.klic_json("x", [], {}, ime_sheme="x", kdo="Tim")


# --- spletni API -----------------------------------------------------------------------
def test_api_nova_igra_brez_kljuca(brez_kljuca, odjemalec):
    r = odjemalec.post("/api/nova-igra", json={})
    d = r.get_json()
    assert r.status_code == 200 and d["ai"] is False and len(d["osumljenci"]) == 4


def test_api_vprasaj_brez_kljuca_ne_pade(brez_kljuca, odjemalec):
    igra = odjemalec.post("/api/nova-igra", json={}).get_json()["igra"]
    r = odjemalec.post("/api/vprasaj", json={"igra": igra, "oseba": "tim", "besedilo": "Živjo"})
    assert r.status_code == 503 and "GEMINI_API_KEY" in r.get_json()["napaka"]


def test_api_izpad_povezave_ne_pade(lazen_ai, odjemalec):
    odgovori, _ = lazen_ai
    igra = odjemalec.post("/api/nova-igra", json={"klasicna": True}).get_json()["igra"]
    odgovori.append(AINapaka("Ni povezave z AI storitvijo. Preverite internetno povezavo in poskusite znova."))
    r = odjemalec.post("/api/vprasaj", json={"igra": igra, "oseba": "tim", "besedilo": "Kaj si videl?"})
    assert r.status_code == 503 and "povezave" in r.get_json()["napaka"]
    # po napaki igra teče naprej
    odgovori.append(json_odgovor("Videl sem hišnika.", ["N3"]))
    r = odjemalec.post("/api/vprasaj", json={"igra": igra, "oseba": "tim", "besedilo": "Kaj si videl?"})
    assert r.status_code == 200 and r.get_json()["novi"][0]["id"] == "N3"


def test_api_nepricakovana_napaka_ne_pade(lazen_ai, odjemalec):
    odgovori, _ = lazen_ai
    igra = odjemalec.post("/api/nova-igra", json={"klasicna": True}).get_json()["igra"]
    odgovori.append(RuntimeError("nekaj čisto nepričakovanega"))
    r = odjemalec.post("/api/vprasaj", json={"igra": igra, "oseba": "tim", "besedilo": "Živjo"})
    assert r.status_code == 500 and "nepričakovane" in r.get_json()["napaka"]


def test_api_pokazi_samo_dokaz_iz_belezke(lazen_ai, odjemalec):
    igra = odjemalec.post("/api/nova-igra", json={"klasicna": True}).get_json()["igra"]
    r = odjemalec.post("/api/pokazi", json={"igra": igra, "oseba": "vesna", "namig": "N4"})
    assert r.status_code == 400


def test_api_neuspel_nov_primer_igra_klasicnega(lazen_ai, odjemalec, monkeypatch):
    monkeypatch.setattr(aplikacija, "ustvari_primer",
                        lambda: (_ for _ in ()).throw(AINapaka("AI ni uspel sestaviti primera.")))
    d = odjemalec.post("/api/nova-igra", json={}).get_json()
    assert d["naslov"] == "Izginula ovojnica" and "klasični primer" in d["opozorilo"]
    assert "ni uspel" in d["opozorilo"] and "(" not in d["opozorilo"]   # brez tehničnih podrobnosti


def test_api_po_obtozbi_igra_konec(brez_kljuca, odjemalec):
    igra = odjemalec.post("/api/nova-igra", json={}).get_json()["igra"]
    assert odjemalec.post("/api/obtozi", json={"igra": igra, "oseba": "vesna"}).get_json()["pravilno"]
    r = odjemalec.post("/api/obtozi", json={"igra": igra, "oseba": "tim"})
    assert r.status_code == 400
