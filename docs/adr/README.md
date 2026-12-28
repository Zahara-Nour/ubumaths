# Décisions d'architecture (ADR)

Une décision **tranchée par David** = un fichier. Le glossaire des termes est dans
[`CONTEXT.md`](../../CONTEXT.md).

**Règle** : une décision listée ici **ne se re-propose pas**. Si un fait nouveau la remet en cause, le
dire explicitement (« contredit l'ADR 000X, parce que… ») et laisser David rouvrir — ne jamais la
contourner en silence.

| #    | Décision                                                                                                                                                  | Date       |
| ---- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| 0001 | [Correction des réponses côté client](0001-correction-cote-client.md)                                                                                     | 2026-09-13 |
| 0002 | [Mono-professeur, école = frontière sociale](0002-mono-professeur-ecole-frontiere-sociale.md)                                                             | 2026-06-17 |
| 0003 | [Données hébergées en UE (eu-west-3)](0003-donnees-hebergees-en-ue.md)                                                                                    | 2026-06-13 |
| 0004 | [PDF : Typst (WASM) + jsPDF](0004-pdf-typst-et-jspdf.md)                                                                                                  | 2026-06-11 |
| 0005 | [Publication par élément, accès hérité de la classe](0005-publication-par-element-acces-herite-de-la-classe.md)                                           | 2026-09-13 |
| 0006 | [Réduire pour comparer, pas pour écrire](0006-reduire-pour-comparer-pas-pour-ecrire.md)                                                                   | 2026-09-20 |
| 0007 | [Un moteur de simplification, quatre intentions](0007-un-moteur-quatre-intentions.md)                                                                     | 2026-09-21 |
| 0008 | [Référentiel famille A abandonné](0008-referentiel-famille-a-abandonne.md)                                                                                | 2026-09-06 |
| 0009 | [Carte de cours : type explicite `course_card`](0009-carte-de-cours-type-explicite.md)                                                                    | 2026-09-28 |
| 0010 | [Pas de re-vérification serveur du Python](0010-pas-de-reverification-serveur-python.md)                                                                  | 2026-08-27 |
| 0011 | [Fiche d'automatismes : instances figées par une graine](0011-fiche-d-automatismes-figee-par-graine.md)                                                   | 2026-09-28 |
| 0012 | [Les hypothèses de l'énoncé restreignent la comparaison](0012-hypotheses-de-l-enonce-restreignent-la-comparaison.md)                                      | 2026-09-29 |
| 0013 | [Contrainte de forme rebranchée, défaut `strict`](0013-contrainte-de-forme-rebranchee-defaut-strict.md)                                                   | 2026-09-29 |
| 0014 | [Acquisition sur le verdict du client (à réétudier)](0014-acquisition-sur-verdict-client-a-reetudier.md)                                                  | 2026-09-30 |
| 0015 | [Évaluation notée : correction côté serveur](0015-evaluation-notee-correction-serveur.md)                                                                 | 2026-09-30 |
| 0016 | [Auto-évaluation : le meilleur résultat du jour](0016-auto-evaluation-meilleur-resultat-du-jour.md)                                                       | 2026-09-30 |
| 0017 | [Correction concise et détaillée : détails marqués dans le texte](0017-correction-concise-et-detaillee.md)                                                | 2026-10-02 |
| 0018 | [Chapitres : une liste tenue par le prof, distincte de la source](0018-chapitres-liste-tenue-par-le-prof.md)                                              | 2026-10-06 |
| 0019 | [Classement des contenus : branche > notion > sous-notion](0019-classement-branche-notion-sous-notion.md)                                                 | 2026-10-06 |
| 0020 | [L'arbre des notions est central ; les programmes pointent l'arbre](0020-arbre-central-programmes-pointeurs.md)                                           | 2026-10-07 |
| 0021 | [La prod se met à jour à la main, par la branche `production`](0021-branche-production-mise-en-prod-manuelle.md)                                          | 2026-10-10 |
| 0022 | [Le dictionnaire vit en base, le prof le modifie](0022-dictionnaire-en-base-admin.md)                                                                     | 2026-10-10 |
| 0023 | [Copie d'une fiche : niveau de guidage choisi par affectation, jamais tiré](0023-copie-d-une-fiche-niveau-de-guidage-par-affectation.md)                  | 2026-10-11 |
| 0024 | [Un moteur commun de factorisation : noyau exact, stratégies qui racontent](0024-moteur-commun-de-factorisation.md)                                       | 2026-10-11 |
| 0025 | [Le cours d'une classe est lisible par lien, sans compte](0025-cours-lisible-par-lien-sans-compte.md)                                                     | 2026-10-12 |
| 0026 | [Les grandeurs : un seul circuit, et « un nombre, une espace, une unité »](0026-grandeurs-un-contrat-et-l-espace.md)                                      | 2026-10-11 |
| 0027 | [Les figures géométriques ont leur propre table, publiques pour tous](0027-figures-geometriques-stockees.md)                                              | 2026-10-13 |
| 0028 | [PDF de fiche : un seul générateur, des styles, une forme = un gabarit](0028-pdf-de-fiche-un-generateur-des-styles-et-des-formes.md)                      | 2026-10-13 |
| 0029 | [Le modèle de chapitre possède son contenu ; le chapitre lié le relie](0029-le-modele-possede-son-contenu-le-chapitre-le-relie.md)                        | 2026-10-14 |
| 0030 | [Le type de fiche décide de la forme du PDF ; les options d'affichage disparaissent](0030-type-de-fiche-decide-la-forme.md)                               | 2026-10-15 |
| 0031 | [Le parseur maison est une langue interne, lue comme le BIPM](0031-parseur-maison-langue-interne-bipm.md)                                                 | 2026-10-20 |
| 0032 | [La forme affichée se choisit par le but ; `tidy` enlève, ne transforme pas](0032-la-forme-affichee-se-choisit-par-le-but.md)                             | 2026-10-22 |
| 0033 | [Le QCM est une case : la case choix remplace `multiple_choice`](0033-le-qcm-est-une-case.md)                                                             | 2026-10-26 |
| 0034 | [Solides : trois blocs, un nœud, une scène cavalière](0034-solides-trois-blocs-un-noeud-une-scene-cavaliere.md)                                           | 2026-10-30 |
| 0035 | [Une série enregistre des modèles, plus des catégories](0035-une-serie-enregistre-des-modeles.md)                                                         | 2026-11-04 |
| 0036 | [Le centimètre d'une figure à compléter est celui de la figure](0036-le-cm-de-la-figure.md)                                                               | 2026-11-08 |
| 0037 | [Cinq formes de série, deux boutons d'auto-évaluation](0037-cinq-formes-de-serie-deux-boutons.md)                                                         | 2026-11-11 |
| 0038 | [Le contenu d'une trace : la graine, la réponse par case, les temps](0038-contenu-d-une-trace.md)                                                         | 2026-11-11 |
| 0039 | [Les blocs tortue et calcul sont interprétés par Chiphre, jamais évalués en JavaScript](0039-blocs-interpretes-par-chiphre.md)                            | 2026-11-14 |
| 0040 | [Le carnet de liaison : un lien par parent, des courriels sur exception](0040-carnet-de-liaison-lien-par-parent.md)                                       | 2026-11-16 |
| 0041 | [Catégorie et notions d'une fiche](0041-categorie-et-notions-d-une-fiche.md)                                                                              | 2026-11-19 |
| 0042 | [Texte coloré dans la prose : `[texte]{.nom}`, les 12 noms de la palette](0042-texte-colore-dans-la-prose.md)                                             | 2026-11-20 |
| 0043 | [Noms anglais des nœuds de l'arbre](0043-noms-anglais-des-noeuds-de-l-arbre.md)                                                                           | 2026-11-23 |
| 0044 | [Versions d'un exercice : un historique, la fiche choisit la sienne](0044-versions-d-un-exercice.md)                                                      | 2026-11-25 |
| 0045 | [Figures de l'espace qui tournent : moteur maison en SVG, cavalière au repos](0045-figures-de-l-espace-qui-tournent.md)                                   | 2026-11-26 |
| 0047 | [Familles périodiques : une forme commune au domaine et au solveur](0047-familles-periodiques-forme-commune.md)                                           | 2026-11-29 |
| 0046 | [Le registre des commandes parle la langue interne ; une porte unique traduit](0046-registre-en-langue-interne-une-porte-traduit.md)                      | 2026-11-29 |
| 0048 | [Calcul, mémoire, outils : trois étages](0048-calcul-memoire-outils-trois-etages.md)                                                                      | 2026-12-01 |
| 0049 | [La mémoire des objets connaît les six genres ; le calcul, trois calculateurs](0049-memoire-six-genres-calcul-trois-calculateurs.md)                      | 2026-12-01 |
| 0050 | [Versions d'une fiche (historique) et déclinaisons (travail différencié)](0050-versions-et-declinaisons-d-une-fiche.md)                                   | 2026-12-03 |
| 0051 | [Le Grand Prix de Phynances, sixième forme de série](0051-grand-prix-sixieme-forme-de-serie.md)                                                           | 2026-12-10 |
| 0052 | [Grand Prix : réponses corrigées par le serveur, course effacée après coup](0052-grand-prix-correction-serveur-course-ephemere.md)                        | 2026-12-10 |
| 0053 | [« Mon travail » : le cahier de texte donne le travail de la classe, publier ouvre](0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md) | 2026-12-10 |
| 0054 | [Groupes d'élèves d'une classe ; une distribution vise une classe et se règle par groupe](0054-groupes-d-eleves-et-distribution-par-groupe.md)            | 2026-12-11 |
| 0055 | [Un modèle de chapitre est balisé par ses points du programme](0055-points-du-programme-d-un-modele-de-chapitre.md)                                       | 2026-12-12 |
| 0056 | [La Bataille contre le Czar, septième forme de série](0056-bataille-contre-le-czar-septieme-forme-de-serie.md)                                            | 2026-12-13 |
| 0057 | [L'intention d'un modèle : un seul champ, à valeurs fermées](0057-intention-d-un-modele.md)                                                               | 2026-12-16 |
| 0058 | [Classement des exercices : thèmes, catégorie, format, sujet d'examen, niveau calculé](0058-classement-des-exercices.md)                                  | 2026-12-21 |
| 0059 | [Dans une formule d'énoncé en français, une virgule entre deux chiffres est décimale](0059-virgule-decimale-dans-les-formules-des-enonces.md)             | 2026-12-21 |
| 0060 | [Toute réponse compte ; un acquis se prouve sur deux jours](0060-reponses-comptees-partout-acquis-sur-deux-jours.md)                                      | 2026-12-23 |
| 0061 | [Les notes de cours restent dans le Google Drive du prof](0061-notes-de-cours-dans-le-drive-du-prof.md)                                                   | 2026-12-28 |

## Écrire un ADR

Fichier `NNNN-titre-court.md`, en français, court (une page) :

```markdown
# NNNN — Titre

- **Statut** : acceptée | remplacée par NNNN | abandonnée
- **Date** : AAAA-MM-JJ · **Décidée par** : David

## Contexte

Le problème, et les faits mesurés qui comptaient.

## Décision

Ce qui est retenu, en une ou deux phrases.

## Écarté

Les options rejetées, et pourquoi (c'est ce qui évite de les re-proposer).

## Conséquences

Ce que ça implique pour le code, y compris ce qu'on accepte de perdre.
```

On ne réécrit pas un ADR accepté : une décision qui change donne un **nouvel** ADR, et l'ancien passe
en « remplacée par NNNN ».
