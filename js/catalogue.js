const listeProduits = document.getElementById("liste-produits");
const filtre = document.getElementById("filtre");
const recherche = document.getElementById("recherche");
let tousLesProduits = [];

function echapperHtml(valeur) {
  return String(valeur)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function normaliserTexte(texte) {
  return String(texte)
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim();
}

function afficherProduits(produits) {
  if (!listeProduits) return;
  listeProduits.innerHTML = produits
    .map(
      (p) => `
      <article class="carte-produit">
        <h3>${echapperHtml(p.nom)}</h3>
        <p class="artisan">${echapperHtml(p.artisan)} · ${echapperHtml(p.origine)}</p>
        <p>${echapperHtml(p.description)}</p>
        <p class="prix">${echapperHtml(p.prix)} DT TTC · ${p.stock > 0 ? "en stock" : "rupture"}</p>
      </article>`
    )
    .join("");
}

function filtrerProduits(produits, critere, terme) {
  const rechercheTexte = normaliserTexte(terme);
  return produits.filter((p) => {
    const categorieOk = critere === "toutes" || p.categorie === critere;
    const nomOk = rechercheTexte === "" || normaliserTexte(p.nom).includes(rechercheTexte);
    return categorieOk && nomOk;
  });
}

function appliquerFiltres() {
  const terme = recherche ? recherche.value : "";
  afficherProduits(filtrerProduits(tousLesProduits, filtre.value, terme));
}

fetch("data/produits.json")
  .then((reponse) => reponse.json())
  .then((produits) => {
    tousLesProduits = produits;
    afficherProduits(produits);
  })
  .catch(() => {
    if (listeProduits) listeProduits.innerHTML = "<p>Impossible de charger le catalogue.</p>";
  });

if (filtre) filtre.addEventListener("change", appliquerFiltres);
if (recherche) recherche.addEventListener("input", appliquerFiltres);
