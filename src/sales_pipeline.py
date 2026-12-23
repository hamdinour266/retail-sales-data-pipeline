import csv
from pathlib import Path


def lire_csv(chemin: Path, delim: str = ",") -> list[dict]:
    with open(chemin, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=delim))


def ca_par(ventes: list[dict], champ: str) -> dict[str, float]:
    acc: dict[str, float] = {}
    for v in ventes:
        cle = v[champ].strip()
        acc[cle] = acc.get(cle, 0.0) + float(v["montant"])
    return acc


def compter_par(ventes: list[dict], champ: str) -> dict[str, int]:
    acc: dict[str, int] = {}
    for v in ventes:
        cle = v[champ].strip()
        acc[cle] = acc.get(cle, 0) + 1
    return acc


def top_produits(ventes: list[dict], n: int = 10) -> list[tuple[str, float]]:
    ca = ca_par(ventes, "libelle")
    return sorted(ca.items(), key=lambda item: item[1], reverse=True)[:n]


def nettoyer_client(client: dict) -> tuple[bool, dict | None, str]:
    nom = (client.get("nom") or "").strip().title()
    email = (client.get("email") or "").strip().lower()
    ville = (client.get("ville") or "").strip().title()
    code_client = (client.get("code_client") or "").strip()

    if not code_client or not nom:
        return False, None, "code_client ou nom vide"
    if "@" not in email:
        return False, None, "email invalide"

    return True, {
        "code_client": code_client,
        "nom": nom,
        "email": email,
        "ville": ville,
    }, "OK"


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    ventes = lire_csv(base_dir / "data" / "reference" / "ventes.csv", delim=",")

    ca_total = sum(float(v["montant"]) for v in ventes)
    tickets_distincts = len({v["ticket"] for v in ventes})
    panier_moyen = ca_total / tickets_distincts if tickets_distincts else 0.0

    ca_region = ca_par(ventes, "region")
    ca_mois = ca_par(ventes, "mois")
    ca_cat = ca_par(ventes, "categorie")

    print(f"Lignes ventes : {len(ventes)}")
    print(f"CA total : {ca_total:.2f} TND")
    print(f"Tickets distincts : {tickets_distincts}")
    print(f"Panier moyen : {panier_moyen:.2f} TND")
    print("CA par région :", {k: round(v, 2) for k, v in ca_region.items()})
    print("CA par mois :", {k: round(v, 2) for k, v in sorted(ca_mois.items())})
    print("CA par catégorie :", {k: round(v, 2) for k, v in ca_cat.items()})
    print("Top 3 produits :", [(k, round(v, 2)) for k, v in top_produits(ventes, 3)])


if __name__ == "__main__":
    main()