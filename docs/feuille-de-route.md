# Les Ruches du Guiers — feuille de route

Livrer un site qui convienne aux deux exploitants, relié à leur application et à
Supabase, avec une gestion simple des contenus et une reprise documentée.
La [charte](charte.md) s’applique à chaque phase.

## Point de reprise

**08 en cours — maquettes sur mobile et ordinateur.** La direction artistique
de la phase 07 est validée. L’accueil A est préféré à B.
Cette préférence laisse le choix de la maquette ouvert. Appliquer le
[guide visuel](direction-artistique.md) à chaque écran du
[parcours](arborescence.md).

**Maintenir la phase 08 ouverte.** Corriger, tester et présenter les maquettes
jusqu’à validation explicite du rendu d’ensemble et des interactions sur
mobile et ordinateur. Cette validation conditionne le passage à la phase 09.
Un essai technique réussi ne clôt pas la phase.

**08.1 — Chargement des pots.** La maquette privée utilise un aperçu par
référence et format puis affiche le fichier détaillé après décodage. Contrôle
sous Chromium en 390 et 1280 px avec les fichiers détaillés bloqués, 36 visuels
sur 36 présents. Refaire le contrôle sur appareils physiques avant validation.
Sept largeurs de pots et quatre par illustration (lavis et film) sont préparées
hors ligne pour limiter les transferts sur petits écrans. Vérifier également
le retrait de quantités sur mobile.
Le [mode de construction](../README.md) conserve les médias hors du dépôt.

Présenter dans l’étude privée les alvéoles seules, l’entrée de la lame au
défilement et le trajet du miel jusqu’au pot de 500 g. Vérifier le retour
arrière, le vol de l’abeille et l’arrivée sur la première étagère. Préserver
les 36 visuels validés, leurs étiquettes et l’échelle relative des quatre
formats, du 40 g au 1 kg.

Conserver le jaune comme accent des actions. Faire évaluer le fond en lavis,
les boutons inspirés des angles du logo et le mouvement de la fleur sous
l’abeille. Vérifier la fluidité de la coupe et du recul sur les deux formats,
y compris en cas de retour immédiat. Ces propositions restent à valider.

Comparer le survol, le toucher et le clavier, puis les transitions entre
les pages, les titres et les états du panier. À la fin de la demande simulée,
comparer la transformation du logo à la vidéo fournie, y compris le déplacement
de l’alvéole et l’ordre des tracés. Refaire le parcours avec la réduction des
animations et en cas d’échec. Consigner les écarts avant toute validation.

Les droits de diffusion des ressources restent à justifier avant leur publication.
Réserver les études qui les utilisent à une consultation privée. Garder les
envois simulés et les données de démonstration fictives.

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
- 04 — [Étude des échanges](echanges.md) validée explicitement dans la conversation.
  Regroupement automatique, carton facultatif gratuit et disponibilité globale
  retenus. Les lieux restent informatifs. La compatibilité et le rapprochement
  des inventaires restent à vérifier en environnement isolé avant activation.
- 05 — [Architecture et budget](architecture.md) validés dans la conversation.
  Objectif de 0 € supplémentaire. Vérifier les quotas, la restauration et
  les coûts réels avant lancement. Aucune dépense autorisée par cet accord.
- 06 — [Arborescence et parcours](arborescence.md) validés dans la conversation.
  Coffrets dans « Nos produits », récit familial immersif, rubrique pédagogique
  « Autour du miel » et panier flottant dès le premier ajout sur tout le site public.
- 07 — [Direction artistique](direction-artistique.md) validée explicitement
  dans la conversation. La cohérence graphique et interactive est obligatoire
  sur toutes les pages. Les détails d’exécution restent à affiner. Les droits
  de diffusion restent à vérifier séparément.
