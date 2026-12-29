---
rubrique: claude
couvre:
  - 'src/lib/components/ui/**'
  - 'src/lib/components/{MySelect,MyCheckbox,UserAvatar,IconActionButton}.svelte'
  - 'src/lib/components/navigation/BackLink.svelte'
  - 'src/lib/navigation/return-links.ts'
  - 'src/lib/components/rich-text/{RichTextEditor,RichTextDisplay}.svelte'
  - 'src/lib/stores/{toaster,theme,fontSize}.svelte.ts'
  - src/lib/components/AppToaster.svelte
verifie: 2026-12-08
---

# Les briques communes des pages

Référence synthétique pour Claude : **composants UI obligatoires**, imports Shadcn-svelte, conventions Tailwind 4. Règles non négociables : [CLAUDE.md](../../CLAUDE.md#règles-de-code-non-négociables).

_Vérifié le 2026-12-08._

---

## En clair

### Ce que ça fait

Les pages de Chiphre sont construites avec des briques communes : listes déroulantes, cases à
cocher, boutons, fenêtres de confirmation, messages qui s'affichent un instant en haut de l'écran,
bouton de retour, éditeur de texte. Cette page dit quelle brique prendre et comment s'en servir,
pour que tout le site se ressemble et se comporte de la même façon. Une liste déroulante a le même
aspect partout et se touche facilement au doigt ; un bouton de retour mène toujours à la page
parente.

Exemple : un professeur ouvre une série depuis la liste de ses séries. En haut, au-dessus du titre,
un lien « Retour aux séries » le ramène à cette liste. Le lien mène au même endroit s'il a ouvert la
série dans un nouvel onglet, s'il a rechargé la page ou si on lui a envoyé l'adresse. Le libellé dit
où il mène avant qu'il clique.

<!-- capture: /dashboard/teacher/srs/decks/create compte=prof zone="main div.mb-6" -->

![Le haut de la page « Créer un deck SRS » du prof : le lien « Retour aux decks » sur sa propre ligne, au-dessus du titre](images/composants-ui-bouton-retour.webp)

### Comment s'en servir

**Prof, élève, parent** : rien à faire, c'est la cohérence de l'écran. Quelques réglages
s'offrent à tous dans le bandeau du haut : le mode sombre et la taille du texte, réglable de 75 % à
150 % par crans de 12,5 %. Les messages brefs (« Évaluation créée », une erreur) s'empilent jusqu'à
cinq sur ordinateur ; sur téléphone, seul le plus récent reste visible.

**Le bouton de retour, selon la page** :

- une page qu'on ouvre depuis le menu du site, ou une page « carrefour » (une liste, un outil) : pas
  de bouton de retour, le menu joue ce rôle ;
- une page qu'on ouvre depuis une autre (le détail d'une série, sa modification, ses résultats) :
  « Retour à… » ou « Retour aux… » suivi du nom de la page parente, jamais « Retour » seul ;
- une page où l'élève est en pleine activité (contrôle, révision, combat) : « Quitter ». Quitter un
  contrôle noté demande confirmation : les réponses tapées sont perdues et le chrono d'une course
  continue de tourner ;
- une page qui a des modifications non enregistrées demande aussi confirmation avant de partir.

**Claude** : prendre les briques de cette page plutôt que les éléments bruts du navigateur ou ceux
de la bibliothèque d'origine ; écrire la destination du retour dans l'adresse de la page, jamais
« revenir à la page précédente ».

### Les décisions et pourquoi

- **Une liste déroulante et une case à cocher maison** (depuis le 2025-10-27 pour les listes) : la
  liste de la bibliothèque d'origine s'affichait mal quand le serveur prépare la page, et les
  éléments bruts du navigateur n'ont ni le style du site ni la taille au doigt. Les deux briques
  maison font 44 pixels de haut sur un écran tactile.
- **Un bouton de retour qui mène à la page parente, pas à la page précédente** (règle tranchée par
  David le 2026-10-11) : la destination écrite dans le lien reste la même après un lien partagé, un
  nouvel onglet ou un rechargement, et le libellé peut l'annoncer. Revenir là où on était, c'est le
  rôle du bouton retour du navigateur ; ce lien ne le double pas. Une page qui a deux parents
  possibles le dit dans son adresse (un exercice ouvert depuis une fiche ramène à la fiche). Une
  garde refuse « revenir à la page précédente » partout, sauf sur la page d'erreur, qui ne connaît
  pas de page parente.
