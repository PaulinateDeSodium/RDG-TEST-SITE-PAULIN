# Les Ruches du Guiers — feuille de route

Livrer un site qui convienne aux deux exploitants, relié à leur application et à
Supabase, avec une gestion simple des contenus et une reprise documentée.
La [charte](charte.md) s’applique à chaque phase.

## Point de reprise

**04 en cours — application et Supabase.** Les phases 00 à 03 sont validées.
Comparer en lecture seule le [cahier des charges](cahier-des-charges.md) aux
sources autorisées de l’application et aux métadonnées des environnements de test.
Cartographier les accès, données de référence, échanges, conflits et écarts.
Distinguer ce qui est observé de ce qui reste à tester. Aucun accès à la production.
Ne publier ni données privées ni détails internes des environnements.
Soumettre [l’étude des échanges](echanges.md) avant la phase 05.
Les précisions de phase 04 remplacent la condition de carton obligatoire du
volet 3.3. Regroupement automatique, emballage facultatif et disponibilité
globale sont consignés dans les volets 3.1 et 3.3.

Le catalogue détaillé sera fourni plus tard.
Les [points juridiques ouverts](conformite.md) bloquent toujours la validation
finale. Aucune mise en production autorisée.

## Déroulement et résultat attendu

| Phase | Résultat à présenter pour validation |
| --- | --- |
| 00 · Fondations | Dépôt isolé, aperçu unique, protections et charte des 13 règles |
| 01 · Entreprise | Fiche métier fidèle à la réalité et aux projets des exploitants |
| 02 · Objectifs et publics | Publics, besoins, actions attendues et critères de réussite classés |
| 03 · Cahier des charges | Parcours, rôles, fonctions prioritaires, exclusions et critères de recette |
| 04 · Application et Supabase | Cartographie des données et accès autorisés, source de référence, sens de synchronisation et conflits |
| 05 · Architecture et budget | Choix argumentés, compatibilité OVHcloud, isolation, coûts et solution de repli |
| 06 · Arborescence | Plan du site et parcours visiteurs, clients et gestionnaires |
| 07 · Identité visuelle | Direction graphique approuvée et droits d’utilisation des médias vérifiés |
| 08 · Maquettes | Propositions comparées sur mobile et ordinateur à l’adresse de test |
| 09 · Composants | Bibliothèque cohérente, états et accessibilité vérifiés |
| 10 · Contenus | Textes, photos et documents approuvés et optimisés |
| 11 · Pages publiques | Pages et navigation fonctionnelles sur les écrans cibles |
| 12 · Interactions | Animations utiles, alternatives sans mouvement et commandes clavier testées |
| 13 · Fonctions métier | Scénarios du cahier des charges testés avec données fictives |
| 14 · Synchronisation | Échanges testés en environnement isolé, droits, doublons, conflits et reprise sur erreur vérifiés |
| 15 · Administration | Les deux exploitants peuvent gérer textes, images et documents sans modifier le code |
| 16 · SEO et performances | Mesures comparées aux objectifs et contrôle du noindex de préproduction |
| 17 · Audits | Conformité, sécurité et accessibilité revues, preuves et écarts documentés |
| 18 · Recette | Parcours complets testés, anomalies corrigées et régressions vérifiées |
| 19 · Accord final | Version identifiée, blocages levés et accord explicite des deux exploitants |
| 20 · Lancement | Plan de retour arrière, feu vert distinct, déploiement autorisé et contrôles après lancement |
| 21 · Transmission | Guide simple et démonstration de modification, prévisualisation, publication et restauration |
| 22 · Maintenance | Responsabilités, sauvegardes, mises à jour et suivi des évolutions organisés |

## Autonomie des deux exploitants sur le catalogue

Chaque exploitant doit pouvoir définir librement les catégories, les références
et les formats, puis les ajouter, les modifier ou les retirer facilement sans code.

- **03 · Cahier des charges** — Décrire ces actions et distinguer l’archivage
  réversible de la suppression définitive. Réserver la suppression aux fiches
  inutilisées, après vérification des liens et confirmation. Préserver l’historique.
- **04 · Application et Supabase** — Déterminer les droits, la source de référence
  et le sens des échanges pour chaque action, y compris la restauration.
- **14 · Synchronisation** — Vérifier en environnement isolé que les changements
  se propagent comme prévu entre le site, l’application et Supabase, sans doublon
  ni perte d’historique, même après une interruption.
- **15 · Administration** — Permettre à chacun de gérer le catalogue sans code,
  de voir l’effet d’un retrait et de restaurer une fiche archivée.
- **18 · Recette** — Chaque exploitant crée une catégorie fictive, y ajoute une
  référence et un format de son choix, puis les modifie, les archive et les restaure.
  Vérifier que la suppression d’une fiche utilisée est refusée, que l’historique
  reste intact et qu’une fiche inutilisée peut être supprimée après confirmation.
- **21 · Transmission** — Documenter et faire rejouer ce scénario sans assistance.

## Conduite de chaque phase

1. Relire le point de reprise et les décisions dans la conversation. Décomposer la
   phase en actions, dépendances, essais et accords nécessaires. Choisir les moyens
   sans déléguer le pilotage au demandeur. Appliquer les
   [règles de délégation et de contrôle](../AGENTS.md#déléguer-et-intégrer)
   à chaque mission, y compris lors des corrections.
2. Avancer sur tout travail autorisé. Si une question bloque une partie, continuer
   le reste. Pour un détour long, noter la phase de retour et l’action suspendue.
   Reprendre cette action dès la fin du détour. Classer les idées futures par phase.
3. Présenter le résultat, les preuves et les limites. Demander un accord explicite.
   Une fusion technique, le silence ou la fin d’un détour ne valident pas une phase.
4. À chaque accord, annoncer la phase validée dans la conversation, compléter le
   journal et remplacer le point de reprise dans la même mise à jour. Engager la
   suite sans attendre de relance. Garder hors du dépôt public les détails privés.
5. Conserver l’ordre et la portée convenus. Soumettre toute modification importante
   au demandeur. Aucun lancement, changement sur le projet officiel ou déclenchement
   périodique ne découle de ce tableau.

## Journal des validations

- 00 — Fondations validées dans la conversation. [Protection de main](https://github.com/PaulinateDeSodium/RDG-TEST-SITE-PAULIN/pull/2)
  et [charte approuvée](https://github.com/PaulinateDeSodium/RDG-TEST-SITE-PAULIN/pull/4).
  La validation juridique finale reste ouverte.
- 01 — La fiche métier, les valeurs et le ton éditorial sobre et concret ont été
  explicitement validés dans la conversation.
- 02 — [Objectifs et publics](objectifs.md) validés dans la conversation.
  Le client envoie une demande sans engagement de paiement. Le stock est
  réservé dès son enregistrement, avant intervention des exploitants.
- 03 — [Cahier des charges fonctionnel](cahier-des-charges.md) validé explicitement
  dans la conversation, volets 3.1 à 3.6. L’alerte de retour en stock reste
  conditionnelle. La répartition entre application et administration reste à étudier.
