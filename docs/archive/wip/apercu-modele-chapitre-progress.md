# Chantier `apercu-modele-chapitre` — voir un modèle de chapitre comme un élève

## Reprendre ici

_Mis à jour le 2026-12-03, chantier clos (une PR)._

- **État** : clos. Page `…/templates/[templateId]/apercu` (« Voir comme un élève »), bouton sur la page du modèle, retours `?depuis=apercu-modele` sur les pages prof exercice, fiche, série. Doc : `cours-et-chapitres.md`.
- **Vérifié** : tests serveur et client verts ; `pnpm voir` iPhone et ordinateur sur un modèle local (0 erreur de console) ; clic série → page prof → « Retour à l'aperçu » ; `code-reviewer` sans bloquant, remarques corrigées (tests de garde et de panne, commentaire, doc).
- **Non vu à l'écran** : sections et documents dans l'aperçu (le modèle local n'a que des séries) ; couverts par les tests.
- **Laissé** : test de la priorité du retour « aperçu » sur le retour « fiche » dans la page exercice (demande un test de page entière).

## Origine (2026-12-03)

David regardait le modèle de chapitre « Continuité » (Tle spé) : rien ne permet de voir le rendu d'un
modèle sans le lier à un chapitre d'une classe. Option retenue par David : un bouton « Voir comme un
élève » sur la page du modèle (pas de classe d'essai).

## Ce qui existe

- Page du modèle `dashboard/teacher/contenu/templates/[templateId]` : un **éditeur** (sections,
  ressources, séries typées), pas le rendu élève. Contenu lu par `listTemplateContent`
  (`src/lib/server/template-content.ts`).
- Page élève `dashboard/student/cours/[chapterId]` : `buildChapterPlan` → `splitCheckSeries` →
  `buildCheckBlock`, composants `PlanItem`, `ResourceRow`, `ChapterSeriesCard`, `ChapterCheckBlock`.
- Lien de consultation public `(public)/cours/[token]` : le même rendu **en lecture seule, sans
  élève** (`buildPublicCourseView`). C'est la base de l'aperçu.

## Phase 0 (proposée le 2026-12-03)

**Nominal**

1. Sur la page d'un modèle de chapitre, un bouton **« Voir comme un élève »** ouvre
   `…/templates/[templateId]/apercu`.
2. La page montre le chapitre comme la page élève : titre, sections dans l'ordre avec leurs
   ressources (documents, objectifs, exercices, fiches, séries), « Non classé » en fin de chapitre,
   puis le bloc « Je vérifie que j'ai compris » (parties, groupes, bilans en fin de partie).
3. Un bandeau en haut : « Aperçu : ce que verra un élève d'une classe liée à ce modèle. Rien n'est
   enregistré. »
4. Lecture seule : pas de cases d'objectifs à cocher, pas de maîtrise des séries, pas de bouton de
   révision.
5. Retour : `BackLink` vers la page du modèle.

**Limites**

6. Modèle en brouillon ou publié : l'aperçu marche pour les deux.
7. Ce qu'un élève ne verrait pas n'apparaît pas : section masquée, élément retiré, série masquée.
8. Modèle vide : « Ce modèle est encore vide. » et le lien de retour.
9. Rendu vérifié sur téléphone (`pnpm voir`) comme sur ordinateur.

**Erreurs**

10. Modèle d'un autre professeur, ou inexistant : 404 (même garde que la page du modèle).
11. Une partie illisible (fiches, séries) : le reste s'affiche, avec un message pour la partie
    manquante, comme sur la page élève.

**Accès** : personne ne lit rien de neuf. Le professeur lit déjà tout le contenu de ses modèles ; aucun
élève n'y accède. Pas de migration.

**Question Q1 — que fait un clic sur une ressource dans l'aperçu ?**

- (a) **Recommandé** : rien, sauf les documents, qui s'ouvrent. L'aperçu sert à voir le rendu du
  chapitre ; lancer une série demanderait une classe.
- (b) Chaque ressource ouvre la page que le professeur a déjà pour elle (exercice, fiche, série).

**Découpage** : une PR (aperçu + bouton + tests + doc `cours-et-chapitres.md`). Revue : `code-reviewer`
(Sonnet) ; pas de `security-auditor` (aucun accès, aucune donnée d'élève, page en lecture seule
derrière la garde existante).

**Réponse de David (2026-12-03)** : phase 0 validée, Q1 = **(b)** (« b », après « pourquoi tu ne
recommandes pas b ? » : (a) n'était recommandée que pour le moindre travail). Chaque ressource ouvre
sa page de professeur ; ces pages reviennent à l'aperçu par `?depuis=` (`return-links.ts`). Une
série ouvre sa page de professeur, pas la série jouée en élève.

## Journal

- 2026-12-03 : chantier ouvert, phase 0 proposée.
- 2026-12-03 : tests rouges puis verts, `template-preview.ts`, page `apercu`, bouton, retours.
- 2026-12-03 : rendu vérifié, revue faite et remarques corrigées ; journal versé.
