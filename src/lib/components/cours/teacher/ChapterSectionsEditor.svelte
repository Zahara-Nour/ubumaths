<!--
	ChapterSectionsEditor
	=====================

	Range les ressources d'un chapitre par MOMENT du cours (« Préparation »,
	« Le cours »…) plutôt que par type. Une section accueille les quatre types
	côte à côte, et tout se déplace au glisser-déposer.

	⚠️ L'ordre à l'intérieur d'une section est porté par `sectionOrder`, et NON
	par `displayOrder` : ce dernier reste l'ordre par type, et les quatre types
	vivent dans quatre tables. Seul `sectionOrder` les range ensemble.

	Modèle d'état, repris du kanban (`organisation/kanban/[boardId]`) :
	- l'état LOCAL est la source de vérité de l'affichage — le glisser-déposer
	  le mute directement, sans quoi le geste serait saccadé ;
	- chaque mutation prend un instantané avant d'appeler l'API, et le restaure
	  si l'appel échoue.

	Câblage svelte-dnd-action :
	- `onconsider` met à jour la liste visible PENDANT le geste ;
	- `onfinalize` valide la dépose → on renumérote et on persiste.
	- ⚠️ La bibliothèque injecte une copie « ombre » de l'élément tiré, avec le
	  MÊME identifiant : sans le suffixe dans la clé du `{#each}`, Svelte voit
	  deux éléments identiques. Et il faut TOUJOURS committer le dédoublonnage
	  au finalize, même sur une dépose sans effet, sinon l'ombre reste et
	  l'élément paraît grisé et intraînable.
	- ⚠️⚠️ D'où vient la ressource ne se lit QU'À LA PRISE (`origine`) : cette
	  ombre au même identifiant fait que, à la dépose, la zone survolée paraît
	  la contenir déjà. Le plan concluait « rien n'a bougé » et n'enregistrait
	  RIEN — le déplacement tenait à l'écran jusqu'au rechargement.

	Propriétaire (ADR 0029) : le MÊME éditeur sert le chapitre (`chapterId`) et
	le modèle de chapitre (`templateId`). Seuls changent la base des routes
	d'API et ce qui n'appartient qu'à une classe — la publication et la
	distribution des fiches n'existent que pour un chapitre. Les actions de
	formulaire (`?/deleteDocument`…) portent les mêmes noms sur les deux pages ;
	sur celle du modèle, « supprimer » veut dire RETIRER du modèle.

	Chapitre lié : un élément venu du modèle (`sourceId`) porte la marque
	« Modèle » ; il ne se corrige ni ne se supprime ici (il se corrige dans le
	modèle), il se MASQUE. Un élément masqué quitte le plan, sauf si
	l'interrupteur « Afficher ce qui est masqué » est allumé.

	Zone « Je vérifie que j'ai compris » (chantier `bilan-chapitre`, 2026-12-01) :
	une série qui a un TYPE (Cours, Méthodes…) va, chez l'élève, dans ce bloc en
	bas du chapitre, quelle que soit sa section. L'éditeur la montre donc là, rangée
	comme chez l'élève (`utils/chapter-check-block`), et NON dans une section ou
	« Non classé » : c'est le type, la partie et le groupe qui décident de sa place,
	pas le glisser-déposer. Ses gestes restent (forme, publication, masquage, retrait).

	@module components/cours/teacher/ChapterSectionsEditor
