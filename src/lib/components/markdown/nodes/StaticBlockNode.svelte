<!--
	StaticBlockNode — bloc SANS trou, rendu tel quel
	================================================

	Les blocs qui ne portent jamais de saisie : liste, tableau, code, citation,
	séparateur, vidéo et figures (courbe, tableau de variations, arbre, cercle
	trigonométrique, droite graduée, figure, diagramme statistique).

	Utilisé par l'énoncé des questions à trous (`FillBlanksInput`), qui traite
	lui-même paragraphes, formules, images et titres (trous, mode flash,
	correction) : sans ce composant, ces blocs disparaissaient en silence de
	l'énoncé. Même rendu que `MarkdownRenderer`.

	@module components/markdown/nodes/StaticBlockNode
-->
<script lang="ts">
	import type { BlockNode } from '#lib/ubumark/index.ts';
	import HorizontalRule from './HorizontalRule.svelte';
	import ListNode from './ListNode.svelte';
	import TableNode from './TableNode.svelte';
	import VideoDisplay from './VideoDisplay.svelte';
	import CodeBlock from './CodeBlock.svelte';
	import Blockquote from './Blockquote.svelte';
	import VariationTable from './VariationTable.svelte';
	import ProbabilityTree from './ProbabilityTree.svelte';
	import TrigCircle from './TrigCircle.svelte';
	import NumberLine from './NumberLine.svelte';
	import Courbe from './Courbe.svelte';
	import StatChart from './StatChart.svelte';
	import FigureBlock from './FigureBlock.svelte';
	import QrBlock from './QrBlock.svelte';
	import Engrenages from './Engrenages.svelte';
	import Tri from './Tri.svelte';
	import ScratchBlock from './ScratchBlock.svelte';
	import Horloge from './Horloge.svelte';
	import Partage from './Partage.svelte';
	import Espace from './Espace.svelte';
	import Operation from './Operation.svelte';
	import Collection from './Collection.svelte';
	import Monnaie from './Monnaie.svelte';
	import SchemaBarres from './SchemaBarres.svelte';
	import ChoiceBlock from './ChoiceBlock.svelte';
	import RangerPlacer from './RangerPlacer.svelte';
	import AssocierPlacer from './AssocierPlacer.svelte';
	import TrousEtiquettes from './TrousEtiquettes.svelte';
	import TortueProgramme from './TortueProgramme.svelte';
	import RobotCode from './RobotCode.svelte';
	import Labyrinthe from './Labyrinthe.svelte';
	import Rayer from './Rayer.svelte';
	import Traverser from './Traverser.svelte';
	import Yohaku from './Yohaku.svelte';
	import Tableur from './Tableur.svelte';
	import Echiquier from './Echiquier.svelte';
	import Motif from './Motif.svelte';
	import PythonAEcrire from './PythonAEcrire.svelte';
	import CalculProgramme from './CalculProgramme.svelte';

	interface Props {
		node: BlockNode;
	}

	let { node }: Props = $props();
</script>

{#if node.type === 'horizontal-rule'}
	<HorizontalRule />
{:else if node.type === 'list'}
	<ListNode ordered={node.ordered} start={node.start} items={node.items} columns={node.columns} />
{:else if node.type === 'table'}
	<TableNode
		header={node.header}
		rows={node.rows}
		alignments={node.alignments}
		transpose={node.transpose}
		cross={node.cross}
	/>
{:else if node.type === 'video'}
	<VideoDisplay
		src={node.src}
		alt={node.alt}
		provider={node.provider}
		videoId={node.videoId}
		sizeClass={node.sizeClass}
		widthPercent={node.widthPercent}
		alignment={node.alignment}
		controls={node.controls}
		autoplay={node.autoplay}
		loop={node.loop}
		muted={node.muted}
	/>
{:else if node.type === 'code-block'}
	<CodeBlock code={node.code} language={node.language} />
{:else if node.type === 'blockquote'}
	<Blockquote children={node.children} callout={node.callout} />
{:else if node.type === 'variation-table'}
	<VariationTable {node} />
{:else if node.type === 'probability-tree'}
	<ProbabilityTree {node} />
{:else if node.type === 'trig-circle'}
	<TrigCircle {node} />
{:else if node.type === 'number-line'}
	<NumberLine {node} />
{:else if node.type === 'courbe'}
	<Courbe {node} />
{:else if node.type === 'figure'}
	<FigureBlock {node} />
{:else if node.type === 'stat-chart'}
	<StatChart {node} />
{:else if node.type === 'qr'}
	<QrBlock {node} />
{:else if node.type === 'engrenages'}
	<Engrenages {node} />
{:else if node.type === 'tri'}
	<Tri {node} />
{:else if node.type === 'scratch'}
	<ScratchBlock {node} />
{:else if node.type === 'horloge'}
	<Horloge {node} />
{:else if node.type === 'partage'}
	<Partage {node} />
{:else if node.type === 'espace'}
	<Espace {node} />
{:else if node.type === 'operation'}
	<Operation {node} />
{:else if node.type === 'collection'}
	<Collection {node} />
{:else if node.type === 'monnaie'}
	<Monnaie {node} />
{:else if node.type === 'schema-barres'}
	<SchemaBarres {node} />
{:else if node.type === 'choice'}
	<ChoiceBlock {node} />
{:else if node.type === 'ranger'}
	<RangerPlacer {node} />
{:else if node.type === 'associer'}
	<AssocierPlacer {node} />
{:else if node.type === 'trous'}
	<TrousEtiquettes {node} />
{:else if node.type === 'tortue'}
	<TortueProgramme {node} />
{:else if node.type === 'calcul'}
	<CalculProgramme {node} />
{:else if node.type === 'robot'}
	<RobotCode {node} />
{:else if node.type === 'labyrinthe'}
	<Labyrinthe {node} />
{:else if node.type === 'rayer'}
	<Rayer {node} />
{:else if node.type === 'traverser'}
	<Traverser {node} />
{:else if node.type === 'yohaku'}
	<Yohaku {node} />
{:else if node.type === 'tableur'}
	<Tableur {node} />
{:else if node.type === 'echiquier'}
	<Echiquier {node} />
{:else if node.type === 'motif'}
	<Motif {node} />
{:else if node.type === 'python-a-ecrire'}
	<PythonAEcrire {node} />
{/if}