- **Le bouton de retour au-dessus du titre, sur sa propre ligne** : le titre reste aligné avec le
  contenu et rien ne déborde sur téléphone.
- **Les rubriques éditoriales gardent leur lien de retour** (le Shtam, le Cabinet Noir de
  Turingrad) : il mène à la page parente et dit où il va, seul son style diffère, par choix.
- **Les croix de fermeture se lisent « Fermer »** pour les lecteurs d'écran (avant, « Close ») ;
  celle du menu au téléphone se touche sur 44 pixels, au lieu de 16 auparavant.

### Ce qu'on pourrait améliorer

- **La règle des listes déroulantes et des cases à cocher n'a pas de garde** : une quinzaine
  d'écrans en gardent de brutes (tableau blanc, énigmes, import et export d'exercices, notifications,
  rédaction d'un message, plusieurs pages d'administration, création d'un deck de révision, accueil
  du prof). Elles sont inscrites au registre des écarts ; une garde comme celle du bouton de retour
  empêcherait d'en ajouter.

## MySelect — sélecteurs (OBLIGATOIRE)

**Règle n°2** : toujours `MySelect` — jamais `<select>` natif, jamais `import * as Select from '#lib/components/ui/select'`.

**Fichier** : `src/lib/components/MySelect.svelte` (construit sur Bits UI `Select`, SSR-compatible, touch-friendly 44 px).

**Libellés longs** : une option passe sur deux lignes et sa hauteur suit (`min-h-9`). Le champ fermé,
lui, garde une hauteur fixe : si le libellé choisi peut être long, donner un `triggerClass` en
`min-h-9 … py-1.5 text-left` (exemple : « Créer depuis un modèle », page Cours d’une classe).

### Props

| Prop                                                                         | Type                                                     | Défaut                                         | Notes                                           |
| ---------------------------------------------------------------------------- | -------------------------------------------------------- | ---------------------------------------------- | ----------------------------------------------- |
| `type`                                                                       | `'single' \| 'multiple'`                                 | `'single'`                                     | Discriminant obligatoire pour `multiple`        |
| `value`                                                                      | `string` (single) \| `string[]` (multiple)               | `$bindable`                                    | Bind ou callback                                |
| `items`                                                                      | `{ value: string; label: string; disabled?: boolean }[]` | —                                              | Requis                                          |
| `placeholder`                                                                | `string`                                                 | `'Choisir…'` (plusieurs choix : « N choisis ») |                                                 |
| `variant`                                                                    | `'default' \| 'invisible'`                               | `'default'`                                    | `invisible` = sans bordure visible              |
| `fitContent`                                                                 | `boolean`                                                | `false`                                        | Largeur du trigger = label le plus large        |
| `triggerClass`                                                               | `string`                                                 | —                                              | Remplace la classe calculée                     |
| `triggerAriaLabel`                                                           | `string`                                                 | `placeholder`                                  | Nom accessible du déclencheur (voir ci-dessous) |
| `class`                                                                      | `string`                                                 | —                                              |                                                 |
| `onValueChange`                                                              | `(value) => void`                                        | —                                              | Callback à préférer                             |
| `portalTo`                                                                   | `HTMLElement \| string`                                  | `body`                                         | Où accrocher la liste ouverte (voir ci-dessous) |
| `onchange`                                                                   | `(value) => void`                                        | —                                              | Alias rétro-compatible                          |
| `disabled`, `required`, `name`, `id`, `open`, `onOpenChange`, `contentProps` | —                                                        | —                                              | Passés à Bits UI                                |

**Nom accessible et tests.** Le déclencheur a le rôle `combobox` (Bits UI ≥ 2.20) : son nom ne vient
jamais de son contenu. Il vaut `triggerAriaLabel`, sinon `placeholder`, sinon la valeur affichée.
`triggerAriaLabel` doit contenir la valeur choisie (« Avec la liste M ») : le `placeholder` seul ne
l'annonce pas. Dans un test : `page.getByRole('combobox', { name: … })`, jamais `'button'`.

**Dans un `<dialog>` natif ouvert par `showModal()`** : passer le dialog à `portalTo`
(`let dialog = $state<HTMLDialogElement>()`, `bind:this={dialog}`). Accrochée à `body`, la liste
s'ouvre sous la couche du dialog et ne se clique pas (page d'organisation d'une école, lot
`selects-natifs`).

