const CLE_PANIER = "souk-nour-panier";

function lirePanier() {
  try {
    return JSON.parse(localStorage.getItem(CLE_PANIER)) || [];
  } catch (erreur) {
    return [];
  }
}

function enregistrerPanier(lignes) {
  localStorage.setItem(CLE_PANIER, JSON.stringify(lignes));
  return lignes.length;
}

function ajouterAuPanier(produit, quantite = 1) {
  const lignes = lirePanier();
  const existante = lignes.find((ligne) => ligne.id === produit.id);
  if (existante) {
    existante.quantite += quantite;
  } else {
    lignes.push({ id: produit.id, nom: produit.nom, prix: produit.prix, stock: produit.stock, quantite });
  }
  return enregistrerPanier(lignes);
}
