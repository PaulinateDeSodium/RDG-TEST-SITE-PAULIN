# Phase 05 — Architecture et budget validés

**Objectif de 0 € supplémentaire par mois et par an**, hors contrats existants.
Les renouvellements du domaine et des services associés restent à vérifier
sur facture. Toute dépense exige un accord préalable. Cette décision
n’autorise aucune activation ni intervention sur les services existants.

## Vitrine et aperçu

La capture fournie confirme un hébergement [OVHcloud](https://www.ovhcloud.com/fr/domains/free-web-hosting/)
actif de 100 Mo. [Astro](https://docs.astro.build/fr/basics/rendering-modes/)
générera des pages statiques à partir de composants en TypeScript, avec CSS
et JavaScript limité aux interactions. Aucun serveur Node.js permanent
n’est nécessaire. Les pages resteront consultables pendant une panne applicative.

Les 45 Mo prévus laisseraient 55 Mo avant déduction des fichiers existants.
Mesurer la version complète, médias compris, et vérifier l’espace libre
avant déploiement. Si nécessaire, alléger les images ou transférer les
fichiers statiques vers un hébergement compatible après accord.

[GitHub Pages](https://docs.github.com/fr/pages/getting-started-with-github-pages/github-pages-limits)
reste réservé à l’aperçu public en `noindex`, avec données fictives et services
simulés. Séparer les accès et les configurations. Aucun lien opérationnel
avec le domaine, les données ou la messagerie de production.

## Gestion et demandes

L’administration privée permettra aux deux exploitants de prévisualiser et
publier sans code les contenus versionnés, chacun avec son compte et les mêmes
droits. L’application restera la référence commerciale. Réutiliser Supabase
évitera de synchroniser deux bases de stock.

Selon les [échanges validés](echanges.md), une fonction serveur
hébergée via Supabase Edge Functions vérifiera
la fermeture, les prix et les quantités. Une transaction unique enregistrera
la demande et réservera les stocks sans doublon. Si la disponibilité est
inconnue, suspendre les demandes concernées et afficher le moyen de contact.

La publication d’un contenu devra actualiser les pages statiques concernées.
Tester le délai de publication et le retour arrière. Les disponibilités sont
relues indépendamment des pages. Avant toute activation, vérifier HTTPS,
les droits, les sous-traitants et les [obligations légales](conformite.md).

## Limites et reprise

- [Supabase Free](https://supabase.com/pricing), déjà utilisé par l’application,
  prévoit 500 Mo de base par projet et 1 Go de fichiers. Les quotas mensuels
  sont de 5 Go de trafic sortant et 500 000 invocations d’Edge Functions.
  Vérifier la consommation cumulée avant ouverture. Une semaine
  d’inactivité peut entraîner une mise en pause.
- [Brevo gratuit](https://www.brevo.com/fr/pricing/) est envisagé pour
  300 courriels par jour. L’accusé client et le courriel commun représentent
  deux envois par demande, soit 150 demandes théoriques par jour hors autres
  envois. Surveiller les quotas et différer les envois excédentaires sans
  recréer la demande.

Avant toute donnée unique, prévoir des sauvegardes automatiques chiffrées
hors service, avec export SQL et copie distincte des fichiers. Fixer la
durée de conservation, tester et dater une restauration isolée. Conserver
la dernière version saine de la vitrine pour un retour arrière depuis Git.