-->
<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import type {
		ChapterContentType,
		ChapterSection,
		ChapterDocument,
		ChapterExercise,
		EditableObjective,
		ChapterSeries,
		ChapterWorksheet
	} from '#lib/types/chapters.ts';
	import type { SectionContentKind } from '#lib/server/validation/chapter-sections.ts';
	import { dndzone, SHADOW_PLACEHOLDER_ITEM_ID, TRIGGERS, type DndEvent } from 'svelte-dnd-action';
	import { flip } from 'svelte/animate';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { resolve } from '$app/paths';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Switch } from '#lib/components/ui/switch/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import * as DropdownMenu from '#lib/components/ui/dropdown-menu/index.ts';
	import { ConfirmDialog } from '#lib/components/ui/confirm-dialog/index.ts';
	import PublicationToggle from './PublicationToggle.svelte';
	import { describePublication, pendingItems, type BatchItem } from './publish-batch';
	import { SERIES_TYPE_LABELS } from '#lib/validation/series-type.ts';
	import { buildCheckBlock } from '#lib/utils/chapter-check-block.ts';
	import { enhance } from '#lib/utils/enhance.ts';
	import {
		GripVertical,
		Pencil,
		Play,
		Trash2,
		Plus,
		Check,
		X,
		ExternalLink,
		FileText,
		ListChecks,
		BookOpen,
		ClipboardList,
		Layers,
		Puzzle,
		Eye,
		EyeOff
	} from '@lucide/svelte';
	import {
		avecMasquesASaPlace,
		empreinteAffichage,
		estOmbre,
		origineDuGlisser,
		remettreAuRang,
		resolveDrop,
		type DragOrigin
	} from './section-dnd';

	/**
	 * Ce que l'éditeur lit d'un élément, qu'il soit d'un chapitre ou d'un
	 * modèle. Un élément de modèle n'a ni publication, ni lien, ni masquage :
	 * ces champs sont donc facultatifs.
	 */
	type Placed = {
		id: string;
		sectionId: string | null;
		sectionOrder: number;
		publishedAt?: string | null;
		/** Élément du modèle que cette ligne relie ; `null` ou absent = propre. */
		sourceId?: string | null;
		hidden?: boolean;
	};
	type DocumentRow = Placed &
		Pick<ChapterDocument, 'title' | 'sourceType' | 'googleDriveUrl' | 'storagePath'>;
	type ExerciseRow = Placed & Pick<ChapterExercise, 'exerciseId'>;
	type ChecklistRow = Placed & EditableObjective;
	type WorksheetRow = Placed & Pick<ChapterWorksheet, 'worksheetId'> & { title: string | null };
	type SeriesRow = Placed &
		Pick<ChapterSeries, 'form' | 'seriesId'> & {
			title: string | null;
			/** Lien qui lance la série comme chez l'élève ; absent ou `null` = rien à lancer. */
			launchHref?: string | null;
			/** Type de série : une série typée va dans la zone « Je vérifie que j'ai compris ». */
			seriesType?: ChapterSeries['seriesType'];
			/** Rangement dans cette zone (partie, groupe), comme chez l'élève. */
			notion?: ChapterSeries['notion'];
			notionPart?: ChapterSeries['notionPart'];
			groupName?: ChapterSeries['groupName'];
			partName?: ChapterSeries['partName'];
		};
	/** Exercice Blocs rangé (`chapter_blockly_exercises`, mon-travail PR 5). */
	type BlocklyRow = Placed & {
		blocklyExerciseId: string;
		title: string | null;
		/** Archivé : il ne se publie plus ; déjà publié, il reste ouvert. */
		archived: boolean;
	};
	type SectionRow = Pick<ChapterSection, 'id' | 'title' | 'displayOrder'> & {
		sourceId?: string | null;
		/** Masquée dans ce chapitre : son contenu l'est avec elle (absent dans un modèle). */
		hidden?: boolean;
	};

	/** Le propriétaire du plan : un chapitre OU un modèle, jamais les deux. */
	type Owner =
		{ chapterId: string; templateId?: undefined } | { templateId: string; chapterId?: undefined };

	type Props = Owner & {
		sections: SectionRow[];
		documents: DocumentRow[];
		exercises: ExerciseRow[];
		checklistItems: ChecklistRow[];
		worksheets: WorksheetRow[];
		/** Séries rattachées au chapitre (`chapter_series`). */
		chapterSeries?: SeriesRow[];
		/** Exercices Blocs rangés (`chapter_blockly_exercises`). */
		chapterBlockly?: BlocklyRow[];
		/** Titres des exercices, par identifiant d'exercice. */
		exerciseDetails?: Record<string, { title: string | null }>;
		/**
		 * Fiches réellement distribuées, par identifiant de FICHE (et non de
		 * rattachement) : publier une fiche que personne n'a reçue ne la montre à
		 * personne, et le bouton doit le dire. Chapitre seulement.
		 */
		distributedWorksheetIds?: string[];
		/**
		 * Le professeur veut ajouter une ressource dans cette section.
		 *
		 * La boîte de dialogue vit dans la PAGE, pas ici : c'est elle qui connaît
		 * les exercices et les fiches disponibles, et qui porte déjà les actions
		 * de formulaire. Ce composant ne fait que désigner la cible.
		 */
		onAdd: (kind: SectionContentKind, sectionId: string | null) => void;
		/**
		 * Modifier un objectif : texte, groupe, modèles de questions.
		 *
		 * Sans ça, le plan ne saurait que supprimer : une coquille obligerait à
		 * refaire l'objectif, et sa publication avec.
		 */
		onEditChecklistItem: (item: EditableObjective) => void;
	};

	let {
		chapterId,
		templateId,
		sections,
		documents,
		exercises,
		checklistItems,
		worksheets,
		chapterSeries = [],
		chapterBlockly = [],
		exerciseDetails = {},
		distributedWorksheetIds = [],
		onAdd,
		onEditChecklistItem
	}: Props = $props();

	/** Le plan d'un modèle : ni publication, ni élèves. */
	const isTemplate = $derived(templateId !== undefined);

	/** Les routes d'API du propriétaire (mêmes chemins sous les deux bases). */
	const apiBase = $derived(
		templateId !== undefined
			? `/api/teacher/chapter-templates/${templateId}`
			: `/api/teacher/chapters/${chapterId}`
	);

	/** Les sections que ce chapitre masque (décision du 2026-10-14). */
	const sectionsMasquees = $derived(
		new Set(sections.filter((s) => s.hidden === true).map((s) => s.id))
	);

	/**
	 * Combien de choses ce chapitre masque — l'interrupteur n'existe que s'il y
	 * en a. Une section masquée compte UNE fois : son contenu, masqué avec elle
	 * par la base, n'est pas recompté.
	 */
	const nombreMasques = $derived(
		sectionsMasquees.size +
			[
				...documents,
				...exercises,
				...checklistItems,
				...worksheets,
				...chapterSeries,
				...chapterBlockly
			].filter(
				(e) => e.hidden === true && !(e.sectionId !== null && sectionsMasquees.has(e.sectionId))
			).length
	);

	const aucunMasque = $derived(nombreMasques === 0);

	/**
	 * Afficher, dans un chapitre lié, les éléments du modèle masqués.
	 *
	 * `$derived` ÉCRASABLE plutôt qu'un `$state` remis à zéro par un `$effect` :
	 * l'interrupteur l'allume, et il se recalcule à faux dès que `aucunMasque`
	 * change — le dernier masqué réaffiché éteint l'interrupteur, sans quoi le
	 * prochain élément masqué resterait affiché, barré, au lieu de quitter le plan.
	 */
	let afficherMasques = $derived.by(() => {
		void aucunMasque;
		return false;
	});

	/**
	 * Vue unifiée d'une ressource.
	 *
	 * ⚠️ `id` est `kind:contentId` et non l'identifiant de la ligne :
	 * svelte-dnd-action exige un `id` unique DANS TOUTE la zone, or les quatre
	 * tables ont chacune leurs propres identifiants. `contentId` garde la vraie
	 * clé, celle que l'API attend.
	 */
	type Ressource = {
		id: string;
		kind: SectionContentKind;
		contentId: string;
		label: string;
		typeLabel: string;
		publishedAt: string | null;
		/** Document seulement : où l'ouvrir. `null` pour les autres types. */
		openUrl: string | null;
		/** Fiche seulement : a-t-elle été distribuée ? */
		distributed?: boolean;
		/** Série seulement : la forme de lancement choisie (Q124 a). */
		seriesForm?: ChapterSeries['form'];
		/** Série seulement : sa page de modification (titre, notion, type de série). */
		editUrl?: string;
		/** Série seulement : la lancer comme un élève (« Tester »). */
		testUrl?: string | null;
		/** Exercice Blocs seulement : archivé, il ne se publie plus. */
		archived?: boolean;
		/** Élément du modèle relié par ce chapitre : il se masque, il ne se retouche pas. */
		linked: boolean;
		/** Masqué dans ce chapitre (affiché seulement quand l'interrupteur est allumé). */
		hidden: boolean;
	};

	type SectionLocale = {
		id: string;
		title: string;
		/** Section du modèle reliée : ni renommée ni supprimée depuis le chapitre. */
		linked: boolean;
		/** Masquée dans ce chapitre : affichée seulement quand l'interrupteur est allumé. */
		hidden: boolean;
		ressources: Ressource[];
	};

	const FLIP_MS = 200;

	/**
	 * Où va la suppression, pour chaque type.
	 *
	 * ⚠️ Le nom du champ diffère d'une action à l'autre — les quatre tables ont
	 * chacune la leur. Une table de correspondance fermée évite de le deviner
	 * dans le balisage, où l'erreur serait muette : le formulaire partirait, le
	 * serveur ne trouverait pas l'identifiant, et rien ne serait supprimé.
	 */
	const SUPPRESSION: Record<SectionContentKind, { action: string; champ: string }> = {
		checklistItem: { action: '?/deleteChecklistItem', champ: 'itemId' },
		exercise: { action: '?/unlinkExercise', champ: 'chapterExerciseId' },
		worksheet: { action: '?/unlinkWorksheet', champ: 'chapterWorksheetId' },
		document: { action: '?/deleteDocument', champ: 'documentId' },
		// Retirer = détacher : la série elle-même reste (S4).
		series: { action: '?/unlinkSeries', champ: 'chapterSeriesId' },
		// Retirer du chapitre : l'exercice reste ouvert à la classe (Q24).
		blockly: { action: '?/unlinkBlockly', champ: 'chapterBlocklyId' }
	};

	/** Ce que `PublicationToggle` attend : « checklistItem » s'y dit « checklist ». */
	const TYPE_PUBLICATION: Record<SectionContentKind, ChapterContentType> = {
		checklistItem: 'checklist',
		exercise: 'exercise',
		worksheet: 'worksheet',
		document: 'document',
		series: 'series',
		blockly: 'blockly'
	};

	/**
	 * Libellé de la forme d'une série, et la forme vers laquelle le bouton
	 * bascule : Flash-cards → Saisie → Contrôle blanc → Flash-cards.
	 */
	const FORMES_SERIE: Record<
		ChapterSeries['form'],
		{ label: string; autre: ChapterSeries['form'] }
	> = {
		flash: { label: 'Flash-cards', autre: 'typing' },
		typing: { label: 'Saisie', autre: 'interactive' },
		interactive: { label: 'Contrôle blanc', autre: 'flash' }
	};

	/** Le menu « Ajouter », dans l'ordre où le professeur les cherche. */
	const TYPES_AJOUTABLES = [
		{ kind: 'checklistItem' as const, label: 'Objectif', icon: ListChecks },
		{ kind: 'exercise' as const, label: capitaliser(lore.learning.exercise), icon: BookOpen },
		{ kind: 'worksheet' as const, label: 'Fiche', icon: ClipboardList },
		{ kind: 'document' as const, label: 'Document', icon: FileText },
		{ kind: 'series' as const, label: 'Série', icon: Layers },
		{ kind: 'blockly' as const, label: 'Exercice Blocs', icon: Puzzle }
	];

	function capitaliser(mot: string): string {
		return mot.charAt(0).toUpperCase() + mot.slice(1);
	}

	// `Set` natif et non `SvelteSet` : il est local à cette fonction pure, jamais
	// lu de façon réactive. Le rendre réactif coûterait sans rien apporter —
	// `dedupeById` du kanban fait le même choix.
	function dedupeById<T extends { id: string }>(items: T[]): T[] {
		const vus = new Set<string>();
		const sortie: T[] = [];
		for (const item of items) {
			if (vus.has(item.id)) continue;
			vus.add(item.id);
			sortie.push(item);
		}
		return sortie;
	}

	function dndKey(item: { id: string }): string {
		return estOmbre(item) ? `${item.id}_dnd-shadow` : item.id;
	}

	/** Ce que toute ressource tient de sa ligne : publication, lien, masquage. */
	function etat(e: Placed): Pick<Ressource, 'publishedAt' | 'linked' | 'hidden'> {
		return {
			publishedAt: e.publishedAt ?? null,
			linked: (e.sourceId ?? null) !== null,
			hidden: e.hidden === true
		};
	}

	/**
	 * Toutes les ressources du plan, avec la section où elles sont rangées. Les
	 * éléments masqués n'y sont que si le professeur a demandé à les voir.
	 */
	function toutesLesRessources(
		avecMasques = afficherMasques
	): { ressource: Ressource; sectionId: string | null }[] {
		return (
			[
				...documents.map((d) => ({
					sectionId: d.sectionId,
					ordre: d.sectionOrder,
					ressource: {
						id: `document:${d.id}`,
						kind: 'document' as const,
						contentId: d.id,
						label: d.title,
						typeLabel: 'Document',
						...etat(d),
						// Le même calcul que `DocumentCard` : un document déposé passe par
						// la route signée, un Drive garde son URL d'origine.
						openUrl:
							d.sourceType === 'google_drive'
								? (d.googleDriveUrl ?? null)
								: d.storagePath
									? `/api/documents/${d.id}`
									: null
					}
				})),
				...exercises.map((e) => ({
					sectionId: e.sectionId,
					ordre: e.sectionOrder,
					ressource: {
						id: `exercise:${e.id}`,
						kind: 'exercise' as const,
						contentId: e.id,
						// Un exercice sans titre reste un exercice : mieux vaut un repère
						// qu'une ligne vide que le professeur ne saura pas identifier.
						label: exerciseDetails[e.exerciseId]?.title ?? 'Exercice sans titre',
						typeLabel: 'Exercice',
						...etat(e),
						openUrl: null
					}
				})),
				...checklistItems.map((c) => ({
					sectionId: c.sectionId,
					ordre: c.sectionOrder,
					ressource: {
						id: `checklistItem:${c.id}`,
						kind: 'checklistItem' as const,
						contentId: c.id,
						label: c.content,
						typeLabel: 'Objectif',
						...etat(c),
						openUrl: null
					}
				})),
				...worksheets.map((w) => ({
					sectionId: w.sectionId,
					ordre: w.sectionOrder,
					ressource: {
						id: `worksheet:${w.id}`,
						kind: 'worksheet' as const,
						contentId: w.id,
						label: w.title ?? 'Fiche sans titre',
						typeLabel: 'Fiche',
						...etat(w),
						openUrl: null,
						distributed: distributedWorksheetIds.includes(w.worksheetId)
					}
				})),
				...chapterBlockly.map((b) => ({
					sectionId: b.sectionId,
					ordre: b.sectionOrder,
					ressource: {
						id: `blockly:${b.id}`,
						kind: 'blockly' as const,
						contentId: b.id,
						label: b.title ?? 'Exercice Blocs sans titre',
						typeLabel: 'Exercice Blocs',
						...etat(b),
						openUrl: resolve('/(public)/blocs/exercices/[id]', { id: b.blocklyExerciseId }),
						archived: b.archived
					}
				})),
				// Une série typée n'est dans aucune zone : elle va dans « Je vérifie que j'ai compris ».
				...chapterSeries
					.filter((cs) => !cs.seriesType)
					.map((cs) => ({
						sectionId: cs.sectionId,
						ordre: cs.sectionOrder,
						ressource: ressourceSerie(cs)
					}))
			]
				// Tri secondaire sur le libellé : `section_order` vaut 0 par défaut,
				// donc tout ce qui n'a jamais été rangé est à égalité.
				.filter(({ ressource }) => avecMasques || !ressource.hidden)
				.sort(
					(a, b) => a.ordre - b.ordre || a.ressource.label.localeCompare(b.ressource.label, 'fr')
				)
				.map(({ ressource, sectionId }) => ({ ressource, sectionId }))
		);
	}

	function ressourceSerie(cs: SeriesRow): Ressource {
		return {
			id: `series:${cs.id}`,
			kind: 'series',
			contentId: cs.id,
			label: cs.title ?? 'Série sans titre',
			typeLabel: cs.seriesType ? SERIES_TYPE_LABELS[cs.seriesType] : 'Série',
			...etat(cs),
			openUrl: null,
			seriesForm: cs.form,
			editUrl: `/dashboard/teacher/series/${cs.seriesId}/edit`,
			testUrl: cs.launchHref
		};
	}

	/**
	 * La zone « Je vérifie que j'ai compris » : les séries typées, rangées comme
	 * chez l'élève. Recalculée depuis les props (rien ne s'y glisse).
	 */
	const blocVerification = $derived(
		buildCheckBlock(
			chapterSeries
				// Comme dans les sections : un masqué, ou une série d'une section masquée,
				// n'apparaît que si l'interrupteur est allumé.
				.filter(
					(cs) =>
						cs.seriesType &&
						(afficherMasques ||
							(cs.hidden !== true &&
								!(cs.sectionId !== null && sectionsMasquees.has(cs.sectionId))))
				)
				.map((cs) => ({
					seriesType: cs.seriesType ?? null,
					notion: cs.notion ?? null,
					notionPart: cs.notionPart ?? null,
					groupName: cs.groupName ?? null,
					partName: cs.partName ?? null,
					ressource: ressourceSerie(cs),
					// Dans une section masquée, elle revient avec sa section, pas seule.
					masquee: cs.sectionId !== null && sectionsMasquees.has(cs.sectionId)
				}))
		)
	);

	function instantanerSections(avecMasquees = afficherMasques): SectionLocale[] {
		const toutes = toutesLesRessources();
		return [...sections]
			.sort((a, b) => a.displayOrder - b.displayOrder)
			.filter((s) => avecMasquees || s.hidden !== true)
			.map((s) => ({
				id: s.id,
				title: s.title,
				linked: (s.sourceId ?? null) !== null,
				hidden: s.hidden === true,
				ressources: toutes.filter((r) => r.sectionId === s.id).map((r) => r.ressource)
			}));
	}

	function instantanerNonClassees(): Ressource[] {
		return toutesLesRessources()
			.filter((r) => r.sectionId === null)
			.map((r) => r.ressource);
	}

	// L'état local est la source de vérité de l'affichage pendant les gestes.
	// Il n'est PAS re-synchronisé depuis le serveur : chaque mutation persiste
	// et se restaure en cas d'échec, comme sur le kanban. Recharger pendant un
	// glisser rendrait le geste saccadé.
	let sectionsLocales = $state<SectionLocale[]>(instantanerSections());
	let nonClassees = $state<Ressource[]>(instantanerNonClassees());

	/**
	 * Chaque zone (clé `''` = « Non classé »), masqués COMPRIS, dans l'ordre.
	 * Hors `$state` : elle ne pilote aucun affichage, elle sert à enregistrer un
	 * rangement sans faire perdre leur rang aux masqués (`avecMasquesASaPlace`).
	 */
	let zonesCompletes = instantanerZonesCompletes();

	/**
	 * Toutes les sections, masquées comprises, dans l'ordre : réordonner les
	 * seules visibles mettrait une section masquée à égalité de rang.
	 */
	let sectionsCompletes = instantanerSections(true);

	function cleZone(sectionId: string | null): string {
		return sectionId ?? '';
	}

	function instantanerZonesCompletes(): Map<string, Ressource[]> {
		const zones = new Map<string, Ressource[]>();
		for (const { ressource, sectionId } of toutesLesRessources(true)) {
			const cle = cleZone(sectionId);
			zones.set(cle, [...(zones.get(cle) ?? []), ressource]);
		}
		return zones;
	}

	/**
	 * Empreinte de CE QUI EXISTE ET DE CE QUI S'AFFICHE — jamais du rangement.
	 *
	 * ⚠️ Deux exigences contraires se rencontrent ici. L'état local doit rester
	 * la source de vérité PENDANT un glisser, sinon le geste saccade ; mais tout
	 * ce que le professeur change depuis le plan revient par les props, après
	 * `refreshAll()`.
	 *
	 * ⚠️⚠️ Les IDENTIFIANTS ne suffisent pas, et c'est contre-intuitif : publier
	 * un contenu ou corriger le texte d'un objectif ne change aucun identifiant.
	 * Une empreinte qui ne retiendrait qu'eux figerait l'affichage sur
	 * l'instantané d'origine — le badge resterait « Préparé », et comme
	 * `PublicationToggle` calcule son champ caché depuis `publishedAt`, chaque
	 * clic renverrait `published=true` : DÉPUBLIER deviendrait impossible sans
	 * recharger. Sur une fiche, republier redistribue à toute la classe.
	 *
	 * Ces champs-là ne bougent jamais pendant un glisser — seuls `section_id` et
	 * `section_order` bougent, et ils sont volontairement absents. L'invariant
	 * du geste tient donc toujours.
	 */
	// L'interrupteur des masqués change ce qui s'affiche : il entre dans
	// l'empreinte, et reconstruit le plan comme une publication le ferait.
	let empreinte = $derived(
		(afficherMasques ? 'masques|' : '') +
			empreinteAffichage({
				sections,
				documents,
				exercises,
				checklistItems,
				worksheets,
				distributedWorksheetIds,
				series: chapterSeries,
				blockly: chapterBlockly
			})
	);

	// Volontairement hors `$state` : cette valeur ne pilote aucun affichage, elle
	// ne sert qu'à ne pas rejouer l'effet pour la même empreinte.
	//
	// Elle démarre vide plutôt qu'à `empreinte` : lire un `$derived` ici n'en
	// capturerait que la valeur initiale, ce que Svelte signale à juste titre.
	// L'effet la remplit à son premier passage, en reconstruisant un instantané
	// identique à celui d'origine — même props, même résultat.
	let derniereEmpreinte = '';

	$effect(() => {
		if (empreinte === derniereEmpreinte) return;
		derniereEmpreinte = empreinte;
		sectionsLocales = instantanerSections();
		nonClassees = instantanerNonClassees();
		zonesCompletes = instantanerZonesCompletes();
		sectionsCompletes = instantanerSections(true);
	});

	let busy = $state(false);
	let editingSectionId = $state<string | null>(null);
	let editTitle = $state('');
	let isAddingSection = $state(false);
	let newSectionTitle = $state('');

	async function appeler(url: string, init: RequestInit, echec: string): Promise<boolean> {
		try {
			const reponse = await fetch(url, {
				headers: { 'Content-Type': 'application/json' },
				...init
			});

			if (!reponse.ok) {
				// Le serveur rend un message utile (« cette section n'appartient pas
				// à ce chapitre ») : le montrer plutôt qu'un texte générique.
				const corps = await reponse.json().catch(() => null);
				toaster.error(corps?.message ?? echec);
				return false;
			}

			return true;
		} catch {
			toaster.error(echec);
			return false;
		}
	}

	/**
	 * Persiste l'ordre d'une zone, en renumérotant de 0 à n la zone ENTIÈRE :
	 * les masqués cachés y gardent leur place, sinon ils tomberaient à égalité
	 * de rang avec un visible.
	 */
	async function persisterZone(sectionId: string | null, liste: Ressource[]): Promise<boolean> {
		const cle = cleZone(sectionId);
		const zone = avecMasquesASaPlace(zonesCompletes.get(cle) ?? [], liste);
		if (zone.length === 0) return true;

		const ok = await appeler(
			`${apiBase}/sections/assign`,
			{
				method: 'POST',
				body: JSON.stringify({
					sectionId,
					items: zone.map((r, i) => ({ kind: r.kind, id: r.contentId, sectionOrder: i }))
				})
			},
			'Impossible de ranger les ressources'
		);

		if (ok) {
			// Ce qui est rangé ici n'est plus ailleurs : un masqué déplacé (masqués
			// affichés) ne doit pas revenir dans sa zone de départ.
			const ici = new Set(zone.map((r) => r.id));
			for (const [autre, contenu] of zonesCompletes) {
				if (autre !== cle)
					zonesCompletes.set(
						autre,
						contenu.filter((r) => !ici.has(r.id))
					);
			}
			zonesCompletes.set(cle, zone);
		}
		return ok;
	}

	// ===== Glisser-déposer : les ressources =====

	function poserZone(sectionId: string | null, liste: Ressource[]) {
		if (sectionId === null) {
			nonClassees = liste;
			return;
		}
		const section = sectionsLocales.find((s) => s.id === sectionId);
		if (section) section.ressources = liste;
	}

	/**
	 * D'où part la ressource en cours de glisser.
	 *
	 * Volontairement hors `$state` : cette valeur ne pilote aucun affichage. Elle
	 * se pose à la PRISE, et c'est tout l'enjeu — au moment de la dépose, les
	 * zones ne disent plus d'où vient la ressource (cf. `DragOrigin`).
	 */
	let origine: DragOrigin | null = null;

	function ressourcesConsider(sectionId: string | null, event: CustomEvent<DndEvent<Ressource>>) {
		if (event.detail.info.trigger === TRIGGERS.DRAG_STARTED) {
			origine = origineDuGlisser(sectionId, event.detail.items, event.detail.info.id);
		}
		poserZone(sectionId, dedupeById(event.detail.items));
	}

	async function ressourcesFinalize(
		sectionId: string | null,
		event: CustomEvent<DndEvent<Ressource>>
	) {
		const depart = origine;

		// Instantané de TOUTES les zones avant mutation — un déplacement entre
		// sections en touche deux. La ressource tirée en est RETIRÉE, ombre ou
		// non : la restauration la remet elle-même à son rang de départ, et
		// l'instantané qui la porterait encore en ferait un doublon. Deux lignes
		// de même clé, et le `{#each}` des sections lève `each_key_duplicate`.
		const horsTiree = (r: { id: string }) => !estOmbre(r) && r.id !== event.detail.info.id;
		const instantane = {
			sections: sectionsLocales.map((s) => ({
				id: s.id,
				ressources: s.ressources.filter(horsTiree)
			})),
			nonClassees: nonClassees.filter(horsTiree)
		};

		const arrivee = dedupeById(event.detail.items);
		// TOUJOURS committer, même sur une dépose sans effet : sinon l'ombre du
		// `consider` précédent reste dans l'état et l'élément paraît grisé.
		poserZone(sectionId, arrivee);

		const deplaceId = event.detail.info.id;

		// La décision vit dans `section-dnd.ts`, où elle est testée sans avoir à
		// fabriquer d'événement de souris.
		const issue = resolveDrop(depart, sectionId, arrivee, deplaceId);

		if (issue.kind === 'ignored') return;

		if (issue.kind === 'moved') {
			// La retirer de sa zone d'origine : la bibliothèque ne gère que la
			// zone qui reçoit.
			if (issue.from === null) {
				nonClassees = nonClassees.filter((r) => r.id !== deplaceId);
			} else {
				const source = sectionsLocales.find((s) => s.id === issue.from);
				if (source) source.ressources = source.ressources.filter((r) => r.id !== deplaceId);
			}
		}

		// Ce qu'on s'apprête à enregistrer devient le nouveau point de départ :
		// au clavier, un même glisser enchaîne plusieurs déposes.
		origine = { zone: sectionId, index: arrivee.findIndex((r) => r.id === deplaceId) };

		busy = true;
		const ok = await persisterZone(sectionId, arrivee);
		busy = false;

		if (!ok) {
			const tiree = arrivee.find((r) => r.id === deplaceId);

			// Prise manquée : on ne sait pas d'où la ressource venait, donc on ne
			// touche à rien. La remettre « quelque part » la ferait sauter d'une
			// section à l'autre ; l'effacer la ferait passer pour supprimée. Le
			// message d'erreur a déjà dit que le rangement n'a pas pris.
			if (!tiree || !depart) return;

			// Restauration : toutes les zones reviennent à l'instantané, puis la
			// ressource retourne d'où elle venait — l'instantané ne la porte plus.
			sectionsLocales = sectionsLocales.map((s) => {
				const snap = instantane.sections.find((i) => i.id === s.id);
				return snap ? { ...s, ressources: [...snap.ressources] } : s;
			});
			nonClassees = [...instantane.nonClassees];
			origine = depart;
			reposer(depart, tiree);
		}
	}

	/** Remet une ressource là d'où elle venait, quand le rangement est refusé. */
	function reposer(depart: DragOrigin, ressource: Ressource) {
		if (depart.zone === null) {
			nonClassees = remettreAuRang(nonClassees, depart.index, ressource);
			return;
		}

		const section = sectionsLocales.find((s) => s.id === depart.zone);
		if (section) section.ressources = remettreAuRang(section.ressources, depart.index, ressource);
	}

	// ===== Glisser-déposer : les sections =====

	/**
	 * D'où part la section en cours de glisser — même règle que les ressources :
	 * son ombre occupe déjà le rang d'arrivée quand la dépose arrive, et relire
	 * la liste à ce moment-là ferait conclure « rien n'a bougé ».
	 *
	 * Les sections n'ont qu'UNE zone : seul le rang compte, d'où `zone: null`.
	 */
	let origineSection: DragOrigin | null = null;

	function sectionsConsider(event: CustomEvent<DndEvent<SectionLocale>>) {
		if (event.detail.info.trigger === TRIGGERS.DRAG_STARTED) {
			origineSection = origineDuGlisser(null, event.detail.items, event.detail.info.id);
		}
		sectionsLocales = dedupeById(event.detail.items);
	}

	async function sectionsFinalize(event: CustomEvent<DndEvent<SectionLocale>>) {
		const depart = origineSection;
		// La section tirée est retirée de l'instantané, ombre ou non : la
		// restauration la remet à son rang, et un doublon de clé ferait lever
		// `each_key_duplicate` au rendu.
		const instantane = sectionsLocales.filter((s) => !estOmbre(s) && s.id !== event.detail.info.id);
		const apres = dedupeById(event.detail.items);
		sectionsLocales = apres;

		const deplaceId = event.detail.info.id;
		if (resolveDrop(depart, null, apres, deplaceId).kind === 'ignored') return;

		// Le rang qu'on s'apprête à enregistrer devient le nouveau point de départ.
		origineSection = { zone: null, index: apres.findIndex((s) => s.id === deplaceId) };

		// Les sections masquées cachées gardent leur rang (après celle qu'elles suivaient).
		const toutes = avecMasquesASaPlace(sectionsCompletes, apres);

		busy = true;
		const ok = await appeler(
			`${apiBase}/sections/reorder`,
			{
				method: 'POST',
				body: JSON.stringify({
					sections: toutes.map((s, i) => ({ id: s.id, displayOrder: i }))
				})
			},
			'Impossible de réordonner les sections'
		);
		busy = false;
		if (ok) sectionsCompletes = toutes;

		if (!ok) {
			// La section déplacée ne figure plus dans l'instantané : on la remet à
			// son rang de départ. Origine inconnue : on ne touche à rien, plutôt
			// que de la faire sauter ailleurs ou de la faire disparaître.
			const remise = apres.find((s) => s.id === deplaceId);
			if (!remise || !depart) return;

			sectionsLocales = remettreAuRang(instantane, depart.index, remise);
			origineSection = depart;
		}
	}

	// ===== Sections : créer, renommer, supprimer =====

	async function ajouterSection() {
		const titre = newSectionTitle.trim();
		if (!titre) return;

		busy = true;
		try {
			const reponse = await fetch(`${apiBase}/sections`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ title: titre })
			});

			if (!reponse.ok) {
				const corps = await reponse.json().catch(() => null);
				toaster.error(corps?.message ?? 'Impossible de créer la section');
				return;
			}

			const { section } = await reponse.json();
			sectionsLocales = [
				...sectionsLocales,
				{ id: section.id, title: section.title, linked: false, hidden: false, ressources: [] }
			];
			newSectionTitle = '';
			isAddingSection = false;
			toaster.success('Section ajoutée');
		} catch {
			toaster.error('Impossible de créer la section');
		} finally {
			busy = false;
		}
	}

	async function renommerSection(sectionId: string) {
		const titre = editTitle.trim();
		if (!titre) return;

		const section = sectionsLocales.find((s) => s.id === sectionId);
		if (!section) return;
		const ancienTitre = section.title;

		section.title = titre;
		editingSectionId = null;

		busy = true;
		const ok = await appeler(
			`${apiBase}/sections/${sectionId}`,
			{ method: 'PATCH', body: JSON.stringify({ title: titre }) },
			'Impossible de renommer la section'
		);
		busy = false;

		if (!ok) section.title = ancienTitre;
	}

	async function supprimerSection(sectionId: string) {
		const instantaneSections = [...sectionsLocales];
		const instantaneNonClassees = [...nonClassees];

		const section = sectionsLocales.find((s) => s.id === sectionId);
		if (!section) return;

		// Ses ressources ne disparaissent PAS : elles retombent en « Non classé »,
		// exactement ce que fait `on delete set null (section_id)` en base.
		nonClassees = [...nonClassees, ...section.ressources];
		sectionsLocales = sectionsLocales.filter((s) => s.id !== sectionId);

		busy = true;
		const ok = await appeler(
			`${apiBase}/sections/${sectionId}`,
			{ method: 'DELETE' },
			'Impossible de supprimer la section'
		);
		busy = false;

		if (ok) {
			// Le message dit ce qui NE s'est PAS passé : la crainte, ici, c'est de
			// perdre des ressources avec la section.
			toaster.success('Section supprimée — ses ressources sont passées en « Non classé »');
		} else {
			sectionsLocales = instantaneSections;
			nonClassees = instantaneNonClassees;
		}
	}

	// ===== Sections : masquer, réafficher (chapitre seulement) =====

	/** La section dont on demande confirmation avant de la masquer. */
	let sectionAMasquer = $state<{ id: string; title: string } | null>(null);
	let confirmerMasquage = $state(false);
	let formMasquerSection: HTMLFormElement | undefined = $state();

	function demanderMasquage(section: SectionLocale) {
		sectionAMasquer = { id: section.id, title: section.title };
		confirmerMasquage = true;
	}

	// ===== Tout publier (chapitre seulement) =====

	/** Ce dont on demande confirmation avant de le publier d'un coup. */
	let lotAPublier = $state<{ titre: string; items: BatchItem[] } | null>(null);
	let confirmerPublication = $state(false);
	let publicationEnCours = $state(false);
	let formToutPublier: HTMLFormElement | undefined = $state();

	/** Les éléments encore préparés d'une liste (l'ombre d'un glisser n'en est pas un). */
	function aPublier(ressources: Ressource[]): BatchItem[] {
		return pendingItems(
			ressources
				.filter((r) => !estOmbre(r) && r.id !== SHADOW_PLACEHOLDER_ITEM_ID)
				.map((r) => ({ ...r, contentType: TYPE_PUBLICATION[r.kind] }))
		);
	}

	function demanderPublication(titre: string, items: BatchItem[]) {
		lotAPublier = { titre, items };
		confirmerPublication = true;
	}

	/** Les séries d'un groupe du bloc « Je vérifie », sans celles d'une section masquée. */
	function seriesDuGroupe(groupe: {
		series: { ressource: Ressource; masquee: boolean }[];
	}): Ressource[] {
		return groupe.series.filter((s) => !s.masquee).map((s) => s.ressource);
	}

	const groupesVerification = $derived(blocVerification.flatMap((partie) => partie.groups));

	function commencerEdition(section: SectionLocale) {
		editingSectionId = section.id;
		editTitle = section.title;
	}
