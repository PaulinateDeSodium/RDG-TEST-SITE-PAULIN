# Phase 04 — étude des échanges validée

Étude en lecture seule du code iOS, des règles métier et des métadonnées
accessibles hors production. Les environnements de test consultés ne permettent
pas de démontrer la parité avec la production. Aucun essai de commande réelle.
Voir les [critères fonctionnels](cahier-des-charges.md).

## Constats et écarts

L’application calcule déjà les lots et sait exceptionnellement autoriser une
vente en rupture de carton. Cela ne suffit pas pour omettre volontairement
un emballage disponible. Elle utilise aussi la personne qui prend la commande
pour choisir un lieu de prélèvement. La demande web doit rester sans attribution.
La gestion des versions et des doublons existe côté application. Sa couverture
des demandes web et la réception des deux notifications restent à démontrer.

## Répartition retenue

| Domaine | Référence et sens des échanges | Accès et conflits |
| --- | --- | --- |
| Catalogue, formats, prix et lots | Données commerciales de l’application vers le site. Recalcul côté serveur à l’envoi. | Lecture des offres publiées uniquement. Si le prix change, soumettre le nouveau total au client. |
| Pots et emballages | Un disponible commun à tous les canaux. Le site reçoit uniquement la disponibilité par format et option. | Vérifier ensemble les besoins cumulés et réserver en une seule opération. Si le stock est inconnu, suspendre la validation des lignes concernées. |
| Demande Web | Site vers circuit habituel de l’application. Enregistrer ensemble la demande, le choix des emballages et la réservation. | Identifiant unique par demande. Les deux exploitants gèrent les statuts. Rejeter une modification périmée et relire la version. |
| Communications | Après enregistrement, accusé client, courriel commun et alertes des deux exploitants. | Réessayer uniquement les envois en échec, sans recréer la commande. Aucun suivi public. |
| Vitrine et fermeture | Administration privée vers le site. Contrôler aussi la fermeture à l’envoi. | Deux comptes individuels de mêmes droits. Prévisualiser, versionner et éviter les écrasements. |

Le visiteur ne reçoit ni accès aux dossiers ni droit direct de modification des
stocks. Séparer les coordonnées de contact des données publiques et des alertes
facultatives. Vérifier les droits et la conservation selon le [guide](conformite.md).

## Réservation globale retenue

Conserver le comptage physique par lieu et le reste à répartir. Calculer le
disponible global en retirant les réservations actives du physique, une seule
fois. Vérifier tous les canaux pour éviter de retrancher une réservation déjà
comptabilisée. À la sortie physique, solder la réservation et enregistrer le
mouvement ensemble. Le lieu réel est indépendant de la personne qui prépare.
Une provenance à préciser ne doit pas bloquer le traitement.

**Essai isolé à prévoir.** Dix pots chez un exploitant et zéro chez l’autre.
Une demande de trois laisse sept disponibles. L’autre exploitant peut la prendre.
Un nouvel envoi identique laisse sept disponibles. Une annulation avant sortie
rend dix disponibles, même répétée. Dans le scénario de remise, il reste sept
pots physiques et sept disponibles. Vérifier aussi une vente simultanée dans
l’application et la restitution des seuls cartons effectivement réservés.

Le carton facultatif est gratuit. Le choix modifie uniquement les besoins en
emballages. Le rapprochement des sorties physiques avec les inventaires reste
à préciser avant développement. Ces propositions n’autorisent aucune
modification de l’application ou de la base.
