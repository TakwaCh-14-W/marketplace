"""Fonctions métier partagées du marketplace Souk Nour."""
from __future__ import annotations

import re
import unicodedata
from typing import Iterable


def normaliser(texte: str) -> str:
    """Retire accents et majuscules pour comparer des noms de produits."""
    decompose = unicodedata.normalize("NFD", texte)
    sans_accents = "".join(c for c in decompose if unicodedata.category(c) != "Mn")
    return sans_accents.lower().strip()


def filtrer_produits(produits: Iterable[dict], categorie: str = "toutes", recherche: str = "") -> list[dict]:
    """Filtre les produits par catégorie et par nom, sans tenir compte des accents."""
    terme = normaliser(recherche)
    resultat = []
    for p in produits:
        if categorie not in ("", "toutes") and p.get("categorie") != categorie:
            continue
        if terme and terme not in normaliser(p.get("nom", "")):
            continue
        resultat.append(p)
    return resultat


def valider_email(courriel: str) -> bool:
    """Vérifie la présence d'une partie locale, d'une arobase et d'un domaine complet."""
    return bool(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", courriel.strip()))


def calculer_total_panier(lignes: Iterable[dict]) -> float:
    """Calcule le total TTC d'un panier à partir des prix et quantités."""
    total = 0.0
    for ligne in lignes:
        total += ligne.get("prix", 0) * ligne.get("quantite", 0)
    return round(total, 2)


def est_disponible(stock: int) -> bool:
    """Indique si un produit est encore en stock."""
    return stock > 0