</script>

<!--
	La marque d'un élément venu du modèle, dans un chapitre lié. Courte, parce
	qu'elle se répète sur chaque ligne ; son titre dit ce qu'elle implique.
-->
{#snippet marqueModele()}
	<Badge
		variant="outline"
		class="shrink-0 border-primary/40 text-primary"
		title="Vient du modèle : il se corrige dans le modèle, et se masque ici"
	>
		Modèle
	</Badge>
{/snippet}

<!-- Publier d'un coup ce qui est encore préparé : chapitre seulement, après confirmation. -->
{#snippet boutonToutPublier(titre: string, ressources: Ressource[])}
	{@const items = isTemplate ? [] : aPublier(ressources)}
	{#if items.length > 0}
		<Button
			variant="outline"
			size="sm"
			class="shrink-0"
			disabled={busy || publicationEnCours}
			aria-label="Tout publier ({items.length}) : {titre}"
			onclick={() => demanderPublication(titre, items)}
		>
			<Eye class="mr-1 h-4 w-4" />
			Tout publier ({items.length})
		</Button>
	{/if}
{/snippet}

<!-- Masquer une section : chapitre seulement, après confirmation. -->
{#snippet boutonMasquerSection(section: SectionLocale)}
	{#if !isTemplate}
		<Button
			variant="ghost"
			size="icon"
			disabled={busy}
			title="Masquer la section dans ce chapitre"
			aria-label="Masquer la section {section.title}"
			onclick={() => demanderMasquage(section)}
		>
			<EyeOff class="h-4 w-4" />
		</Button>
	{/if}
{/snippet}

{#snippet ligneRessource(ressource: Ressource, masquee: boolean, glissable: boolean)}
	{#if glissable}
		<GripVertical class="h-4 w-4 shrink-0 cursor-grab text-muted-foreground" />
	{/if}
	<Badge variant="secondary" class="shrink-0">{ressource.typeLabel}</Badge>
	{#if ressource.linked}
		{@render marqueModele()}
	{/if}
	<span
		class="min-w-0 flex-1 basis-40 truncate text-sm {ressource.hidden
			? 'text-muted-foreground line-through'
			: ''}">{ressource.label}</span
	>
	{#if ressource.hidden}
		<Badge variant="outline" class="shrink-0 text-muted-foreground">Masqué</Badge>
	{/if}

	<!--
			Pendant un glisser, la bibliothèque duplique la ligne : afficher ses
			boutons sur la copie donnerait deux fois la même suppression, et le
			second envoi porterait sur une ligne déjà supprimée.
		-->
	{#if !estOmbre(ressource) && ressource.id !== SHADOW_PLACEHOLDER_ITEM_ID}
		<!-- Un objectif du modèle se corrige dans le modèle (Q2), pas ici. -->
		{#if ressource.kind === 'checklistItem' && !ressource.linked}
			<Button
				variant="ghost"
				size="icon-sm"
				class="shrink-0"
				aria-label="Modifier {ressource.label}"
				onclick={() => {
					const item = checklistItems.find((c) => c.id === ressource.contentId);
					if (item) onEditChecklistItem(item);
				}}
			>
				<Pencil class="h-4 w-4" />
			</Button>
		{/if}

		{#if ressource.kind === 'series' && ressource.seriesForm && ressource.linked}
			<!-- La forme d'une série du modèle se choisit dans le modèle. -->
			<span class="shrink-0 text-xs text-muted-foreground">
				{FORMES_SERIE[ressource.seriesForm].label}
			</span>
		{:else if ressource.kind === 'series' && ressource.seriesForm}
			{@const forme = FORMES_SERIE[ressource.seriesForm]}
			<!--
					La forme se change d'un clic, en boucle sur les trois. Le bouton
					affiche la forme ACTUELLE, son titre dit vers laquelle il bascule.
				-->
			<form method="POST" action="?/setSeriesForm" use:enhance class="shrink-0">
				<input type="hidden" name="chapterSeriesId" value={ressource.contentId} />
				<input type="hidden" name="form" value={forme.autre} />
				<Button
					type="submit"
					variant="outline"
					size="sm"
					disabled={busy}
					title="Passer en {FORMES_SERIE[forme.autre].label.toLowerCase()}"
					aria-label="Forme de {ressource.label} : {forme.label}. Passer en {FORMES_SERIE[
						forme.autre
					].label.toLowerCase()}"
				>
					{forme.label}
				</Button>
			</form>
		{/if}

		{#if ressource.testUrl}
			<Button
				variant="ghost"
				size="icon-sm"
				class="shrink-0"
				href={ressource.testUrl}
				aria-label="Tester {ressource.label}"
				title="Tester la série comme un élève"
			>
				<Play class="h-4 w-4" />
			</Button>
		{/if}

		{#if ressource.kind === 'series' && ressource.editUrl && !ressource.linked}
			<!-- Titre, notion et type de série se changent sur la page de la série. -->
			<Button
				variant="ghost"
				size="icon-sm"
				class="shrink-0"
				href={ressource.editUrl}
				aria-label="Modifier la série {ressource.label}"
				title="Modifier la série (titre, notion, type)"
			>
				<Pencil class="h-4 w-4" />
			</Button>
		{/if}

		{#if ressource.openUrl}
			<Button
				variant="ghost"
				size="icon-sm"
				href={ressource.openUrl}
				target="_blank"
				rel="noopener noreferrer"
				class="shrink-0"
				aria-label="Ouvrir {ressource.label}"
			>
				<ExternalLink class="h-4 w-4" />
			</Button>
		{/if}

		<!--
				Publier n'existe que pour une classe : un modèle ne donne rien aux
				élèves. Un élément masqué n'est jamais publié — il se réaffiche
				d'abord.
			-->
		{#if ressource.archived}
			<!--
				Archivé : il ne s'ouvre plus à la classe, donc ne se publie plus (point 5).
				Le badge reste sur une ligne encore publiée (R7) et dans un modèle (R6).
			-->
			<Badge
				variant="secondary"
				class="shrink-0"
				title="Cet exercice est archivé : il ne se publie plus">Archivé</Badge
			>
		{/if}
		{#if !isTemplate && !ressource.hidden && !masquee && !(ressource.archived && !ressource.publishedAt)}
			<PublicationToggle
				contentType={TYPE_PUBLICATION[ressource.kind]}
				itemId={ressource.contentId}
				publishedAt={ressource.publishedAt}
				distributed={ressource.distributed}
			/>
		{/if}

		{#if masquee}
			<!-- Il revient avec sa section, pas seul. -->
		{:else if ressource.linked}
			<!--
					Élément du modèle : on ne le supprime pas du chapitre, on le
					masque (« pas cette année »). Il revient d'un clic.
				-->
			<form method="POST" action="?/setHidden" use:enhance class="shrink-0">
				<input type="hidden" name="contentType" value={TYPE_PUBLICATION[ressource.kind]} />
				<input type="hidden" name="itemId" value={ressource.contentId} />
				<input type="hidden" name="hidden" value={ressource.hidden ? 'false' : 'true'} />
				<Button
					type="submit"
					variant="ghost"
					size="sm"
					disabled={busy}
					title={ressource.hidden
						? 'Remettre dans le plan, non publié'
						: 'Retirer du plan de ce chapitre, sans toucher au modèle'}
					aria-label="{ressource.hidden ? 'Réafficher' : 'Masquer'} {ressource.label}"
				>
					{#if ressource.hidden}
						<Eye class="mr-1 h-4 w-4" />
						Réafficher
					{:else}
						<EyeOff class="mr-1 h-4 w-4" />
						Masquer
					{/if}
				</Button>
			</form>
		{:else}
			<form method="POST" action={SUPPRESSION[ressource.kind].action} use:enhance class="shrink-0">
				<input type="hidden" name={SUPPRESSION[ressource.kind].champ} value={ressource.contentId} />
				<Button
					type="submit"
					variant="ghost"
					size="icon-sm"
					disabled={busy}
					class="text-destructive"
					title={isTemplate
						? 'Retirer du modèle — il reste chez les classes qui l’ont déjà publié'
						: undefined}
					aria-label={isTemplate
						? `Retirer ${ressource.label} du modèle`
						: `Retirer ${ressource.label} du chapitre`}
				>
					<Trash2 class="h-4 w-4" />
				</Button>
			</form>
		{/if}
	{/if}
{/snippet}

{#snippet zoneRessources(sectionId: string | null, liste: Ressource[], masquee = false)}
	<!--
		Une section masquée ne reçoit rien et ne laisse rien partir : un élément
		y naîtrait publiable, et un élément sorti resterait masqué ailleurs, sans
		moyen de le réafficher.
	-->
	<div
		class="flex min-h-16 flex-col gap-1 px-3 py-2"
		use:dndzone={{
			items: liste,
			type: 'chapter-resource',
			flipDurationMs: FLIP_MS,
			dragDisabled: busy || masquee,
			dropFromOthersDisabled: masquee,
			dropTargetStyle: { outline: '2px dashed var(--color-ring)', outlineOffset: '4px' }
		}}
		onconsider={(e: CustomEvent<DndEvent<Ressource>>) => ressourcesConsider(sectionId, e)}
		onfinalize={(e: CustomEvent<DndEvent<Ressource>>) => ressourcesFinalize(sectionId, e)}
	>
		{#each liste as ressource (dndKey(ressource))}
			<div
				animate:flip={{ duration: FLIP_MS }}
				class="flex flex-wrap items-center gap-x-2 gap-y-1 rounded-md border bg-card px-2 py-1.5
					{ressource.id === SHADOW_PLACEHOLDER_ITEM_ID || estOmbre(ressource) ? 'opacity-40' : ''}"
			>
				{@render ligneRessource(ressource, masquee, true)}
			</div>
		{/each}
	</div>

	<!--
		⚠️ HORS de la zone : `svelte-dnd-action` apparie ses enfants DIRECTS avec
		`items` par index. Dans une section vide — et un chapitre neuf en a six —
		la zone aurait 0 élément et 1 enfant : ce paragraphe deviendrait
		traînable, annoncé comme élément de liste aux lecteurs d'écran, et le
		tirer produirait une ligne fantôme puis un rangement refusé. La hauteur
		minimale de la zone suffit à garder une cible de dépose.
	-->
	{#if liste.length === 0}
		<p class="px-3 pb-1 text-center text-sm text-muted-foreground italic">
			Glissez une ressource ici, ou ajoutez-en une.
		</p>
	{/if}
{/snippet}

<!--
	⚠️ HORS de la zone de dépose : `dndzone` considère chaque enfant direct
	comme un élément déplaçable. Le bouton y deviendrait traînable, et la
	bibliothèque compterait un élément de plus que la liste.
-->
{#snippet menuAjout(sectionId: string | null)}
	<div class="px-3 pb-1">
		<DropdownMenu.Root>
			<DropdownMenu.Trigger>
				{#snippet child({ props })}
					<Button {...props} variant="ghost" size="sm" class="text-muted-foreground">
						<Plus class="mr-2 h-4 w-4" />
						Ajouter
					</Button>
				{/snippet}
			</DropdownMenu.Trigger>
			<DropdownMenu.Content align="start">
				{#each TYPES_AJOUTABLES as type (type.kind)}
					<DropdownMenu.Item onclick={() => onAdd(type.kind, sectionId)}>
						<type.icon class="mr-2 h-4 w-4" />
						{type.label}
					</DropdownMenu.Item>
				{/each}
			</DropdownMenu.Content>
		</DropdownMenu.Root>
	</div>
{/snippet}

<div class="space-y-4">
	<!--
		Interrupteur des masqués : seulement s'il y en a. Masquer est un choix de
		la classe (« pas cette année ») ; le plan reste lisible quand le modèle
		est riche, et rien n'est perdu.
	-->
	{#if !isTemplate && nombreMasques > 0}
		<div class="flex items-center gap-2">
			<Switch
				id="afficher-masques"
				checked={afficherMasques}
				onCheckedChange={(v: boolean) => (afficherMasques = v)}
			/>
			<Label for="afficher-masques" class="cursor-pointer text-sm">
				Afficher ce qui est masqué ({nombreMasques})
			</Label>
		</div>
	{/if}

	<div
		class="space-y-4"
		use:dndzone={{
			items: sectionsLocales,
			type: 'chapter-section',
			flipDurationMs: FLIP_MS,
			dragDisabled: busy || editingSectionId !== null,
			dropTargetStyle: { outline: '2px dashed var(--color-ring)', outlineOffset: '4px' }
		}}
		onconsider={sectionsConsider}
		onfinalize={sectionsFinalize}
	>
		{#each sectionsLocales as section (dndKey(section))}
			<div animate:flip={{ duration: FLIP_MS }}>
				<Card.Root class={estOmbre(section) ? 'opacity-40' : ''}>
					<Card.Header class="flex flex-row flex-wrap items-center gap-2 space-y-0">
						<GripVertical class="h-4 w-4 shrink-0 cursor-grab text-muted-foreground" />

						{#if editingSectionId === section.id}
							<Input
								bind:value={editTitle}
								class="flex-1"
								aria-label="Titre de la section"
								onkeydown={(e: KeyboardEvent) => {
									if (e.key === 'Enter') renommerSection(section.id);
									if (e.key === 'Escape') editingSectionId = null;
								}}
							/>
							<Button
								variant="ghost"
								size="icon"
								disabled={busy}
								aria-label="Valider le titre de {section.title}"
								onclick={() => renommerSection(section.id)}
							>
								<Check class="h-4 w-4" />
							</Button>
							<Button
								variant="ghost"
								size="icon"
								aria-label="Annuler le renommage de {section.title}"
								onclick={() => (editingSectionId = null)}
							>
								<X class="h-4 w-4" />
							</Button>
						{:else if section.hidden}
							<!--
								Section masquée (interrupteur allumé) : barrée, elle ne se
								renomme ni ne se supprime ; elle se réaffiche, son contenu
								revient non publié.
							-->
							<Card.Title class="flex-1 text-lg text-muted-foreground line-through"
								>{section.title}</Card.Title
							>
							{#if section.linked}
								{@render marqueModele()}
							{/if}
							<Badge variant="outline" class="shrink-0 text-muted-foreground">Masquée</Badge>
							<form method="POST" action="?/setSectionHidden" use:enhance class="shrink-0">
								<input type="hidden" name="sectionId" value={section.id} />
								<input type="hidden" name="hidden" value="false" />
								<Button
									type="submit"
									variant="ghost"
									size="sm"
									disabled={busy}
									title="Son contenu revient dans le plan, non publié"
									aria-label="Réafficher la section {section.title}"
								>
									<Eye class="mr-1 h-4 w-4" />
									Réafficher la section
								</Button>
							</form>
						{:else if section.linked}
							<!--
								Section du modèle : son titre suit le modèle. Elle se range
								(glisser) et se masque, mais ne se renomme ni ne se supprime d'ici.
							-->
							<Card.Title class="min-w-24 flex-1 text-lg">{section.title}</Card.Title>
							{@render marqueModele()}
							<!-- Un seul bloc : sur téléphone, les actions passent à la ligne ensemble. -->
							<div class="ml-auto flex items-center">
								{@render boutonToutPublier(section.title, section.ressources)}
								{@render boutonMasquerSection(section)}
							</div>
						{:else}
							<Card.Title class="min-w-24 flex-1 text-lg">{section.title}</Card.Title>
							<!-- Un seul bloc : sur téléphone, les actions passent à la ligne ensemble. -->
							<div class="ml-auto flex items-center">
								{@render boutonToutPublier(section.title, section.ressources)}
								<Button
									variant="ghost"
									size="icon"
									aria-label="Renommer la section {section.title}"
									onclick={() => commencerEdition(section)}
								>
									<Pencil class="h-4 w-4" />
								</Button>
								<Button
									variant="ghost"
									size="icon"
									disabled={busy}
									aria-label="Supprimer la section {section.title}"
									onclick={() => supprimerSection(section.id)}
								>
									<Trash2 class="h-4 w-4 text-destructive" />
								</Button>
								{@render boutonMasquerSection(section)}
							</div>
						{/if}
					</Card.Header>

					<Card.Content class="p-0 pb-3">
						{@render zoneRessources(section.id, section.ressources, section.hidden)}
						{#if !section.hidden}
							{@render menuAjout(section.id)}
						{/if}
					</Card.Content>
				</Card.Root>
			</div>
		{/each}
	</div>

	<!--
		« Non classé » reste TOUJOURS affiché côté professeur, même vide : c'est
		une cible de dépose. La masquer quand elle est vide retirerait le seul
		endroit où sortir une ressource d'une section.
	-->
	<Card.Root class="border-dashed">
		<Card.Header class="space-y-1">
			<div class="flex flex-wrap items-center gap-2">
				<Card.Title class="flex-1 text-lg">Non classé</Card.Title>
				{@render boutonToutPublier('Non classé', nonClassees)}
			</div>
			<Card.Description>
				{#if isTemplate}
					Ces ressources ne sont dans aucune section du modèle.
				{:else}
					Ces ressources ne sont dans aucune section. Les élèves les voient en fin de chapitre.
				{/if}
			</Card.Description>
		</Card.Header>
		<Card.Content class="p-0 pb-3">
			{@render zoneRessources(null, nonClassees)}
			{@render menuAjout(null)}
		</Card.Content>
	</Card.Root>

	{#if blocVerification.length > 0}
		<!--
			Pas de zone de dépose : la place d'une série typée vient de son type, de
			sa partie et de son groupe (page de la série), pas du glisser-déposer.
		-->
		<Card.Root data-zone="bloc-verification">
			<Card.Header class="space-y-1">
				<div class="flex flex-wrap items-center gap-2">
					<Card.Title class="flex-1 text-lg">Je vérifie que j’ai compris</Card.Title>
					{@render boutonToutPublier(
						'Je vérifie que j’ai compris',
						groupesVerification.flatMap(seriesDuGroupe)
					)}
				</div>
				<Card.Description>
					Les séries qui ont un type, rangées comme les élèves les voient en bas du chapitre : par
					partie, puis par groupe. Leur type, leur partie et leur groupe se changent sur la page de
					la série.
				</Card.Description>
			</Card.Header>
			<Card.Content class="space-y-4 pb-3">
				{#each blocVerification as partie (partie.key)}
					<div class="space-y-3">
						{#if partie.title}
							<h3 class="text-base font-semibold">{partie.title}</h3>
						{/if}
						{#each partie.groups as groupe (groupe.key)}
							<div class="space-y-1">
								<div class="flex flex-wrap items-center gap-2">
									<h4 class="flex-1 text-sm font-medium text-muted-foreground">{groupe.title}</h4>
									<!-- Un seul groupe : le bouton du bloc suffit. -->
									{#if groupesVerification.length > 1}
										{@render boutonToutPublier(
											partie.title ? `${partie.title} · ${groupe.title}` : groupe.title,
											seriesDuGroupe(groupe)
										)}
									{/if}
								</div>
								{#each groupe.series as serie (serie.ressource.id)}
									<div
										class="flex flex-wrap items-center gap-x-2 gap-y-1 rounded-md border bg-card px-2 py-1.5"
									>
										{@render ligneRessource(serie.ressource, serie.masquee, false)}
									</div>
								{/each}
							</div>
						{/each}
					</div>
				{/each}
			</Card.Content>
		</Card.Root>
	{/if}

	{#if isAddingSection}
		<div class="flex items-center gap-2">
			<Input
				bind:value={newSectionTitle}
				placeholder="Nom de la section"
				aria-label="Nom de la nouvelle section"
				onkeydown={(e: KeyboardEvent) => {
					if (e.key === 'Enter') ajouterSection();
					if (e.key === 'Escape') isAddingSection = false;
				}}
			/>
			<Button disabled={busy || !newSectionTitle.trim()} onclick={ajouterSection}>Ajouter</Button>
			<Button variant="ghost" onclick={() => (isAddingSection = false)}>Annuler</Button>
		</div>
	{:else}
		<Button variant="outline" onclick={() => (isAddingSection = true)}>
			<Plus class="mr-2 h-4 w-4" />
			Ajouter une section
		</Button>
	{/if}

	{#if !isTemplate}
		<ConfirmDialog
			bind:open={confirmerPublication}
			title="Tout publier dans « {lotAPublier?.titre ?? ''} » ?"
			description={lotAPublier ? describePublication(lotAPublier.items) : ''}
			confirmLabel="Tout publier"
			variant="default"
			onConfirm={() => formToutPublier?.requestSubmit()}
		/>
		<form
			bind:this={formToutPublier}
			method="POST"
			action="?/publishMany"
			use:enhance={() => {
				publicationEnCours = true;
				return async ({ update }) => {
					await update();
					publicationEnCours = false;
				};
			}}
			class="hidden"
		>
			<input type="hidden" name="items" value={JSON.stringify(lotAPublier?.items ?? [])} />
		</form>
		<ConfirmDialog
			bind:open={confirmerMasquage}
			title="Masquer la section « {sectionAMasquer?.title ?? ''} » ?"
			description="Tout son contenu sera masqué et dépublié : les élèves ne le verront plus. La réafficher fait revenir son contenu dans le plan, non publié."
			confirmLabel="Masquer la section"
			variant="default"
			onConfirm={() => formMasquerSection?.requestSubmit()}
		/>
		<form
			bind:this={formMasquerSection}
			method="POST"
			action="?/setSectionHidden"
			use:enhance
			class="hidden"
		>
			<input type="hidden" name="sectionId" value={sectionAMasquer?.id ?? ''} />
			<input type="hidden" name="hidden" value="true" />
		</form>
	{/if}
</div>
