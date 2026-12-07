"""
Aktualizuje plik polecam.json na podstawie arkusza z artykułami.

Jak użyć:
  1. W arkuszu Google otwórz zakładkę „Artykuły”,
     potem Plik > Pobierz > Wartości rozdzielane przecinkami (.csv).
  2. Uruchom:  python3 narzedzia/polecam.py ścieżka/do/pobranego.csv
  3. Skrypt dopisze nowe teksty z oceną 4 lub 5 do polecam.json.
     Tłumaczenia notatek (en, de) wpisz w polecam.json ręcznie
     albo poproś Claude'a. Dopóki ich nie ma, strona pokaże notatkę po polsku.

Kolumny arkusza (stałe):
  B Dziedzina, C Tytuł, D Źródło, N Data przeczytania,
  O Moja ocena (1–5), P Notatki
"""
import csv
import json
import sys
from pathlib import Path

PLIK = Path(__file__).resolve().parent.parent / "polecam.json"
B, C, D, N, O, P = 1, 2, 3, 13, 14, 15   # numery kolumn (A = 0)


def main(sciezka_csv):
    stare = json.loads(PLIK.read_text(encoding="utf-8")) if PLIK.exists() else []
    po_tytule = {a["tytul"]: a for a in stare}

    nowe = []
    with open(sciezka_csv, encoding="utf-8") as f:
        wiersze = list(csv.reader(f))
    for w in wiersze[1:]:                      # pomijamy nagłówek
        w = w + [""] * (P + 1 - len(w))
        if w[O].strip() not in ("4", "5"):
            continue                           # tylko oceny 4 i 5
        tytul = w[C].strip()
        poprzedni = po_tytule.get(tytul, {})
        notatka = dict(poprzedni.get("notatka", {}))
        notatka["pl"] = w[P].strip()           # polska notatka zawsze z arkusza
        nowe.append({
            "tytul": tytul,
            "zrodlo": w[D].strip(),
            "dziedzina": w[B].strip(),
            "przeczytane": w[N].strip(),
            "notatka": notatka,
        })

    nowe.sort(key=lambda a: a["przeczytane"], reverse=True)   # najnowsze na górze
    PLIK.write_text(json.dumps(nowe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    bez = [a["tytul"] for a in nowe if not a["notatka"].get("en") or not a["notatka"].get("de")]
    print(f"Zapisano {len(nowe)} tekstów do {PLIK.name}.")
    if bez:
        print("Brakuje tłumaczeń notatki (en/de) dla:")
        for t in bez:
            print("  -", t)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Użycie: python3 narzedzia/polecam.py artykuly.csv")
        sys.exit(1)
    main(sys.argv[1])
