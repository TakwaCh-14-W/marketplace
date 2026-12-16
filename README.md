# Souk Nour — Marketplace d'artisanat tunisien

Marketplace statique présentée dans le cadre du module **Gestion de Projet & Travail Collaboratif**.
Elle propose une page d'accueil, un catalogue de produits artisanaux filtrable, un formulaire de contact et le calcul du panier.

## Équipe

- **Takwa Chammakhi** — Product Owner et développement (compte GitHub `TakwaCh-14-W`)
- **baguettefezda** (compte GitHub `baguettefezda`) — Scrum Master et revue de code

## Prérequis

- Python 3.10 ou plus récent (serveur local et tests unitaires)
- Un navigateur web récent

## Lancer le site en local

Le catalogue charge `data/produits.json` avec `fetch()` : les pages doivent être servies par un serveur HTTP (ouvrir `produits.html` directement en fichier local est bloqué par le navigateur).

```bash
python3 -m http.server 8000
```

Ouvrir ensuite <http://localhost:8000> dans le navigateur.

## Lancer les tests

```bash
python3 -m unittest discover -s tests -v
```

## Structure du projet

- `index.html` — page d'accueil
- `produits.html` — catalogue des produits
- `contact.html` — formulaire de contact artisan
- `css/style.css` — feuille de style commune
- `js/` — logique du catalogue, du formulaire et du panier
- `data/produits.json` — données des 6 produits
- `outils.py` — fonctions métier (filtrage, validation, panier)
- `tests/` — tests unitaires Python

## Convention de commits

Les messages suivent **Conventional Commits** : `type(portée): sujet`, avec un sujet à l'impératif, en minuscules, sans point final et de moins de 60 caractères.
Types utilisés : `feat`, `fix`, `refactor`, `style`, `docs`, `test`, `chore`.
