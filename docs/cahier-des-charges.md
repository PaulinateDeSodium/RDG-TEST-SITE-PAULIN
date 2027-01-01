# Phase 03 validée — cahier des charges fonctionnel

Les [objectifs](objectifs.md) donnent la priorité aux clients locaux sur mobile.
Les six volets ci-dessous décrivent le résultat attendu. Seule l’alerte de retour
en stock reste conditionnelle. Les essais de recette se feront en environnement
isolé avec des données fictives et des services simulés.

## 3.1 · Demande de commande

Particuliers et professionnels composent leur panier, ajustent les quantités,
vérifient le total et choisissent « Envoyer ma demande de commande ». La demande
est sans engagement de paiement. Prénom, nom, téléphone, e-mail et commune sont
requis, le commentaire est libre et facultatif. Aucune adresse complète ni choix
de retrait ou de livraison à cette étape. Les exploitants conviennent ensuite
avec le client de la remise locale et du paiement. Aucune expédition ni paiement en ligne.

Dès l’enregistrement, réserver les quantités disponibles dans le stock partagé.
Créer une seule commande « Web » initialement non attribuée dans l’application.
Les deux exploitants peuvent reprendre le traitement à tout moment avec les
statuts habituels. Alerter les deux téléphones et envoyer un récapitulatif à
l’adresse commune. Sans réponse du client, les exploitants décident du délai.
Seule une annulation manuelle libère alors la réservation, immédiatement.

**Recette.** Deux demandes simultanées pour le dernier pot donnent une seule
réservation. Un double clic ou une reprise après coupure ne crée aucun doublon.
Un refus ne réserve rien et ne déclenche aucune alerte de nouvelle commande.
Deux annulations simultanées restituent les quantités une seule fois.

## 3.2 · Catalogue et disponibilité

Prévoir un dessin du pot remplaçable par une photo, le nom, la catégorie,
l’origine géographique, une description courte et quelques indications gustatives.
Afficher les formats, les prix publics, le prix au kilo quand applicable et les
informations alimentaires requises, notamment composition, allergènes et
conservation selon le produit.

**Recette.** Un changement de stock dans l’application se répercute automatiquement
sur le format concerné. Seuls « En stock » et « Rupture de stock » sont affichés.
Une référence épuisée reste visible sans possibilité d’ajout au panier.
Aucune quantité exacte ni mention de rareté.

**Option sous réserve de faisabilité, fiabilité et coût.** Sur demande explicite,
prévenir une seule fois par e-mail au retour du format choisi. Revérifier la
disponibilité avant envoi. Tester désinscription, doublons et suppression de
l’adresse liée à cette alerte après envoi, retrait ou expiration. Aucune prospection.

## 3.3 · Coffrets à composer

Le client choisit un format puis remplit le coffret avec les pots compatibles.
Il peut répéter un produit et mélanger miels et préparations. Aucun assortiment
imposé ni message cadeau. Le prix évolue selon les mêmes règles que dans
l’application et Supabase. Vérifier la parité sur des compositions identiques.

**Recette.** Trois pots identiques en coffret et un à l’unité mobilisent quatre
pots du même stock et une boîte du bon format. Si un élément manque, bloquer
l’envoi sans réservation partielle. À l’annulation, rendre les quatre pots et la
boîte disponibles. Une boîte épuisée bloque uniquement les coffrets qui en dépendent.

## 3.4 · Relation client

Aucun compte client ni suivi en ligne. Un seul accusé de réception par e-mail
rappelle le numéro de demande, les produits, la composition des coffrets, le total
et les coordonnées des exploitants. Il précise que la confirmation viendra lors
d’un prochain échange, sans imposer de canal. Le client contacte les exploitants
pour modifier ou annuler sa demande. Ils interviennent dans l’application.

**Recette.** Vérifier le récapitulatif et les moyens de contact par téléphone,
SMS et e-mail. Aucun changement de statut ne déclenche de courriel au client.
Une modification ajuste la réservation selon les disponibilités.

## 3.5 · Vitrine et contact

Présenter l’exploitation et son travail. Pour chaque point de vente, afficher
nom, photo autorisée, adresse, horaires, produits habituellement proposés,
itinéraire et site éventuel. Prévoir des actualités ponctuelles et des événements
qui disparaissent automatiquement une fois terminés. Exclure les avis clients
et les flux de réseaux sociaux.

**Recette.** Sur téléphone, trouver les deux numéros, joindre chaque exploitant,
ouvrir un SMS ou WhatsApp, retrouver l’e-mail commun et tester le formulaire
protégé contre le spam. Vérifier les assortiments distincts de deux boutiques
et le retrait d’un événement à son échéance.

## 3.6 · Administration et fermeture temporaire

Les deux exploitants ont des comptes individuels et les mêmes droits de gestion
du site. Combiner l’application et un espace privé accessible sur téléphone et
ordinateur. La phase 04 précisera la répartition des fonctions et les échanges.
Gérer sans code textes, médias, documents, catalogue, coffrets, points de vente,
événements, actualités, contacts, informations légales et messages temporaires.
Conserver la cohérence des prix, stocks et commandes avec l’application.

**Recette pour chacun des exploitants.**

- Créer et modifier une catégorie, une référence et un format. Les archiver puis
  les restaurer sans altérer l’historique. Refuser la suppression d’une fiche
  utilisée. Vérifier les liens puis demander confirmation pour supprimer une
  fiche inutilisée.
- Enregistrer un brouillon, prévisualiser, publier et restaurer une version.
  Signaler les modifications concurrentes avant écrasement. Tester la restauration
  des sauvegardes automatiques en environnement isolé.
- Suspendre puis rouvrir les demandes web. Pendant la fermeture, afficher un
  message personnalisable et garder la vitrine et le catalogue accessibles.
  Bloquer même l’envoi d’un panier déjà ouvert, sans modifier les commandes
  existantes ni leur stock réservé.

## Conditions avant activation

Appliquer la [charte](charte.md), le [guide de sécurité](securite.md) et le
[guide de conformité](conformite.md). Vérifier côté serveur les droits, quotas,
prix, quantités et réservations. Avant toute collecte, justifier les champs
obligatoires, documenter les responsabilités, les durées, les destinataires et
l’exercice des droits. Vérifier le vendeur et les informations dues avant tout
engagement, y compris si la vente se conclut à distance. Garder les fonctions
concernées désactivées tant que ces points restent ouverts. La validation des
besoins ne vaut ni validation juridique ni autorisation de mise en production.