**Hauteur de la liste** : 24rem au plus, et jamais plus que la place restante à l'écran
(`--bits-select-content-available-height`, donnée par Bits UI). Une classe passée par
`contentProps.class` remplace celle du composant : y garder ce même `max-h-[min(…)]`, sinon les
derniers choix sortent d'un écran de téléphone (E125).

**Garde** : `pnpm lint` (règle `no-restricted-syntax` d'`eslint.config.js`) refuse `<select>` et
`<input type="checkbox">` natifs dans les `.svelte`, hors `ui/` (Shadcn) et pages `/dev/`.

### Usages canoniques

```svelte
<!-- Single select with bind (most common) -->
<MySelect type="single" bind:value={grade} {items} placeholder="Sélectionner un niveau" />

<!-- Single select with callback -->
<MySelect type="single" bind:value={questionType} items={QUESTION_TYPES} />

<!-- Multiple select -->
<MySelect
	type="multiple"
	bind:value={selectedClassIds}
	{items}
	placeholder="Sélectionnez une ou plusieurs classes"
/>

<!-- Invisible variant (inline, no visible border) -->
<MySelect type="single" bind:value={tempRole} {items} placeholder="Rôle" variant="invisible" />

<!-- fitContent: trigger width matches widest label -->
<MySelect type="single" bind:value={mode} {items} fitContent />
```

Exemples réels : `ScheduleEntryModal.svelte` (single + triggerClass), `WorksheetAssignmentForm.svelte` (multiple), `src/routes/(protected)/dashboard/admin/users/+page.svelte` (variant invisible).

_Vérifié le 2026-12-08._

---

## MyCheckbox — cases à cocher (OBLIGATOIRE)

**Règle n°2** : toujours `MyCheckbox` — jamais `<input type="checkbox">` natif, jamais `import { Checkbox } from '#lib/components/ui/checkbox/index.ts'` en direct.

**Fichier** : `src/lib/components/MyCheckbox.svelte` (wrapper Shadcn Checkbox + Label auto-connecté, touch-friendly 44 px).

### Props

| Prop                      | Type                                      | Défaut             | Notes                                                       |
| ------------------------- | ----------------------------------------- | ------------------ | ----------------------------------------------------------- |
| `checked`                 | `boolean`                                 | `$bindable(false)` | Bind                                                        |
| `label`                   | `string`                                  | —                  | Texte du label (sinon snippet `children`)                   |
| `labelClass`              | `string`                                  | `''`               | Classes supplémentaires pour le Label                       |
| `disabled`                | `boolean`                                 | `false`            |                                                             |
| `required`                | `boolean`                                 | `false`            |                                                             |
| `onCheckedChange`         | `(v: boolean \| 'indeterminate') => void` | —                  | Callback complet                                            |
| `onchange`                | `(v: boolean) => void`                    | —                  | Alias simplifié (booléen seulement)                         |
| `checkboxRef`, `labelRef` | `$bindable`                               | —                  | Refs DOM optionnelles                                       |
| `id`, `class`, autres     | —                                         | `useId()`          | `id` généré par défaut ; le reste passe au Checkbox Bits UI |
| `children`                | snippet                                   | —                  | Rendu personnalisé du label                                 |

### Usages canoniques

```svelte
<!-- Basic labeled checkbox -->
<MyCheckbox bind:checked={shuffleTerms} label="Mélanger les termes (sommes)" />

<!-- Checkbox without bind, with callback -->
<MyCheckbox checked={soundEnabled} label="Son de fin" onchange={handleSoundChange} />

<!-- Indeterminate state (select-all pattern) -->
<MyCheckbox checked={allVisibleSelected} onCheckedChange={toggleSelectAll} />

<!-- Checkbox with custom label content (snippet) -->
<MyCheckbox bind:checked={agree} labelClass="leading-snug">
	<span>J'accepte les <a href="/cgu">conditions</a></span>
</MyCheckbox>
```

⚠️ **Une phrase qui contient un lien se met dans un seul `<span>`** : l'étiquette est en `flex`,
chaque enfant direct (morceau de texte, lien) y devient une colonne, illisible au téléphone (E126).

Exemples réels : `DisplayOptionsEditor.svelte` (série de checkboxes), `ChecklistSection.svelte` (onCheckedChange sans bind), `PomodoroSettings.svelte` (onchange alias).

_Vérifié le 2026-12-08._

---

## BackLink — bouton retour (OBLIGATOIRE)

Règle tranchée par David le 2026-10-11. **Fichier** : `src/lib/components/navigation/BackLink.svelte`.

**Quand le mettre**

- **Pas de bouton retour** sur une page qu'on ouvre depuis la navigation principale (barre latérale, menu mobile) ou depuis un onglet de rubrique (`GroupedRouteLayout` : Contenu, Gamification, Modération) : la navigation joue déjà ce rôle.
- **Un `BackLink`** sur toute page qu'on ouvre depuis une autre page : détail (`[id]`), création ou modification (`new`, `edit`), résultats, affectation, sous-page (archive, classement…).
- **Page-carrefour** (une liste, un outil, une rubrique) : **pas de bouton retour**, même quand on y arrive par une carte de l'accueil ou du tableau de bord admin — c'est un point d'entrée. Le retour est pour ses sous-pages.
- **Page où l'élève est en pleine activité** (test, révision, fiche en cours, combat) : `kind="quit"`, libellé « Quitter ». Le mot dit qu'on interrompt l'activité ; la destination reste la page parente.
- **Fil d'Ariane** : seulement pour les arborescences de plus de deux niveaux (migration admin), et **jamais** avec un `BackLink` sur la même page.
- **Hors règle** : les boutons de fin de parcours (« Retour au panier » sur l'écran de résultats, « Retour au menu » après une partie) sont des actions, pas des boutons retour — ils restent où ils sont. La page d'erreur garde « Page précédente » (proposée seulement si elle ramène sur Chiphre) : elle n'a pas de page parente connue.
- **Rubriques éditoriales** (le Shtam, le Cabinet Noir de Turingrad) : leur lien de retour typographié (« ← Le Shtam ») est gardé. Il respecte le fond de la règle — vrai lien vers la page parente, au-dessus du titre, qui dit où il mène ; seul le style diffère, par choix.

**Où** : en haut de la page, **au-dessus du `h1`**, sur sa propre ligne. Le titre reste aligné avec le contenu et rien ne déborde sur mobile.

**Où il mène** : à la **page parente, lue dans l'adresse de la page** — jamais `history.back()`, jamais `goto()` dans un `onclick`. Une page qui a deux parents possibles le dit dans son adresse : un exercice ouvert depuis une fiche porte `?fiche=<uuid>` (`worksheetReturnHref`, `src/lib/worksheets/exercise-edit-link.ts`) ; un objectif lancé par l'élève depuis son chapitre porte `?depuis=cours&chapitre=<uuid>` (`fromStudentChapter`) ; le journal d'un élève ouvert depuis l'accueil porte `?depuis=accueil`, depuis son suivi `?depuis=suivi`, le suivi d'un élève ouvert depuis l'analytique `?depuis=analytique&classe=<uuid>`, les résultats d'un contrôle ouverts depuis ce suivi `?depuis=suivi&eleve=<uuid>`, une session de révision lancée depuis le Programme `?depuis=programme` (son `?mode=saisie` ou `?mode=qcm` ne touche pas au retour), la page d'une notion ouverte depuis le deck « Programme » aussi, l'aperçu « vue élève » d'une affectation ouvert depuis un signalement `?depuis=signalement&signalement=<uuid>`, les copies par élève d'une affectation ouvertes depuis son aperçu `?depuis=apercu`, l'exercice hors fiche d'un élève ouvert depuis un chapitre de cours `?depuis=cours&chapitre=<uuid>`, une série jouée ou un exercice Blocs ouverts depuis l'aperçu d'un modèle de chapitre `?depuis=apercu-modele&modele=<uuid>` (retour à l'aperçu ; exercices et fiches de l'aperçu ont leurs propres adresses `…/apercu/exercice/<id>` et `…/apercu/fiche/<id>`, sans paramètre), une série testée par le prof depuis la page d'un modèle `?depuis=modele-chapitre&modele=<uuid>` ou depuis le chapitre d'une classe `?depuis=chapitre-classe&classe=<uuid>&chapitre=<uuid>`, une série d'Automaths lancée par le travail libre `?depuis=travail-libre` (« Quitter » mène alors à `/automaths`, pas au panier), une série lancée depuis « Mes séries » du prof `?depuis=series` (« Quitter » et le bouton de fin mènent à `/dashboard/teacher/series`), les automatismes du jour et une série donnée lancés depuis « Mon travail » `?depuis=mon-travail` (retour à `/dashboard/student/work`) (`src/lib/navigation/return-links.ts`, qui écrit le lien et le relit).

Pourquoi : la destination écrite dans le lien est la même après un lien partagé, dans un nouvel onglet ou après un rechargement, et le libellé peut l'annoncer avant le clic. Revenir là où on était, c'est le rôle du bouton retour du navigateur, que ce lien ne double pas.

**Libellé** : « Retour à… » / « Retour aux… » + la page parente. Jamais « Retour » seul, jamais une flèche seule.

**Modifications non enregistrées** : `confirmLeave="…"` demande confirmation avant de partir ; un refus annule la navigation, et le lien reste un vrai lien (pas de question sur un clic qui ouvre un nouvel onglet). Exemple : édition d'un deck SRS. **Quitter un contrôle noté** demande aussi confirmation : la tentative reste ouverte, les réponses tapées sont perdues et le chrono d'une course continue de tourner (`automathsQuitLink`). Pas de confirmation en entraînement.

**Garde** : `src/lib/__tests__/bouton-retour-sans-historique.test.ts` refuse tout `history.back()` hors de la page d'erreur.

```svelte
<div>
	<BackLink href="/dashboard/teacher/series" label="Retour aux séries" />
	<h1 class="text-3xl font-bold tracking-tight">Modifier la série</h1>
</div>

<!-- Page en pleine activité -->
<BackLink href="/automaths/panier" label="Quitter" kind="quit" />

<!-- Modifications non enregistrées -->
<BackLink
	href="/dashboard/teacher/srs/decks"
	label="Retour aux decks"
	confirmLeave={hasChanges ? 'Vous avez des modifications non sauvegardées. Quitter ?' : undefined}
/>
```

_Vérifié le 2026-12-08._

---

## Shadcn-svelte — inventaire et imports

**Emplacement** : `src/lib/components/ui/<composant>/`

**Règle d'import** : composants « simples » → import nommé ; composants « composés » (sous-parties) → import namespace `* as X`.

```svelte
<!-- Named import for atomic components -->
import {Button} from '#lib/components/ui/button/index.ts'; import {Input} from '#lib/components/ui/input/index.ts';
import
{Label} from '#lib/components/ui/label/index.ts'; import {Badge} from '#lib/components/ui/badge/index.ts';
import {Switch}
from '#lib/components/ui/switch/index.ts'; import {Textarea} from '#lib/components/ui/textarea/index.ts';
import {Separator}
from '#lib/components/ui/separator/index.ts'; import {Skeleton} from '#lib/components/ui/skeleton/index.ts';
import {Progress}
from '#lib/components/ui/progress/index.ts';

<!-- Namespace import for compound components -->
import * as Card from '#lib/components/ui/card/index.ts'; import * as Dialog from '#lib/components/ui/dialog/index.ts';
import * as DropdownMenu from '#lib/components/ui/dropdown-menu/index.ts'; import * as Sheet from '#lib/components/ui/sheet/index.ts';
import * as Tabs from '#lib/components/ui/tabs/index.ts'; import * as Collapsible from '#lib/components/ui/collapsible/index.ts';
import * as Avatar from '#lib/components/ui/avatar/index.ts'; import * as Accordion from '#lib/components/ui/accordion/index.ts';
```

**Composants disponibles** (dossiers dans `src/lib/components/ui/`) : accordion · alert · avatar · badge · breadcrumb · button · calendar · card · checkbox · collapsible · confirm-dialog · dialog · dropdown-menu · input · label · popover · progress · radio-group · scroll-area · separator · sheet · skeleton · slider · switch · table · tabs · textarea · tooltip.

### Snippets d'usage fréquents

```svelte
<!-- DropdownMenu with navigation link -->
<DropdownMenu.Item>
	<a href="/dashboard">Tableau de bord</a>
</DropdownMenu.Item>

<!-- Card compound -->
<Card.Root>
	<Card.Header><Card.Title>Titre</Card.Title></Card.Header>
	<Card.Content>…</Card.Content>
</Card.Root>

<!-- Dialog -->
<Dialog.Root bind:open>
	<Dialog.Trigger>…</Dialog.Trigger>
	<Dialog.Content>
		<Dialog.Header><Dialog.Title>…</Dialog.Title></Dialog.Header>
		…
	</Dialog.Content>
</Dialog.Root>
```

Les croix de `Dialog.Content` et de `Sheet.Content` sont nommées **« Fermer »** pour les lecteurs
d'écran (avant, « Close » : relevé par la revue a11y).
La croix de `Sheet.Content` (menu du site au téléphone) se touche sur 44 × 44 px, l'icône de
16 px au même endroit (écart E22 : 16 px était sous le minimum de 24 px de WCAG 2.5.8).

### ConfirmDialog (composant custom)

Boîte de confirmation réutilisable (titre + description + variante destructive). Props : `open` (`$bindable`), `title`, `description`, `onConfirm` (obligatoires) ; `variant` (`'destructive'` par défaut, ou `'default'`), `confirmLabel` / `cancelLabel` (libellés de `lore.actions` par défaut), `onCancel`, `onCloseAutoFocus` (où rendre le focus à la fermeture). `onConfirm` ou `onCancel` appelé, la boîte se ferme.

```svelte
import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte'; // ou : import {ConfirmDialog}
from '#lib/components/ui/confirm-dialog/index.ts';

<ConfirmDialog
	bind:open={showConfirm}
	title="Supprimer ?"
	description="Cette action est irréversible."
	variant="destructive"
	onConfirm={handleDelete}
/>
```

_Vérifié le 2026-12-08._

---

## IconActionButton — bouton d'action en icône seule

Barre d'actions où chaque bouton n'est qu'une icône (page « Ma série », 2026-12-09) :
`<IconActionButton label="Partager" description="Lien ou QR code de la série" icon={Share2} onclick={…} />`.
Le nom est l'`aria-label` ; nom et description s'affichent en infobulle (bits-ui, `Tooltip.Provider`
inclus). `disabledReason` (chaîne) rend le bouton indisponible sans le retirer du focus
(`aria-disabled`) et remplace la description dans l'infobulle. `variant="default"` pour l'action
principale (couleur d'accent), `ghost` par défaut.

## UserAvatar — avatars utilisateurs

Ne pas utiliser directement les primitives Shadcn Avatar. Utiliser **`UserAvatar`** :

```svelte
import UserAvatar from '#lib/components/UserAvatar.svelte';

<UserAvatar
  avatar_url={user.avatar_url}
  role={user.role}
  firstname={user.firstname}
  lastname={user.lastname}
  class="h-8 w-8"
  decorative={true}   <!-- set true when parent already provides a11y name -->
/>
```

Props : `avatar_url`, `role` (`'student'` par défaut), `firstname`, `lastname`, `class` (`h-10 w-10` par défaut), `decorative`, `loading`. `loading="lazy"` par défaut (`'eager'` possible pour un avatar toujours visible). Une photo Google n'est jamais affichée : l'image du rôle la remplace ([auth.md](../systeme/auth.md)).

_Vérifié le 2026-12-28._

---

## Éditeur de texte riche

**Composant** : `src/lib/components/rich-text/RichTextEditor.svelte` — unifié form + chat.

```svelte
import RichTextEditor from '#lib/components/rich-text/RichTextEditor.svelte';

<!-- Form mode (default) — bidirectionnel via htmlValue -->
let content = $state('');
<RichTextEditor bind:htmlValue={content} />

<!-- Chat mode — send callback, vidage après envoi -->
<RichTextEditor mode="chat" onSend={(json) => handleSend(json)} enterToSend />
```

Props clés : `preset` (`'full'` par défaut), `toolbar`, `minHeight`, `maxHeight`, `disabled`, `imageUpload`, `onchange`.  
`resourceGrades` / `resourceSuggestions` : niveau et suggestions du sélecteur `[[` (séance du cahier de texte seulement ; écrits dans le stockage de l'extension, propre à chaque éditeur — voir [ubumark § Ressources](../systeme/ubumark.md)).  
`activityCallouts` : encadrés d'activité (menu `/` en début de ligne, bouton « Activité ▾ ») — texte de la séance du cahier seulement, pas les travaux à faire (voir [editeur-riche § Encadrés](../systeme/editeur-riche.md)).  
`bind:jsonValue` (mode form) : le document de l'éditeur, à envoyer à un serveur qui attend du jsonb (messagerie). L'initialiser à `null`, pas à `undefined` : il suit alors chaque frappe, et il est aussi rempli quand le contenu vient de `htmlValue` sans frappe (brouillon repris). Ne jamais envoyer `htmlValue` à sa place.  
Section « Insertion » de la barre : droite graduée, tableau de variation, arbre de probabilité, cercle trigonométrique, QR code (bloc ubumark ` ```qr ` prérempli, sans nœud TipTap dédié).  
Section « Formule » : formule en ligne, modèles, bloc `$$...$$`, et **« Calcul aligné »** (calcul centré `array{rcl}` d'une ligne, curseur dedans ; Cmd+Entrée y ajoute une ligne — voir [ubumark § Formules](../systeme/ubumark.md#formules)).  
Création : l'éditeur TipTap naît dans `onMount`, après `await import('mathlive')` (le créer dès le montage changeait le moment où il apparaît : essayé et retiré, #2423) ; d’ici là la barre (et le bouton markdown) est inerte et « Chargement de l’éditeur… » s’affiche, annoncé par une région `role="status"` toujours présente. Import NU de MathLive en tête (`import 'mathlive'`, jamais d’import nommé) : côté serveur `mathlive` résout vers `mathlive-ssr`, sans `MathfieldElement` — garde : `__tests__/mathlive-imports-ssr.test.ts`. Si la création lève, la barre reste inerte et « L'éditeur n'a pas pu se charger » propose de recharger la page (`role="alert"`) au lieu d'un éditeur muet.  
Lire le contenu à l'envoi (`bind:this`, puis `getMarkdown()`) : vérifier d'abord `isReady()`. Tant que l'éditeur n'est pas créé (chargement en cours, ou échec), `getMarkdown()` rend `''` — l'enregistrer effacerait le contenu ; garder alors le contenu chargé (cahier de texte, `editorText`).  
Pour l'affichage seul : `RichTextDisplay.svelte` (pas d'éditeur).

_Vérifié le 2026-12-08._

---

## Notifications toast

```svelte
import {toaster} from '#lib/stores/toaster.svelte.ts'; toaster.success('Évaluation créée'); toaster.error('Erreur
lors de la sauvegarde'); toaster.warning('Aucun élève sélectionné'); toaster.info('Synchronisation en
cours…'); toaster.message('Message neutre'); // sans icône de statut
```

Wrapper sur `svelte-sonner`. Le Toaster est monté dans le layout racine (`AppToaster.svelte`) : cinq annonces visibles au plus sur ordinateur, une seule (la plus récente) au téléphone.

_Vérifié le 2026-12-08._

---

## Thème & taille de police

```svelte
import {theme} from '#lib/stores/theme.svelte.ts'; import {fontSize} from '#lib/stores/fontSize.svelte.ts';
theme.toggle(); // bascule clair/sombre (via mode-watcher) theme.dark; // boolean réactif fontSize.increase();
// +12,5 % (max 150 %) fontSize.decrease(); // −12,5 % (min 75 %) fontSize.reset(); // 100 % fontSize.size;
// scale actuelle (0.75–1.5) fontSize.canIncrease; // boolean
```

La variable CSS `--font-scale` est appliquée sur `<html>`. Le scaling n'affecte que `<main>` via des règles `calc()` dans `app.css`.

_Vérifié le 2026-12-08._

---

## Tailwind 4 — conventions

- **Mobile-first** : classes sans préfixe = mobile ; `sm:` / `md:` / `lg:` pour les breakpoints supérieurs.
- **Tokens sémantiques** (ne pas hard-coder les couleurs) : `bg-background`, `text-foreground`, `border-border`, `bg-muted`, `text-muted-foreground`, `bg-card`, `text-card-foreground`, `bg-popover`, `bg-accent`, `text-accent-foreground`, `text-destructive`.
- **`cn()` pour les classes conditionnelles** :

```svelte
import {cn} from '#lib/utils.ts';

<div class={cn('flex gap-2', isActive && 'bg-accent', className)}>…</div>
```

- **`prettier-plugin-tailwindcss`** est configuré : les classes sont triées automatiquement au `prettier --write`. Ne pas trier manuellement.
- Touch targets : les wrappers `MySelect` / `MyCheckbox` appliquent `min-height: 44px` via `@media (pointer: coarse)` — ne pas écraser cette règle.

_Vérifié le 2026-12-08._

---

> Voir aussi : [best-practices.md](svelte-typescript.md) · [quality-standards.md](qualite.md) · [architecture.md](../systeme/architecture-generale.md).

Revérifiée en entier le 2026-12-08 (`verifie:`).
