---
type: procedure
description: "Contrôles internes du pilote, registre des anomalies et transmission du dossier d’acceptation."
tags: ["migration", "qualité", "acceptation"]
---

# Réconciliation du pilote

**Autorité :** Jonas Weber et cellule qualité de livraison. **État :** procédure active du 18 janvier 2027.

Le dossier de réconciliation relie chaque objet du lot pilote à son identifiant source et à son identifiant cible. Il comporte le nombre d’objets attendus, chargés et rejetés, les raisons de rejet, ainsi que les contrôles des chemins et métadonnées. Le rapport ne doit pas additionner les réessais comme de nouveaux documents migrés.

Pour le contrôle interne du contenu, comparer les empreintes des fichiers lorsque le format est conservé. En cas de conversion autorisée, documenter la règle de comparaison et conserver un échantillon lisible avant/après. Une empreinte différente n’est ni automatiquement acceptable ni automatiquement une perte : la règle approuvée doit expliquer le résultat.

L’équipe maintient un registre d’écarts avec gravité, propriétaire, correction et résultat du nouveau contrôle. Un écart sans propriétaire empêche la clôture interne. Le visa qualité interne exige zéro rejet inexpliqué et une justification pour chaque différence de métadonnée observée. Ce critère interne ne prétend pas remplacer les conditions d’acceptation du client.

Après visa de Jonas et de la qualité, Léa transmet le dossier à l’interlocuteur d’acceptation désigné par NMA. La transmission n’est pas une acceptation ; seule la décision explicite du client permet de la constater. Le plan doit garder ce point de passage avant le début de la migration de production lorsque la consultation l’exige.

Le dossier de preuves temporaire suit [la règle de conservation active](11-retention-current.md). Cette page ne constate aucun pilote réalisé ni aucune acceptation obtenue.
