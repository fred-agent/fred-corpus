---
type: reference
description: "Contenu du registre de correspondance des métadonnées et traitement des champs sans définition."
tags: ["métadonnées", "mapping", "migration"]
---

# Registre de correspondance des champs

**Responsable :** Jonas Weber. **État :** modèle interne validé le 11 janvier 2027.

Le registre de mapping comporte une ligne par champ source et par règle de transformation. Les colonnes obligatoires sont : système source, identifiant du champ, définition métier, type, règle de conversion, champ cible, traitement des valeurs absentes, exemple d’entrée, exemple attendu et propriétaire de validation. Les chemins de dossiers et les attributs de création et d’auteur sont contrôlés séparément des champs métier pour ne pas les perdre dans un simple compte de colonnes.

Une définition absente ne se déduit pas du nom technique. L’équipe inscrit « définition attendue » et sollicite le propriétaire métier ; elle ne choisit pas silencieusement une valeur par défaut. Pour une date ambiguë, un exemple doit préciser le fuseau et le traitement des valeurs sans heure. Pour une liste de valeurs, conserver le dictionnaire et le comportement sur une valeur inconnue.

La validation suit deux étapes : le propriétaire source approuve le sens de la donnée, puis le responsable cible confirme la représentation et les limites techniques. Jonas gèle ensuite la version utilisée par le pilote. Tout changement après ce gel reçoit une nouvelle version et une analyse d’impact sur les documents déjà chargés.

Le corpus de consultation disponible mentionne une annexe de champs mais ne contient pas son contenu détaillé. Ce modèle ne fournit donc ni les noms ni les définitions des quatorze champs spécifiques de NMA. Il permet d’organiser leur collecte, pas de reconstituer une annexe absente.
