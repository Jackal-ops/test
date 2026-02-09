"""Exercice 2 - Partie 1

Demande une année, une région et un fournisseur, puis affiche la consommation totale
correspondante à partir du fichier CSV "Conso électrique.csv".
"""

from __future__ import annotations

import csv
from pathlib import Path

CSV_PATH = Path("Conso électrique.csv")

YEAR_KEYS = {"annee", "année", "year"}
REGION_KEYS = {"region", "région"}
SUPPLIER_KEYS = {"fournisseur", "provider", "supplier"}
CONSO_KEYS = {
    "consommation",
    "conso",
    "consommation_totale",
    "consommation totale",
    "consommation (mw)",
    "conso (mw)",
    "consommation_mw",
}


def normalize_header(name: str) -> str:
    return name.strip().lower()


def pick_key(headers: list[str], candidates: set[str]) -> str | None:
    for header in headers:
        if normalize_header(header) in candidates:
            return header
    return None


def parse_number(raw: str) -> float:
    cleaned = raw.strip().replace(" ", "").replace(",", ".")
    return float(cleaned)


def main() -> None:
    if not CSV_PATH.exists():
        print(
            "Fichier introuvable : 'Conso électrique.csv'. "
            "Place le fichier dans ce dossier ou ajuste CSV_PATH."
        )
        return

    annee = input("Année > ").strip()
    fournisseur = input("Fournisseur > ").strip()
    region = input("Region > ").strip()

    total = 0.0

    with CSV_PATH.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            print("Le fichier CSV ne contient pas d'en-têtes.")
            return

        headers = list(reader.fieldnames)
        year_key = pick_key(headers, YEAR_KEYS)
        region_key = pick_key(headers, REGION_KEYS)
        supplier_key = pick_key(headers, SUPPLIER_KEYS)
        conso_key = pick_key(headers, CONSO_KEYS)

        missing = [
            name
            for name, key in (
                ("année", year_key),
                ("région", region_key),
                ("fournisseur", supplier_key),
                ("consommation", conso_key),
            )
            if key is None
        ]
        if missing:
            print(
                "Colonnes manquantes dans le CSV : "
                f"{', '.join(missing)}. En-têtes trouvés : {headers}"
            )
            return

        for row in reader:
            if (
                row.get(year_key, "").strip() == annee
                and row.get(region_key, "").strip().lower() == region.lower()
                and row.get(supplier_key, "").strip().lower() == fournisseur.lower()
            ):
                try:
                    total += parse_number(row.get(conso_key, "0"))
                except ValueError:
                    continue

    print(
        f"Durant l'année {annee} la région {region} a consommé "
        f"{total} MW auprès du fournisseur {fournisseur}"
    )


if __name__ == "__main__":
    main()
