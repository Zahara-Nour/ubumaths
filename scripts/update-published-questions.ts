/**
 * Corriger des modèles de questions DÉJÀ PUBLIÉS, par mise à jour directe
 * ======================================================================
 *
 * ⚠️ SIMULATION PAR DÉFAUT : rien n'est écrit sans `--publier`.
 *
 * `create-questions.ts` ne touche jamais un modèle publié. Ce script le fait, mais seulement
 * pour les ids listés EXPLICITEMENT dans un lot de `LOTS` (décisions de David du 2026-10-01 :
 * modèles du second degré relus, et modèles des suites corrigés en place, qui restent publiés).
 *
 * Chaque cible a son fichier JSON (modèle complet en camelCase, avec ses `testSpecs`). Pour
 * chaque cible :
 *  - le modèle est relu en base ; le fichier doit porter le même `id` ;
 *  - seuls `variations`, `options`, `test_specs`, `title`, `description`, `level`, `delay` sont
 *    écrits ; ⚠️ `delay` n'est donc plus une garde : relancer un ancien lot réécrit le temps
 *    de son instantané (chantier `tableau-signes`, 2026-11-03) ;
 *    tout autre champ du fichier (classes, consigne…) doit être
 *    IDENTIQUE à la base, sinon arrêt ; `status` n'est jamais écrit ;
 *  - `shared` : seul l'AJOUT de `cleanCoefficients: true` s'écrit (valeur = `shared` de la
 *    base + l'option, `relecture/shared-clean-coefficients.ts`) ; tout autre écart = arrêt ;
 *  - `checkTemplate` doit passer sur le modèle tel qu'il sera en base ;
 *  - la simulation affiche le diff ancien/nouveau par champ ;
 *  - après écriture, la ligne est relue et comparée champ par champ.
 * S'arrête à la première erreur.
 *
 * Usage :
 *   pnpm tsx scripts/update-published-questions.ts --lot <lot>            (simulation, diff)
 *   pnpm tsx scripts/update-published-questions.ts --lot <lot> --publier  (écrit)
 *   lots : second-degre, suites, derivation, textcolor-2de, niveaux-2de-probabilites,
 *          textcolor-hors-2de, tracer-droites-2de, tableau-signes-2de, valeur-absolue-droite-2de,
 *          resoudre-graphique-droite-3, somme-vecteurs-2de, triangle-cm-6, blockly-6-210,
 *          blockly-5-106, variable-e, totaux-ce, horloges-ce-zeros, motifs-allumettes,
 *          cp-demi-droite, factoriser-impossible-1spe, quotient-simplifie-1spe,
 *          decimaux-erreurs-6, operations-erreurs-6, series-2de-arithmetique, series-2de-calcul,
 *          binomiale-erreurs-tcomp, geometrie-reperee-erreurs-1spe, calcul-litteral-erreurs-3,
 *          convexite-erreurs-tspe, logarithme-erreurs-tcomp, cercle-erreurs-6, fonctions-erreurs-3,
 *          logarithme-erreurs-tspe, series-2de-information, division-erreurs-6,
 *          ajustement-erreurs-tcomp, series-2de-vecteurs, fractions-erreurs-6,
 *          produit-scalaire-erreurs-tspe, statistiques-erreurs-3, angles-erreurs-6,
 *          binomiale-erreurs-tspe, series-2de-equations, fonctions-lineaires-erreurs-3,
 *          proportionnalite-erreurs-6, equations-espace-erreurs-tspe, equa-diff-erreurs-tcomp,
 *          pourcentages-erreurs-6, trigo-erreurs-tspe, equations-erreurs-3, symetrie-erreurs-6,
 *          series-2de-variations, integration-erreurs-tcomp, equa-diff-erreurs-tspe,
 *          vecteurs-erreurs-3, perimetres-aires-erreurs-6, series-2de-statistiques,
 *          densite-erreurs-tcomp, integrales-erreurs-tspe, series-2de-reference,
 *          fonctions-affines-erreurs-3, algebre-erreurs-6, grands-nombres-erreurs-tspe,
 *          series-2de-droites, triangles-erreurs-6, series-1gen-lineaire,
 *          trigonometrie-erreurs-3, durees-erreurs-6, series-1gen-ajustement,
 *          racine-carree-erreurs-3, probabilites-erreurs-6, probabilites-erreurs-3,
 *          series-2de-signe, volumes-erreurs-6, espace-erreurs-3, series-1gen-second-degre,
 *          series-2de-tableaux-croises, series-1gen-geometriques, series-1gen-independance,
 *          series-1gen-exponentielles, priorites-erreurs-5, relatifs-erreurs-4, relatifs-erreurs-5,
 *          relatifs-calculs-erreurs-5, fractions-erreurs-4, symetrie-erreurs-5, inverse-erreurs-4,
 *          triangles-erreurs-5, puissances-erreurs-4, ecarts-modeles-contenu, fractions-erreurs-5,
 *          programmes-erreurs-4, proportionnalite-erreurs-5, parallelogrammes-erreurs-5,
 *          pythagore-erreurs-4, calcul-litteral-erreurs-4, puissances-erreurs-5,
 *          calcul-litteral-erreurs-5, statistiques-erreurs-4, statistiques-erreurs-5,
 *          equations-erreurs-4, milieux-erreurs-4, equations-erreurs-5, ratios-erreurs-4,
 *          fonctions-erreurs-5, pourcentages-erreurs-4, volumes-erreurs-5,
 *          espace-erreurs-4, ecarts-modeles-pool, mots-proposes
 *   … --seulement <id8>[,<id8>]   restreint aux cibles dont l'id commence ainsi
 *   … --sans-diff                 simulation sans le diff (preuves rouges seulement)
 */
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { checkTemplate } from '#lib/questions/review/check-template.ts';
import { runAllTestSpecs } from '#lib/questions/test-spec-runner.ts';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import type { TablesUpdate } from '#lib/types/database.ts';
import { argValue, createScriptClient, hasFlag } from './relecture/common';
import { canonique, sharedAEcrire } from './relecture/shared-clean-coefficients';

// ============================================================================
// CIBLES — ids explicites, rien d'autre n'est touché
// ============================================================================

interface Lot {
	dossier: string;
	cibles: readonly string[];
}

const SECOND_DEGRE: readonly string[] = [
	'1acb6d47-5d88-4ccf-830f-98dc57d0022c', // Apprivoiser 4 — nature de l'extremum
	'a0089728-f07a-46ba-8109-7550d2ac800d', // Racines 1 — vérifier une racine
	'2dd2b712-3687-4910-ab92-378c46125129', // Racines 2 → 3 — racine évidente
	'18e26873-dca0-4c73-bc23-f181e0164a66', // Racines 3 → 2 — racines, forme factorisée
	'1b1a6d7b-d776-491b-b2bc-b2bc9fe629fe', // Racines 4 — forme non complètement factorisée
	'9f00da01-a030-4697-8d69-20c380fa0b78', // Apprivoiser 6 — axe de symétrie
	'2871990c-21d1-4d96-a2df-897ee2a1cc5c', // Apprivoiser 1 — reconnaître un polynôme
	'87140df3-ed7a-4afc-98d9-dcd4d43e65bb', // Apprivoiser 9 — forme canonique lue
	'56b1803f-f707-49a9-a0b7-3e6b8220f2d7', // Apprivoiser 5 — sommet
	'f8ccc8b6-b5ec-4fce-9c74-8dd1520bb709', // Vrai ou Faux 1
	'b48d72dd-e93b-4f5c-ac81-117ff1c2c79c', // Apprivoiser 8 — signe
	'44b58fce-45ec-4979-819f-e4bdb8540944', // Apprivoiser 2 — reconnaître la forme
	'd1648508-035e-4a2f-abce-87592365038f', // Identités remarquables 9 (seconde)
	'eae2ff6a-5e46-445b-bfa6-02cadb6d956a' // Apprivoiser 7 — racines lues (courbe, Q57)
];

/** Suites 1re SPE (docs/archive/wip/suites-1spe-progress.md, lot 1) */
const SUITES: readonly string[] = [
	'8ed02829-51de-40e2-af77-8fa47d01ea98', // Arithmétiques › calculer un terme 3 — u_a quelconque (n'est plus le double du 4)
	'a8b51d16-261f-4acd-a2c2-933d3ea9bab5', // Arithmétiques › calculer un terme 4 — terme éloigné, rang inférieur
	'7703e625-8a3e-48bd-b4d3-245201766457', // Apprivoiser › calculer un terme 1 — n² − bn, (−1)ⁿ × n
	'79d69593-e815-496c-b429-637a1cd68b4d', // Apprivoiser › calculer un terme 2 — u₁ : u_n² + c, u_n/2 + c
	'1239554b-d442-4be6-8867-d9dc38311999', // Apprivoiser › calculer un terme 3 — u₂ : relations avec n
	'0af4bf32-b97e-493d-bea4-917b6bbdf6f2', // Apprivoiser › deviner 1 — liste à partir de u₁
	'fc921674-ee4f-488c-9fe4-5598795c0508', // Apprivoiser › deviner 2 — liste à partir de u₁
	'95c38330-063f-4ade-b1ae-152b84bce20f', // Apprivoiser › deviner 3 — liste à partir de u₁
	'158ecaa4-7fa7-4313-a6be-bf60fc538ab6', // Apprivoiser › écriture des termes 1 — description
	// Instantanés du lot 1 laissés tels quels (rien à corriger le 2026-10-01), ajoutés le
	// 2026-10-03 pour que leurs corrections futures passent par ce script
	'7247dbb0-eeb4-49f0-9c54-4b6ce26f2db8', // Arithmétiques › calculer un terme 1
	'337d31c3-5d6b-4bd0-b9da-f025ddb26145', // Arithmétiques › calculer un terme 2
	'1315d326-1a4b-4abc-af93-f8ab9aeecc66', // Arithmétiques › déterminer la raison 1
	'c23840b6-f01c-4d33-ac40-4c5f9c2b6eab', // Arithmétiques › déterminer la raison 2
	'849aabbc-4576-4644-a5c6-5b840b4dbbb9' // Limites › déterminer une limite 1
];

/** Dérivation 1re SPE (branche feat/derivation-1spe) */
const DERIVATION: readonly string[] = [
	'74d77343-34b9-4259-94c2-c9e2c473b052' // Apprivoiser › calculer une dérivée 2 — attendu sans variable x, variations k√x, kxⁿ, kx + b
];

/** Seconde : `\textcolor` écrit hors `$…$` s'affichait en LaTeX brut (docs/archive/wip/questions-2de-progress.md,
 *  § 56, § 59) ; seules les variations changent, régénérées par les générateurs du lot */
const TEXTCOLOR_2DE: readonly string[] = [
	'7ca1d2da-5519-4968-b903-5003ed4b1502', // classes-c › Lire un histogramme
	'7a56029d-3c3b-4dcd-a7fc-c94912d9d80f', // classes-c › Lire un polygone des fréquences cumulées
	'b7c71958-5d88-4828-87d7-5a4964fcb1d1', // classes-c › Classe médiane d'une série regroupée en classes
	'b73677c8-0bb9-4e8d-af79-3a45d30a6a11', // classes-c › Comparer deux séries sur leurs boîtes à moustaches
	'de146ac1-f0fb-413c-996e-3132a1f02f7e', // evolutions-a › Variation absolue d'une grandeur
	'11f91d46-82c7-4dca-8812-e85b7bd93ae2', // evolutions-a › Pourcentage d'un pourcentage
	'afbfa8c6-ad87-40ed-83e9-2e29cec24480', // evolutions-a › Pourcentages de pourcentages : effectifs
	'5b3bef9f-f2b0-49e0-8b15-9ef7d19c9c4b', // evolutions-a › Effectifs, proportions et pourcentages
	'42c19a19-4533-4dc5-81a3-2dba70b5cdb4', // fonctions-a › Point d'une courbe : image et antécédent
	'ef92701a-a752-42b5-9873-7aa9f2035166', // indicateurs-b › Écart type d'une série
	'a4de4154-a681-48b9-802a-f5f1b9df6fb9', // indicateurs-b › Moyenne après l'ajout ou le retrait d'une valeur
	'82ba1365-0c8f-4d04-bce2-4c314748e291', // indicateurs-b › Interpréter un quartile
	'893eb3cd-4c8e-4957-b739-844bcb4caaa7', // indicateurs-b › Comparer deux séries : moyenne et écart type
	'6b2b7055-f935-4481-98b2-f0704be3a0f3', // indicateurs-b › Comparer deux séries : médiane et écart interquartile
	'0cecc7f2-9741-4d83-ad08-99b5d0c3007c', // signes-a › Signe des fonctions de référence
	'23908ef7-a9ac-4218-a8a7-5faf479a8158', // signes-a › Signe de la fonction valeur absolue
	'71c7933f-edca-45b8-9847-b180a8c05196', // signes-a › Signe de la fonction carré
	'6670b161-4120-44a4-a6fd-22c8db71d2a1', // signes-a › Fonction affine : variations, signe et droite
	'6bb5ff09-34ba-401b-a7d5-8edb76d9dee0', // signes-a › Signe d'un produit, sans tableau
	'80826238-a393-4840-b6be-b115dbfae8d7', // signes-a › Signe d'un quotient, sans tableau
	// 9c7ab1c7 (signes-b › Tableau de signes d'un quotient) retiré le 2026-11-03 : réécrit par le lot
	// `tableau-signes-2de` ; son instantané d'ici (90 s, cases sous le tableau) le ramènerait en arrière
	'93bc8b5e-b2a5-4793-b64e-271601504498', // variations-c › Croissante ou décroissante sur un intervalle
	'4f887f53-263e-4ef3-b497-b3b50d83ec59', // variations-c › Comparer des images par le sens de variation
	'275cb665-f0ab-4649-8188-df9ae44bb322' // variations-c › Comparer des images sur la courbe
];

/** Seconde, lot 8 E : 4 brouillons sur une catégorie déjà prise par un modèle publié de 3e ou de 1re
 *  (une catégorie = un modèle publié) ; seul `level` change (§ 62, décision de David du 2026-11-03) */
const NIVEAUX_2DE_PROBABILITES: readonly string[] = [
	'7953dcfc-bedc-465e-9abe-b8db19647d7e', // Stabilisation › Loi des grands nombres, 1 → 2
	'38fe4cd5-90ad-446d-a2cc-936faa2dde13', // Arbres pondérés › Arbre de deux épreuves indépendantes, 3 → 6
	'b28f4a68-de95-4437-9e5a-c423fce38ead', // Arbres pondérés › Construire un arbre pondéré, 4 → 7
	'd7507e78-4041-441a-82fc-40de926f92cc' // Arbres pondérés › Probabilité conditionnelle sur un arbre, 5 → 8
];

/** `\\textcolor` hors `$` hors de la seconde (§ 58 et § 63) : 27 modèles publiés, du CE1 à la
 *  terminale ; seules les variations changent (générateurs régénérés, ou JSON corrigé à la main) */
const TEXTCOLOR_HORS_2DE: readonly string[] = [
	// CE1
	'bbb43bf4-2cb7-4aa0-abf2-946b7199d159', // Angle droit, aigu ou obtus ?
	'0fa9f1f8-268c-421c-b5dd-b21dc3f7a826', // Décrire une figure : côtés et angles droits
	'9733e97c-0313-429a-bd0e-bfe5b4ee82b1', // Le bon mot : sommet, côté, centre, milieu, droite, segment
	'803969b5-2a86-44c1-8168-f125c191235e', // Le code de l'angle droit
	'b3ff17bc-74f7-4fbe-a696-675d83aa45a3', // Quelle est cette figure ? Cercle, carré, rectangle, triangles
	// CM1
	'6dbea912-4647-4021-91e8-18e6f9dc36b9', // Est-ce un diviseur ?
	'5dbcc8dd-861a-4d4d-ba98-735fb7418c3d', // Est-ce un multiple ?
	// 4e
	'edcc194a-bf2a-45ea-a20f-dd1d06713cdc', // Appliquer un programme de calcul
	'e7ef2835-a2c6-4666-b288-a56c2570e7a5', // Ce que conserve une translation
	'f7d802ae-0dfa-4bd9-ad31-44bfd9f68254', // Centre du cercle circonscrit
	'bdcc75c5-697a-44ae-824a-41ed7dd8ba81', // Droite des milieux
	'0150ef82-b5bf-4a87-8fa9-8144e4f3e284', // Effet d'une translation
	'e678f1d0-9b29-4829-a3fa-96420eb9cff2', // Formule, tableau et graphique
	'bd2aa548-31ca-4cbc-9ae0-b38f93dbcedb', // Remonter un programme de calcul
	'75713f0c-f3d9-4c89-af22-9d6f3a4f5ee0', // Triangle inscrit dans un demi-cercle
	'c8306505-e030-4d65-8a56-3271669f28b5', // Translation et parallélogramme (4e et 3e)
	// 3e
	'6bcb3535-6632-4659-9a83-23a740b8e685', // Boule ou sphère ?
	'cd756e21-af71-4922-8106-8387658a45e1', // Grands cercles et diamètre d'une sphère
	'7407f328-e770-49da-8bc8-38cdf6081b6d', // La courbe de la fonction carré
	'8cb2cdfd-d905-4e37-bff4-cceeb774fdc9', // Résoudre x² = a graphiquement
	'7bb95104-9256-4bdb-a481-bdd2aae66a67', // Sections de solides
	'787cc937-5bc7-435f-9a63-7d4d0f102ea1', // Somme de deux vecteurs
	'ff3bd841-6d22-40f6-a4e3-4ddc7e017905', // Vecteurs égaux, opposés, nul
	// 1re
	'e0520082-84d1-417b-b344-b3bdea05300e', // Partition de l'univers
	'dc5d7cb6-5d9a-41ca-89c3-83f4d6750613', // Tracer une droite donnée par un point et sa pente
	// Terminale spé
	'7ea93a82-d1d2-4dd3-8089-5f58cc1fe08f', // Dérivable implique continue
	'86c59a05-936c-41a5-a05e-d85ab56a2bfb' // Variations de ln : comparer, signe
];

/** Seconde, 2-316 et 2-445 : la droite se trace au geste ` ```courbe tracer: ` au lieu d'un choix
 *  entre 4 figures (docs/archive/wip/questions-2de-progress.md, § 61, § 64) ; variations, description, specs */
const TRACER_DROITES_2DE: readonly string[] = [
	'8d4bd94d-73f7-4589-8b3f-67c84edcf778', // droites-b › Tracer une droite donnée par son équation réduite
	'2cfae58d-7fdb-45f7-8ea1-777a4a307b5a' // droites-b › Tracer une droite donnée par une équation cartésienne
];

/** 2-330 et 2-446 réécrits avec le tableau à compléter (chantier `tableau-signes`, Q6 de David du
 *  2026-11-02 ; phase 0 du 2026-11-03 : tout caché, temps porté à 180 s) */
const TABLEAU_SIGNES_2DE: readonly string[] = [
	'f0163416-0610-49cc-bf2d-83db744dbf43', // signes-b › Tableau de signes d'un produit
	'9c7ab1c7-d3f3-4c78-96f4-c14e5a657574' // signes-b › Tableau de signes d'un quotient
];

const VALEUR_ABSOLUE_DROITE_2DE: readonly string[] = [
	'80a87e34-251c-481a-a086-7b7add231cc9' // intervalles-b › Résoudre |x| < k (droite graduée au corrigé)
];

const RESOUDRE_GRAPHIQUE_DROITE_3: readonly string[] = [
	'320f5ac7-b16a-48a7-b136-704d62854138' // Inéquations › Résoudre ax ⩾ b graphiquement (droite graduée au corrigé, 3-057)
];

const SOMME_VECTEURS_2DE: readonly string[] = [
	'51192dc4-78df-4d5d-b6be-7062f456cef3' // Vecteurs › Représenter la somme de deux vecteurs (flèches u et v données, 2-297)
];

/** Chantier `triangle-cote-cm`, point 5 : variations en cm ajoutées (docs/wip/questions/lot-12b-triangle-cm.py) */
const TRIANGLE_CM_6: readonly string[] = [
	'f06e45e8-45f3-48f7-8bd2-2a16ae86958f' // Triangles › Construire un triangle (6-173), + trois longueurs en cm, deux côtés et l'angle en cm
];

/** Chantier `blockly` (#2683) : `afficher 10` faux (ne dépend pas du nombre choisi), corrigé ajusté */
const BLOCKLY_6_210: readonly string[] = [
	'befab91c-c77e-464e-a5bf-79206462928d' // Algorithmique › Programme pour un résultat donné (6-210)
];

/** Chantier `blockly` (nombre maximal de blocs) : `blocs:` force la répétition (carré 3, escalier 5, créneaux 9) */
const BLOCKLY_5_106: readonly string[] = [
	'51636342-7294-407b-9fd0-42f9ede6e8a9' // Boucles › boucle bornée : Répéter des instructions (5-106)
];

/** Chantier `questions-cm1` (§ 19 ter) : `totaux: non` là où la ligne Total, affichée par défaut
 *  depuis `238ec6bc6a`, donnait la réponse (le jour où il y en a le plus, le moins, le total d'un jour) */
const TOTAUX_CE: readonly string[] = [
	'f0f681c4-4057-4124-87dd-9ce75036bb0e', // CE2 « Que dit le tableau à double entrée ? (trois lignes) » V1, V2, V3
	'29edb833-67b0-4bb1-8c0d-3862094c96dd' // CE1 « Que dit le tableau à double entrée ? » V2
];

/** Chantier `variable-e` (#2725) : `e` = constante d'Euler, jamais une variable ; renommée en h, v ou w */
const VARIABLE_E: readonly string[] = [
	'd5a36be9-f6bb-428f-b0e0-60bee080bd19', // CP « Où est-il ? » (e → h)
	'092b310c-7a6b-44d0-8d41-3351beb2c912', // CM1 « Quelle fraction de la figure est coloriée ? » (e → h)
	'406fd9a8-ad71-4c24-ab35-5029ddc1b18b', // 2de « Résoudre graphiquement f(x) = g(x) » (e → v)
	'7efd2e76-f27c-4b9c-b8f0-71dfa86265e2', // 2de « Résoudre graphiquement f(x) < g(x) » (e → v)
	'95bea43b-c956-47f0-b66b-31c93a79fde6' // 5e « Côtés opposés et diagonales d'un parallélogramme » (e → w)
];

/** Chantier `questions-cm1` (§ 21 neuvies) : `zeros: off` là où l'élève écrit une heure, pour que
 *  « 8 h 05 » (minutes sur deux chiffres, écriture usuelle) ait le point entier, pas ½ */
const HORLOGES_CE_ZEROS: readonly string[] = [
	'0d41a45e-e8fb-4297-8007-7afbf12f09c8', // CE2 « Quelle heure est-il ? (heures et minutes) » V1, V2, V3
	'71741618-2f0f-4d24-a4cf-95d360984dea' // CE2 « Dire l'heure et l'écrire en chiffres » V2, V3
];

/** Chantier `questions-cm2` (§ 19.1 e) : « de allumettes » → « d'allumettes » dans l'énoncé */
const MOTIFS_ALLUMETTES: readonly string[] = [
	'37dd213b-d85f-4774-8e78-b04bd92f774a', // CM1 « Motif évolutif : les trois étapes suivantes » V3, V4
	'ac5fcd5c-d87c-4bea-9ab2-349b4855d955', // CM1 « Motif évolutif : choisir la règle » V3, V4
	'89594aa7-17b2-45cb-9991-0483d311796f', // 1re spé « Motif : nombre d'éléments à une étape »
	'05edc72b-5253-454c-91d6-b001fa50e12c', // 1re spé « Motif : relation explicite »
	'41100a51-0ca9-436e-9d90-13ff62f01331' // 1re spé « Motif : relation de récurrence »
];

/** Chantier `questions` (CP-008) : la demi-droite de 0 à 20 (graduations à 12 px sur téléphone)
 *  devient une demi-droite de 0 à 10 où seuls 0 et 10 sont écrits */
const CP_DEMI_DROITE: readonly string[] = [
	'11a01460-f201-44f5-83fc-18041c5c585d' // CP « Place le nombre sur la demi-droite » V2
];

/** Chantier `reponse-impossible` (outil n° 51, Q6) : trois variations « Factorise, si c'est
 *  possible » où Δ < 0 se répond par le bouton « pas factorisable » */
const FACTORISER_IMPOSSIBLE_1SPE: readonly string[] = [
	'604f83b7-4ed3-4b0f-b393-85e60ac353b4' // 1re spé « Factoriser un trinôme à l'aide de ses racines »
];

/** Écart E77 (chantier `ecarts-verifs`) : un quotient juste mais non simplifié
 *  (`k^n(n+2) / (k^{n+1}(n+1))`) vaut ½ point au lieu de « Juste » */
const QUOTIENT_SIMPLIFIE_1SPE: readonly string[] = [
	'cdb5a1cf-f8df-4ab1-9305-4d1b5b790711' // 1re spé « Sens de variation par le quotient u(n+1)/u(n) »
];

/** Chantier `series-6e-decimaux` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre des décimaux (6e) ; rien d'autre ne change */
const DECIMAUX_ERREURS_6: readonly string[] = [
	'030e3554-0a49-4a22-9931-bebd2a8cb227', // 6 « Encadrer un nombre décimal »
	'25b269de-5019-4ecf-90bf-7feed86eb444', // CM2 « Unités, dixièmes, centièmes, millièmes »
	'2c5bae8f-03e3-44c6-9dbd-6849c7177ceb', // 6 « Liens entre les unités de numération »
	'32724446-558b-4eea-ad4a-13d7c6afe435', // CM2 « Encadrer un nombre décimal au dixième près »
	'36991abb-b704-4c0f-9165-c5de5e18f70b', // 6 « Arrondir un quotient, arrondir π »
	'4a2edffb-8237-4dee-8308-2f45261a33bd', // CM2 « Repérer un point par un nombre décimal »
	'4bcbbaae-a01d-43c2-903c-1b365a438761', // 6 « Le nombre de dizaines, de centièmes… »
	'4d825d44-928a-4461-9df0-3b3c3fdc74fc', // 6 « Le chiffre d'un rang »
	'5cc22ecd-351e-4959-ab27-79883cb9c9d3', // CM2 « Connaître la position décimale »
	'6379fa20-672c-4771-9d48-6d167a7a922e', // CM2 « Encadrer un nombre décimal au centième près »
	'8adac6d1-3537-48b8-9bc4-dcf41eb27590', // 6 « Repérer un nombre décimal »
	'8d7edbde-d1d0-4a9d-bb6e-7e516ef1381d', // 6 « Grands nombres jusqu'aux milliards »
	'8e1f6003-e9b1-4761-a68e-8ace9c020248', // CM2 « La valeur d'un chiffre »
	'bc2cc245-bb5c-4063-bb15-8243a5dbefb5', // CM2 « Lire et écrire un nombre décimal »
	'e28629a0-7a21-47a1-86e8-34aa827abc79', // CM2 « Arrondir un nombre décimal à l'unité »
	'e75cb1a3-56f6-4498-b6bf-06e852b3252d' // 6 « Arrondir un nombre décimal »
];

/** Chantier `series-6e-cercle` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Tracer à distance égale : le cercle » (6e) ; rien d'autre ne change */
const CERCLE_ERREURS_6: readonly string[] = [
	'2f3da9ce-ec43-407a-bbb9-70759bbe3027', // 6 « Problèmes de distances à un point »
	'3ec74bbc-fe33-4362-a3ad-184a6bac2649', // 6 « Milieu d'un segment »
	'4a86db27-ae09-4095-97a6-e29eb29927eb', // 6 « Distance entre deux points »
	'b8939937-5201-406f-885a-0e5a0b5eec4e' // 6 « Cercle, disque, rayon, diamètre, corde »
];

/** Chantier `series-6e-division` : erreurs prévues ajoutées aux modèles publiés repris dans les
 *  séries du chapitre « Faire des parts égales : la division » (6e) et sa Préparation ; rien d'autre ne change */
const DIVISION_ERREURS_6: readonly string[] = [
	'1f2d5097-9ae3-4914-814a-5cfea9c568fe', // CM2 « Diviser par 4 »
	'26aceb03-fb1c-4088-9bf3-f4754fc2d1aa', // 6 « Diviser un décimal par un entier »
	'3437286f-3395-4d36-adf5-e760097305a8', // CM2 « Calculer la moitié d'un nombre décimal »
	'3f4bacc6-2ee4-48c7-8ea4-e5ac52af62d4', // 6 « Problèmes de division euclidienne »
	'7f0fbff0-88ee-41b7-962c-8ddeb3880a9d', // 6 « Calculer un quotient »
	'87cfa41b-cd8c-4b53-9150-78f91dd71702', // 6 « Problèmes de partage décimal »
	'b3771f79-7df9-4a4a-b03b-5d8ae11ba6d1', // CM1 « Problèmes de partage avec un reste »
	'e55366fc-b2f5-4b37-9938-6a8a01938829' // CM1 « Problèmes multiplicatifs : partage exact »
];

/** Chantier `series-6e-fractions` : erreurs prévues ajoutées aux modèles publiés repris dans les
 *  séries du chapitre « Mesurer ce qui ne tombe pas juste : les fractions » (6e) ; rien d'autre ne change */
const FRACTIONS_ERREURS_6: readonly string[] = [
	'0d011693-ed91-424e-b869-2947404bdd3a', // CM2 « Relations entre fractions usuelles »,
	'46b9aa11-a3c5-4645-9389-1379b6e3e9c5', // CM2 « Quelle fraction de la figure est coloriée ? »,
	'5aa1d44c-074a-45d6-a03c-d4532b233b0a', // 6 « Compléter une égalité de fractions »,
	'6fdcdda1-abba-44d5-9e10-610599ff8b06', // 6 « Définition par quotient »,
	'7ff1ac44-8099-472a-b688-a331f91be9c5', // 6 « Encadrer une fraction par deux entiers »,
	'93147367-804e-4f71-aa6c-f80ca249fb0a', // 6 « Déterminer la forme décimale d'une fraction »,
	'ab257a42-2c02-4823-9ae8-f2bd2c79b82b', // 6 « Déterminer la forme décimale d'une fraction »,
	'c415d81d-64be-453a-a30e-fb5625530a68', // 6 « Définition par quotient »,
	'c6fe3cbf-5591-4080-ab9d-63ce00b5cdfa', // 6 « Compléter une égalité de fractions »,
	'dd7db98e-2c46-4b1f-9501-edfa5b161ac1', // CM2 « Déterminer la forme décimale d'une fraction »,
	'de02429a-2035-472f-bf29-5c80c431af90', // CM2 « Repérer un point par une fraction »,
	'eae76a51-a027-46c8-825e-bd8d5d897025' // 6 « Mettre deux fractions au même dénominateur »
];

/** Chantier `series-6e-proportionnalite` : erreurs prévues ajoutées aux modèles publiés repris dans les
 *  séries du chapitre « la proportionnalité » (6e) ; rien d'autre ne change */
/** Erreurs prévues de 21 modèles publiés des séries de l'Intégration (Tle comp.)
 *  (chantier series-tcomp-integration, phase 0 validée par David le 2026-12-14) */
const INTEGRATION_ERREURS_TCOMP: readonly string[] = [
	'0b85dc50-b2e6-4343-a81b-98b27752743f', // T_SPE,T_COMP « Démontrer que la fonction intégrale d'une fonction positive croissante est une primitive »
	'164edf6b-d68c-4a19-8f81-1a0d596496a4', // T_SPE,T_COMP « Aire entre deux courbes »
	'298e2335-130a-4121-ab16-51c800b2edb0', // T_SPE,T_COMP « Interpréter une valeur moyenne en contexte : vitesse moyenne »
	'3b396d9c-5e35-42dd-8c21-f63323418f37', // T_SPE,T_COMP « Relation de Chasles pour les intégrales »
	'4625cdec-00da-44bf-86ca-f73bc18ef073', // T_SPE,T_COMP « Méthode des trapèzes en Python »
	'4cf87b77-b2f9-4681-b98c-f7a7448a277a', // T_SPE,T_COMP « Méthode de Monte-Carlo pour une intégrale en Python »
	'5e702745-c4ba-4d75-9188-902ac7373531', // T_SPE,T_COMP « Fonction x ↦ ∫ₐˣ f(t) dt : sens de variation et valeur en a »
	'6ed907d7-03b3-43b2-b737-37bf7c633f16', // T_SPE,T_COMP « Intégrale d'une fonction positive : aire d'une figure simple »
	'72ac333e-4d40-44d3-bd27-25e8fd775729', // 5 « Calcul de l'aire d'un triangle quelconque. »
	'76843d15-31fa-42a3-9da3-8ee1490d6018', // T_SPE,T_COMP « Valeur moyenne d'une fonction sur un intervalle »
	'7a0b795c-b802-44c2-b06c-e3631610908c', // T_SPE,T_COMP « Encadrer une valeur moyenne »
	'822d0318-0c4d-4e60-9c4d-1082302e09f3', // T_SPE,T_COMP « Méthode des rectangles : calculer la somme pour n petit »
	'95ee8348-8d34-4cf4-a798-544ee0622aa7', // T_SPE,T_COMP « Dérivée de x ↦ ∫ₐˣ f(t) dt »
	'a32e6d38-6472-41fe-8499-cb4a85a9b718', // T_SPE,T_COMP « Intégrale d'une fonction de signe quelconque : aire algébrique »
	'b52c53d8-df28-48a3-b494-56fb1cd72009', // T_SPE,T_COMP « Calculer une intégrale à l'aide d'une primitive »
	'dc220b3b-f555-44ba-8425-fcf24f7db10f', // 5 « Aire d'une figure composée : ajouter »
	'dd0ee69a-2203-47a3-b2b8-af70a77281d3', // T_SPE,T_COMP « Encadrer une intégrale »
	'e05ecec7-216a-4ab6-89ea-5fd8f09ff731', // 1_SPE « Aire sous la parabole par Monte-Carlo »
	'e206964d-c612-43df-a086-33b6180bd14b', // 5 « Aire d'une figure composée : retrancher »
	'f26151ff-9b70-414b-9c92-b53a1839bd79', // T_SPE,T_COMP « Interpréter une intégrale en contexte »
	'f3ae46e9-f305-429e-b9e9-f33d0062b7f0' // 5 « Calcul de l'aire d'un triangle rectangle. »
];

const DENSITE_ERREURS_TCOMP: readonly string[] = [
	'2af6296f-7863-40db-89de-eda542be5e45', // 1_SPE « Variance à partir de la loi »
	'2bf630e5-d983-4123-a5b8-17a9a0eddbe6', // 1_TECHNO,1_SPE,T_COMP « Simuler un échantillon d'une loi de Bernoulli »
	'3cfcc718-445a-42f5-8d5e-fe4d8339f4bf', // T_COMP « Loi à densité : constante de normalisation »
	'441d7ed2-54b2-4100-a26c-25ff1913fc33', // T_COMP « Loi uniforme sur [a ; b] : temps d'attente moyen »
	'63ee5d66-5623-4020-9be4-babbe6df97e6', // T_COMP « Loi exponentielle : durée moyenne »
	'6b26aba3-ed27-43e3-97b9-3c6716b09975', // T_COMP « Loi à densité : probabilité = aire sous la courbe »
	'88202a40-9bce-48f8-8c2c-6e1266e92a26', // T_COMP « Loi exponentielle : absence de mémoire »
	'89e16891-1301-4b1c-af75-a8f03ba0dcdb', // T_COMP « Loi uniforme sur [a ; b] : probabilités »
	'bad86bec-f4e9-4b2d-b238-7a7339e3f77f', // 1_SPE « Écart-type : valeur exacte »
	'c6b5894c-c753-4dc4-b92b-18702b1f1f81', // T_COMP « Loi exponentielle : probabilités »
	'd9ac0141-321b-47a0-abf4-8be4f710b0e1', // T_COMP « Loi uniforme sur [0 ; b] : fonction de répartition »
	'df88eea9-eb08-427a-9d19-6037a481ad40' // T_COMP « Espérance d'une loi à densité par une intégrale »
];

const EQUA_DIFF_ERREURS_TCOMP: readonly string[] = [
	'0cbbbe91-9898-4c47-bc12-85766ed3de9e', // T_SPE,T_COMP « Primitive de la forme 2uu′ »,
	'11eac96b-ee1d-4a42-ac8f-1dfc48e0e7a6', // T_SPE,T_COMP « Coefficient d'une primitive de la forme u′/u »,
	'194a7c10-455e-4b96-b7ae-684909392fb3', // T_SPE,T_COMP « Primitive de la forme u′/u »,
	'2a1413ff-de6d-4380-912f-e8fbd977a8c9', // T_SPE,T_COMP « Solution de y′ = ay + b vérifiant une condition initiale »,
	'2d480f3d-2092-4f25-91b5-b92887f7b71b', // T_SPE,T_COMP « Primitive de la forme u′eᵘ »,
	'32bb4b83-1323-435e-b21d-4dd722321dd7', // T_SPE,T_COMP « Solution constante de y′ = ay + b »,
	'3885e298-197d-4813-a368-993b045e3495', // T_SPE,T_COMP « Démontrer la résolution de l'équation différentielle y′ = ay »,
	'3dbc5a7b-ceea-4ab9-8922-b77ee206f329', // T_SPE,T_COMP « Deux primitives d'une même fonction diffèrent d'une constante »,
	'5439aae4-4660-42ba-9ba8-7271c4ee4fcd', // T_SPE,T_COMP « Coefficient d'une primitive de la forme 2uu′ »,
	'848e62ff-b404-4dba-910a-9346012bfd51', // T_SPE,T_COMP « Méthode d'Euler en Python : y′ = f et y′ = ay + b »,
	'968f4295-08a9-44a4-8327-9087de7efd85', // T_SPE,T_COMP « Solution de y′ = ay vérifiant une condition initiale »,
	'd0930e8c-a11b-489e-a931-0a8679cef3c6', // T_SPE,T_COMP « Primitive de 1/x, eˣ, 1/x² ou 1/√x vérifiant une condition »,
	'eaf0f7f5-3c73-407c-8fa7-d5233b461e3f', // T_SPE,T_COMP « Démontrer que deux primitives d'une même fonction diffèrent d'une constante »,
	'f01270c2-3c63-45c5-bfbb-8233154fadc6', // T_SPE,T_COMP « Coefficient d'une primitive de la forme u′eᵘ »,
	'fe25be0a-db90-4052-8f4e-fffcafd763e8' // T_SPE,T_COMP « Primitive d'un polynôme vérifiant une condition »
];

const PROPORTIONNALITE_ERREURS_6: readonly string[] = [
	'1dd68bdd-2c62-4dd5-8908-b82b6a013a7d', // CM1 « Résoudre un problème de proportionnalité »
	'3838457d-87ce-4b1e-a19e-a59ad2cd0c98', // 6 « Représenter une situation de proportionnalité par un tableau »
	'4b080eed-cd49-4e7a-a017-532153d25e66', // 6 « Calculer une quatrième proportionnelle »
	'52bf3fb9-a815-4a94-9425-f524278fbbc1', // 6 « Calculer la longueur réelle »
	'5343077e-3b0a-4bbe-980a-e584b216d45e', // CM2 « Problèmes de proportionnalité (linéarité) »
	'5e4e5e9d-68df-43b4-ac6f-08c4ffd37325', // 6 « Calculer la longueur sur une carte »
	'7981dab0-c1f9-4e87-961f-91be61e698dc', // 6 « Repérer double, moitié, quadruple, quart et tiers »
	'd960edfb-120f-44ba-a118-cfbcd629caf3', // 6 « Comprendre « prix au kilo » et « par minute » »
	'e0ccaf84-14b4-4422-8dc0-f5da48c87c42' // 6 « Résoudre un petit exercice de proportionnalité »
];

/** Chantier `series-6e-pourcentages` : erreurs prévues ajoutées aux modèles publiés repris dans les
 *  séries des chapitres « Fractions » et « Pourcentages » (6e, préparation CM) ; rien d'autre ne change */
const POURCENTAGES_ERREURS_6: readonly string[] = [
	'0be55013-6c7d-447b-98f4-bdfa574ad506', // 6 « Calculer une fraction d'une quantité »
	'0e4284e3-1275-4758-aeba-5194a6b406ba', // 6 « Calculer le pourcentage d'une quantité »
	'1170d061-247a-4a72-b6ab-7014b2d81cbf', // CM2 « Additionner des fractions de dénominateurs multiples »
	'13ccf7b1-adb2-4343-84b4-137d0e0ab22d', // CM2 « Additionner des fractions de même dénominateur »
	'2ff6e717-b714-4fca-88e4-bc866736686e', // 6 « Soustraire une fraction d'un entier »
	'35754c24-2abf-4c9b-bebd-17b889f33d80', // 6 « Exprimer une proportion en pourcentage (tout diviseur de 100) »
	'378aa770-4d92-4c21-aa2f-05d8f9cc4fb4', // 6 « Multiplier une fraction par un entier »
	'53045ec4-7d7d-4e66-8f5d-5829c52431e4', // 6 « Échanger les facteurs d'un produit »
	'58bbee5d-b4b1-4d03-9fad-08ec6172a580', // 6 « Additionner des fractions »
	'5af91ef2-4aa4-4268-8ea6-501447b01082', // 6 « Multiplier une fraction par un entier en simplifiant d'abord »
	'5c8a6da6-f99b-4d61-94cc-7147605ec7c6', // 6 « Exprimer une proportion en pourcentage (tout multiple de 100) »
	'5cd25c2b-1def-492c-a81f-998255ea4f1d', // 6 « Problèmes de fractions »
	'5d7726eb-edd4-4ae0-891a-3069d4694d06', // 6 « Définition d'un pourcentage »
	'62590cd3-c811-4acc-9b0d-0ff9e19c4c55', // 6 « Définition d'un pourcentage »
	'625ef069-3001-497b-b373-fd32df017044', // 6 « Calculer le pourcentage d'une quantité »
	'75b46e1c-a819-40c0-9774-69b64ec45719', // 6 « Calculer le pourcentage d'une quantité »
	'892540a1-af39-4f66-b9b0-3d6d930f5d48', // 6 « Calculer le pourcentage d'une quantité »
	'8fd459da-05ef-4053-a52e-5bd2f2ac1a44', // 6 « Définition d'un pourcentage »
	'8ffdbdb1-4688-47d6-89c1-f3c33e147311', // 6 « Calculer une fraction d'une quantité »
	'9293eb9a-8b9a-43c1-b6bf-d2f71134dd44', // 6 « Calculer une fraction d'une quantité »
	'a14767bc-8b4f-4e07-98ae-2cdea8531a24', // CM2 « Soustraire des fractions de même dénominateur »
	'ab9fa42c-a753-43df-a691-f8e037ad140c', // 6 « Calculer le pourcentage d'une quantité »
	'c1a83c8f-47ea-4253-92cd-3cc703f913c2', // 6 « Déterminer une forme fractionnaire »
	'c257a672-73a1-41ba-8157-cba8d080ecbd', // CM2 « Multiplier une fraction par un entier »
	'c99be374-4d52-4a9c-bcd4-03b71f45f717', // 6 « Additionner des fractions de dénominateurs différents »
	'c9c3a8a3-575a-4d8d-b278-cc22d348f274', // 6 « Appliquer une fraction à un entier »
	'cf85bd1b-725b-4195-a65b-3c53d132a55d', // CM2 « Calculer une fraction d'une quantité »
	'ddf5d292-d792-41d9-9136-2018e73cff9d', // 6 « Soustraire des fractions »
	'ef1ed0ce-f8d9-42e5-bb52-cde271ca885e', // CM1 « Fraction d'une quantité »
	'f9e9637c-b62f-4758-baf4-0b28de4a5dc6', // 6 « Comprendre le sens d'un pourcentage »
	'fc34853f-1de7-4c8a-96cb-57132357206f' // 6 « Calculer le pourcentage d'une quantité »
];

/** Chantier `series-6e-symetrie` : erreurs prévues ajoutées au modèle publié repris dans les séries du
 *  chapitre « médiatrice et symétrie axiale » (6e) ; rien d'autre ne change */
const SYMETRIE_ERREURS_6: readonly string[] = [
	'eadf2049-599d-40bf-ab90-9091dbf38f1d' // 6 « Calculer avec la médiatrice »
];

/** Chantier `series-6e-perimetres-aires` : erreurs prévues ajoutées aux modèles publiés repris dans les
 *  séries du chapitre « périmètres et aires » (6e) ; rien d'autre ne change. 9f33998e (côté d'un carré
 *  d'aire donnée) n'y est pas : toute erreur réelle y tombe sur la bonne réponse d'un tirage */
const PERIMETRES_AIRES_ERREURS_6: readonly string[] = [
	'00e255ee-0b1f-4ace-8097-d744bedfde8d', // 6 « Trouver le côté d'un carré connaissant son périmètre »
	'059e3fc9-bc87-40b4-a8d8-b37e632fd3db', // 6 « Trouver la largeur d'un rectangle »
	'060086c8-2576-4b6f-a2c1-5994b83530db', // 6 « Calcul du périmètre d'un carré »
	'31d64c00-144e-4c0f-887f-475be9ac001e', // CM1-CM2 « Aire en carreaux »
	'3a6017c8-133c-4c1c-a0b9-d49e4cb5aeb0', // CM1 « Calculer le périmètre d'un polygone »
	'4343af4c-1549-4eb3-8471-8fd3f9233c38', // 6 « Le périmètre d'un disque est proportionnel à son diamètre »
	'60f165a8-3aba-4983-95c0-6b92b0cc6257', // 6 « Périmètres de figures composées »
	'66f9abbf-6e85-42ff-bf3c-af6d573491c3', // 6 « Calcul du périmètre d'un rectangle »
	'cfb4c692-04d8-4cd9-9849-3b5cb94628e5', // 6 « Calculer le périmètre d'un disque »
	'd6633d24-6d18-43e1-9306-e556e777178d', // CM1 « Problèmes : retrouver un côté connaissant le périmètre »
	'da2e705f-ca7b-4715-b0fc-992d440f02b5' // CM1 « Relations entre les unités de longueur »
];

const ANGLES_ERREURS_6: readonly string[] = [
	'c8741112-74d0-47e5-8131-e31eec8cf93f', // 6 « Le vocabulaire des angles »,
	'e60b68f8-4e58-452f-a92f-d17382d8043f' // 6 « Définition de la bissectrice d'un angle »
];

/** Chantier `series-6e-operations` : erreurs prévues ajoutées aux modèles publiés repris dans les
 *  séries du chapitre « Opérations sur les décimaux » (6e) ; rien d'autre ne change */
const OPERATIONS_ERREURS_6: readonly string[] = [
	'04586513-034d-4503-8eb8-e8a3789000b9', // 6 « Multiplier par 0.5 »
	'0a93ac99-aa32-4471-9ce2-7180278d737b', // 6 « Additionner par regroupements »
	'0fad085e-0c6d-4f2f-901e-2b57701431a2', // CM2 « Multiplier un nombre décimal par 5 »
	'32b7a9bc-300c-44a1-af0d-a811ca688eb2', // 6 « Problèmes de produits décimaux »
	'341cdac0-a149-438b-a1a4-ec9255fbca1c', // 6 « Multiplier par 0.5 »
	'3c40e59b-cde5-4eab-85b5-f8bd0f91ed80', // 6 « Calculer un produit »
	'4643ed4a-4cb9-456f-bc7b-a36c99b8290a', // CM2 « Multiplier deux multiples de 10 »
	'4a097db2-5c7e-47d7-8e1b-7a7edd746363', // 6 « Multiplier par 0.001 »
	'4aa51892-3278-4b1d-af37-dbfc4e1ae5f1', // 6 « Identifier une instruction dans un programme »
	'4b0b03b7-3b46-4531-aaca-44ab04b13d1c', // 6 « Soustraire des nombres décimaux »
	'4b543657-6739-4183-8959-32f282fa826f', // 6 « Calculer astucieusement un produit »
	'571ca739-e3be-47de-b431-e888a9e46f18', // 6 « Calculer un produit »
	'6268eb21-1b8e-4264-953c-0c1abdcd6dc7', // 6 « Placer la virgule dans le produit »
	'6a16303a-acb1-46c4-aed2-ebae62cb5c32', // 6 « Calculer une différence »
	'6adcd053-17ce-40f7-9da7-92ab8d2d27e0', // 6 « Additionner des décimaux en regroupant »
	'7607426e-7e1e-4312-a1ee-d3c70a64764d', // 6 « Multiplier par 2.5 »
	'7c1f54d2-88f4-4101-9fec-a3835165569c', // 6 « Multiplier par 0.1 »
	'7d57fb3b-a050-4920-8231-e5ac609fa07d', // 6 « Calculer une différence »
	'814a46a9-2f73-4b2d-91e4-2052fc425b53', // 6 « Calculer un produit »
	'819df2a9-5dd9-40c5-9525-c68e626c04b6', // CM2 / 6 « Calculer un produit »
	'85c1b573-a1f7-438f-966b-f43dc34f32e4', // 6 « Ajouter 0,9 ; 1,9 ; 2,9 en compensant »
	'918598f5-d7b0-43f8-b679-f69ab2039134', // 6 « Calculer astucieusement un produit »
	'9826af8b-0ba0-4c43-b9ed-dd6ccf552723', // 6 « Calculer astucieusement un produit »
	'a2ba4759-4bfb-419c-92d3-7f4b5411982c', // 6 « Soustraire 0,9 ; 1,9 ; 2,9 en compensant »
	'b586bdf8-0b7b-452b-9fe5-a7f3d6da456a', // 6 « Additionner des nombres décimaux »
	'bac3e110-94a4-459e-a0a1-238c60266555', // 6 « Multiplier par 0.01 »
	'd3348c15-81a2-481b-bbe5-aa2ef1bc56c0', // 6 « Multiplier par 0.1 »
	'ddbce820-5e75-4a7a-832e-33980cd4b43a', // 6 « Calculer un produit »
	'e1b540fa-1be8-4993-a731-e536eac64c3e', // 6 « Calculer un produit »
	'e3d87166-f0cb-4a9a-ab24-6377e612cfeb', // 6 « Multiplier par 0,1, c'est diviser par 10 »
	'e8db6091-2d87-4f76-aab4-af17aa3071f3', // 6 « Multiplier par 1.5 »
	'eca617ae-eaae-4dcb-b37b-1c27cecfc31c', // CM2 « Retirer des unités d'un seul rang »
	'f1295102-f779-4e3a-adcb-4072410a2f99', // 6 « Exécuter un programme pour un nombre de départ »
	'f5651c7d-363a-48fa-bf62-3cff037076ef', // 6 « Un produit de décimaux par l'aire »
	'ff3ee576-e032-4c82-a428-9f49f046c313' // CM2 « Calculer une somme »
];

/** Chantier `series-seconde-arithmetique` : erreurs prévues sur les cases d'écriture des
 *  modèles publiés repris dans les séries « Multiples et diviseurs » (2de) */
const SERIES_2DE_ARITHMETIQUE: readonly string[] = [
	'83082954-d213-43b3-aebe-237c1f1caf92', // 2de « Démontrer que la somme de deux multiples de a… »
	'ae8fc470-5aa6-46d6-9735-c4ed8e46d95e', // 2de « Démontrer que le carré d'un nombre impair est impair »
	'76ada660-ed67-4c27-b25d-c8676a1530ae', // 2de « Tester si un entier est multiple d'un autre en Python »
	'2806f748-b43b-4e2e-8c1e-57a50150026f', // 2de « Plus grand multiple de a inférieur ou égal à b… »
	'5bd3323d-8cf5-4f62-a4a8-15d6245494ab', // 2de « Instruction conditionnelle »
	'53c55b4a-d109-4ad1-8142-2f8568eb7407', // 2de « Problèmes : multiples et parité »
	'b0c57a57-f732-4c5d-9ef3-6f8f45e745d5', // 2de « Rendre une fraction irréductible »
	'6cd78094-1036-4f05-9846-f57a5e51b068' // 2de « Raisonner par disjonction des cas »
];

/** Chantier series-seconde-calcul (2026-12-13) : erreurs prévues des 16 modèles publiés repris dans les séries du
 *  calcul algébrique (2de). Seuls `expectedErrors` et `testSpecs` changent. */
const SERIES_2DE_CALCUL: readonly string[] = [
	'1bb39e2d-4b9c-4fe2-b434-bfc06894f871', // 2 « Affectation en langage naturel et en Python »
	'33d8874a-8443-4323-8a87-000f0a8dba41', // 2 « Calculer avec des écritures fractionnaires »
	'37ef27bc-d17f-4dd2-8825-2a655032b676', // 2 « Simplifier la racine carrée d'un carré »
	'3cacefc5-59a1-498e-a453-fc25369110f9', // 2 « Boucle non bornée (while) »
	'610a25fb-c317-4790-857b-6f9dd3b91648', // 2 « Choisir la forme adaptée d'une expression »
	'b1e27739-f316-47b0-b820-989d5b94af10', // 2 « Réduire une racine carrée »
	'bcc687bb-7552-408e-9577-b5393aedb465', // 2 « Première puissance qui dépasse un seuil, en Python »
	'bfbd40fc-0d37-4af1-9c4f-4fe5c793a74c', // 3 « Programmes de calcul équivalents »
	'bfdb42c0-5157-458b-b3f9-00e4deac849c', // 2 « Séquence d'instructions »
	'c1c9cfc3-ff82-4d7d-9df8-d32853a59bee', // 2 « Application numérique d'une formule »
	'd7aa3f33-53fb-4529-98da-c8a64a3f0281', // 2 « Exprimer une variable en fonction de l'autre »
	'ec690625-2ca4-443e-ac1f-563c99219df6', // 2 « Isoler une grandeur dans une formule »
	'efd6bdb4-5347-455d-9293-1ede6b1cebfe', // 2 « Démontrer que √(ab) = √a × √b »
	'f44a9209-32b5-467a-a2c2-2569b00f787d', // 2 « Développer $(a+b+c)^2$ »
	'f57c0a5a-c76f-402d-8c94-49718f112ac2', // 2 « Réduire une expression avec des racines carrées »
	'f5cc8558-5bca-437a-beef-e79d0f141b88' // 2 « Développer $(a+b)^3$ »
];

/** Erreurs prévues des modèles publiés repris dans les séries de l'Information chiffrée (2de) */
const SERIES_2DE_INFORMATION: readonly string[] = [
	'1c443c35-ef93-4dc5-8635-b7ddcea32b77', // 2 « Retrouver la valeur initiale avant une évolution »,
	'1d25a492-f7c9-4108-bbf7-5fbd512c0813', // 2 « Interpréter un rapport »,
	'2562438e-4ad7-4c95-b9a4-0b3534ceaed0', // 2 « Trouver le pourcentage d'augmentation »,
	'2dec310f-86f4-4fc3-9c74-656ed4ac1299', // 2 « Coefficients multiplicateurs successifs »,
	'2ffa6d80-d62d-4de5-87f1-fcbb3fea7438', // 2,1_TECHNO « Boucle bornée (for) »,
	'313ae1a2-1bfb-4da6-bcdd-8487bc4a84a2', // 2 « Comparer deux quantités par leur rapport »,
	'36abc642-aa7a-44a2-8597-4246fc62069c', // 2 « Composer deux évolutions successives »,
	'52516a54-40e9-48e9-ac86-8a91d388dd46', // 2 « Interpréter une différence »,
	'5ffcde13-e2e7-43a6-8cfb-0004e7f2295d', // 2 « Comparer deux quantités par leur différence »,
	'7a763528-d666-4d02-95ed-7fff218b9b7b', // 2 « Coefficient multiplicateur réciproque »,
	'8b59ca4b-9a09-49df-a10c-4f3772176d46', // 2,1_SPE « Coefficient multiplicateur d'une évolution répétée »,
	'afbfa8c6-ad87-40ed-83e9-2e29cec24480', // 2 « Pourcentages de pourcentages : effectifs »,
	'bbd511cb-73fe-4b91-9b50-06d001f5b666', // 2 « Trouver le taux d'évolution réciproque »,
	'c4372fd8-eb9d-4d62-a01a-7ab7618eed4b', // 2 « Appliquer une évolution en pourcentage »,
	'd98aa53a-2a3f-4c2f-b702-9abbc5065e6a', // 2 « Trouver le coefficient multiplicateur »,
	'de146ac1-f0fb-413c-996e-3132a1f02f7e', // 2 « Variation absolue d'une grandeur »,
	'e05bb79b-f304-4bab-a856-ee73b5a20e6a', // 2 « Trouver le pourcentage de diminution »,
	'e12e58cb-1630-4bfe-bb43-5726c325a918' // 2 « Trouver le coefficient multiplicateur »
];

/** Erreurs prévues des modèles publiés repris dans les séries des Variations de fonctions (2de) */
const SERIES_2DE_VARIATIONS: readonly string[] = [
	'0d0e88f5-3825-418f-b12b-d6e541fbecba', // 3 « Lire un coefficient directeur entier »
	'39154ac5-b4b2-4995-a953-ab980156bce1', // 2 « Extremums lus sur une courbe »
	'3cacefc5-59a1-498e-a453-fc25369110f9', // 2 « Boucle non bornée (while) »
	'6670b161-4120-44a4-a6fd-22c8db71d2a1', // 2 « Fonction affine : variations, signe et droite »
	'6fc38e87-cafa-4ef7-bda8-c4c8e2caab28', // 2 « Démontrer le sens de variation d'une fonction affine »
	'75fe996a-ba8e-4e72-a1c3-536078b8254e', // 2 « Résoudre l'équation $f(x)=k$ »
	'7f82d15a-1c46-4bd5-81bc-a9f5e21048ed', // 2 « Dresser le tableau de variations d'une fonction lu sur sa courbe »
	'9e35f8ba-9427-40ad-a62a-13422f50442b', // 2 « Lire un tableau de variations »
	'a55ad3b4-6013-455d-83a5-7ee32516c374', // 2 « Résoudre graphiquement une inéquation f(x) < k (affine) »
	'aeaff491-9215-47c0-aba1-c021a335d6d0', // 2 « Résoudre f(x) < k (fonction affine) »
	'b9771108-fe6a-4f37-8b49-671b5627f5d3', // 3 « Lire un coefficient directeur fractionnaire »
	'c64028b0-2001-4320-a02b-5d0692089d1a', // 3 « Lire l'ordonnée à l'origine »
	'd01cf16b-5e0b-49e6-b950-0f1cf18462ef', // 2 « Approcher un maximum par balayage, en Python »
	'd49de3f3-05c3-4986-8825-9e13b4544161', // 2 « Résoudre f(x) = k (fonction affine) »
	'e372112e-c0f1-4b8d-9fad-cf84372bd1dc', // 2 « Maximum et minimum sur un intervalle »
	'f34d0f5f-08fc-40ee-b102-ab835f93681b' // 2 « Longueur approchée d'une portion de courbe, en Python »
];

/** Erreurs prévues des modèles publiés repris dans les séries des Fonctions de référence (2de) */
const SERIES_2DE_REFERENCE: readonly string[] = [
	'05e8453d-71c7-443b-8045-72291ed5e860', // 2 « Résoudre √x = k »
	'08c059b8-2efc-483e-9a7d-cdb9d146c9f9', // 2 « Résoudre graphiquement une inéquation x² < k »
	'1048e462-5585-4cf1-8915-2c6d7bf95244', // 2,T_TECHNO « La fonction inverse »
	'1ac09759-00b1-498f-ae7c-2a773ca175c4', // 2 « Résoudre graphiquement une équation √x = k »
	'214f91c0-997a-4086-9fd9-747f0311ca30', // 2 « Résoudre 1/x < k »
	'23908ef7-a9ac-4218-a8a7-5faf479a8158', // 2 « Signe de la fonction valeur absolue »
	'2a249385-5832-40da-b1f4-afe13707d2c3', // 2 « Résoudre f(x) = k en se ramenant à une fonction de référence »
	'2d4c0b35-1eb0-454e-bf7d-e246a65b5055', // 2 « Résoudre graphiquement une inéquation 1/x < k »
	'37f39db3-985b-4ee9-84e1-ad28afeb59df', // 2 « Antécédents par la fonction carré »
	'4014a007-61cf-41a4-aa5d-963ebf8636c8', // 2 « Relier les courbes de la fonction racine carrée et de la fonction carré »
	'52e58bd6-9482-4501-84a1-19e6a710c5db', // 2 « Résoudre graphiquement une inéquation x³ < k »
	'60207cfd-4e73-455e-9be8-a01f8d4bf37e', // 2 « Résoudre graphiquement une équation 1/x = k »
	'602bd8d7-589e-4bf5-9b8c-40f113b5e219', // 2 « La fonction carré »
	'71c7933f-edca-45b8-9847-b180a8c05196', // 2 « Signe de la fonction carré »
	'752c6c5e-8bb3-4e35-9d94-1447a07a2cf4', // 2 « Variations de la fonction valeur absolue »
	'80a87e34-251c-481a-a086-7b7add231cc9', // 2 « Résoudre |x| < k »
	'811f6004-df26-437a-976d-3ac11eec62be', // 2 « Résoudre x³ < k »
	'8bc8159f-1095-4b71-ba96-329ffe90471b', // 2 « Résoudre x² < k »
	'98892db9-7034-4883-89a5-1e64c8b1fc9a', // 2 « Résoudre graphiquement une équation x³ = k »
	'9c4f6b4f-5ad7-4f63-9c6c-de8cb229d8ce', // 2 « Résoudre graphiquement une équation x² = k »
	'a1cd5403-c607-42d2-a49d-a73d076e1f16', // 2 « Variations de la fonction carré »
	'a371b402-df21-4f20-ac46-250ef1a36b7c', // 2 « Résoudre graphiquement une inéquation √x < k »
	'a3f25691-9a4c-4b45-87e1-51c898687f92', // 2 « Démontrer le sens de variation de la fonction carré »
	'b0a94f05-cd9d-437d-8481-79f619d3d2ac', // 2,T_TECHNO « Démontrer le sens de variation de la fonction inverse »
	'b44e582b-a999-43c0-873a-16309427bf59', // 2 « La fonction valeur absolue »
	'b807cc6c-a78e-4f28-94b1-afa99517d179', // 2 « Résoudre graphiquement une équation |x| = k »
	'cbf00ce7-71c1-4bec-9dc8-7ae53972cbeb', // 2 « Résoudre graphiquement une inéquation |x| < k »
	'cd8f96ba-2aab-4e4f-b0ff-de7dd4713b54', // 2 « Résoudre √x < k »
	'd28706b9-23f4-41f5-a35e-2e62a8b81b15', // 2 « Démontrer la position relative des courbes d'équation y = x et y = x² pour x ≥ 0 »
	'd86c9577-898c-4c0b-8fc0-bf789c20bc89', // 2 « Résoudre f(x) < k en se ramenant à une fonction de référence »
	'e7b37987-fcb4-42e1-b133-b3b83ba55865' // 2 « Résoudre x³ = k »
];

/** Erreurs prévues des modèles publiés repris dans les séries des Statistiques (2de) */
const SERIES_2DE_STATISTIQUES: readonly string[] = [
	'03d8f171-09b1-43e3-987d-1c19f963372b', // 2 « Moyenne à partir des moyennes des classes »
	'3c411c3b-354b-4e66-91ce-64c6308860e0', // 2 « Médiane après l'ajout ou le retrait d'une valeur »
	'4ce02817-c5b4-4500-9d0c-0bbf7be0a662', // 2,1_TECHNO « Lire une fonction Python qui renvoie une moyenne »
	'6b2b7055-f935-4481-98b2-f0704be3a0f3', // 2 « Comparer deux séries : médiane et écart interquartile »
	'7a56029d-3c3b-4dcd-a7fc-c94912d9d80f', // 2 « Lire un polygone des fréquences cumulées »
	'7bb351d0-be4f-4b90-a70c-471560537518', // 4 « Problèmes avec les indicateurs »
	'7ca1d2da-5519-4968-b903-5003ed4b1502', // 2 « Lire un histogramme »
	'8d94fd69-4375-4773-8eef-63f59f05a0ce', // 2 « Estimer la médiane d'une série regroupée en classes »
	'90e2e7d8-4c6a-4ce9-b870-79e300381d14', // 2 « Moyenne d'une série regroupée en classes »
	'a4de4154-a681-48b9-802a-f5f1b9df6fb9', // 2 « Moyenne après l'ajout ou le retrait d'une valeur »
	'ba0925ce-e338-4a87-91f5-270c55329e0b', // 2 « Linéarité de la moyenne »
	'e8990535-33cf-43c2-ae54-c72a94136afb', // 4 « Interpréter la médiane »
	'ef92701a-a752-42b5-9873-7aa9f2035166', // 2 « Écart type d'une série »
	'f77e86cf-e00f-41e7-a214-2b5ccefecf01' // 2 « Lire une fonction Python qui renvoie un écart type »
];

/** Erreurs prévues des modèles publiés repris dans les séries des Équations et inéquations (2de) */
const SERIES_2DE_EQUATIONS: readonly string[] = [
	'29d74cf6-a8bc-4545-b83c-d772ec6e3f0f', // 2 « Résoudre une inéquation a + x ⩾ b »
	'4563f7c5-b7bb-4c0d-bc39-6be10205f6c4', // 2 « Résoudre une équation ax = b »
	'57585d68-65d1-42ce-b146-99b924b517b3', // 2 « Ajouter des inégalités »
	'58984eff-03a7-4cf6-9050-a486e7eefee9', // 2 « Résoudre une équation a + x = b »
	'75439740-73da-4257-8896-6b64a9332e21', // 2 « Résoudre une inéquation ax + b > 0 »
	'834c734f-7887-4b08-8758-9f5002011f3f', // 2 « Résoudre une équation ax + b = cx + d »
	'ab668c94-7f69-4cb9-9d50-cdeec974af6c', // 2 « Mettre un problème en inéquation »
	'ac9579d6-7d48-4b88-8d2f-e8c5319867db', // 2 « Résoudre une équation x² = a »
	'bb3b8e76-e6de-4987-94c4-207e4f5acec0', // 2 « Résoudre une équation produit nul »
	'bb5fa6ef-004d-4828-8277-a2aa3a2a6eba', // 2 « Résoudre une inéquation ax + b ⩾ cx + d »
	'cf796fab-520e-4d68-9d6f-756e7c2afaa9', // 2 « Résoudre une inéquation ax ⩾ b »
	'd15b096f-50d8-49c5-9b5b-9d9363d55f1d', // 2 « Multiplier une inégalité par un réel »
	'e8ce1278-4f9c-4be5-9e45-e6323239a42b', // 2 « Résoudre une équation ax + b = 0 »
	'ea999fe0-0831-41bc-bc63-7ab0da4fef26' // 2 « Démontrer que $\sqrt{ab}\leqslant\frac{a+b}{2}$ »
];

/** Erreurs prévues des modèles publiés repris dans les séries des Vecteurs (2de) */
const SERIES_2DE_VECTEURS: readonly string[] = [
	'1422eeb1-1915-4c40-841f-5e08cffb89fb', // 2 « Écrire un vecteur avec deux vecteurs non colinéaires »
	'22e8272e-9139-4f0d-8b87-6ea1be635ad9', // 2 « Lire les coordonnées d'un vecteur sur un repère »
	'31177044-256b-43e2-8a61-5003dea31b4e', // 2 « Aire d'un triangle : ½ab sin C »
	'37a1b7ab-94c8-4ad7-9286-934d10cc7b5f', // 2 « Milieu d'un segment et vecteurs »
	'574142b3-e610-4d4c-8506-8e77f0dfb630', // 2 « Démontrer la formule des coordonnées du milieu »
	'583398f7-dc30-4f9d-bf81-7ae39e6a0d91', // 2 « Coordonnées d'un vecteur dans une base »
	'5a97d95a-8d28-40d6-a64c-79dbad34bc63', // 2 « Coordonnées du vecteur AB »
	'6514d084-b34e-4277-9e13-c1e3e65e0b78', // 2 « Trois points alignés ? »
	'6bd8366f-028b-4619-afc1-db1aaa24113f', // 2 « Barycentre de deux ou trois points »
	'835b0d8b-c83d-47d0-a9f3-5b6dc7224727', // 2 « Démontrer que deux vecteurs sont colinéaires si et seulement si leur déterminant est nul »
	'84227334-c406-4d8f-a25a-ca0024599ae3', // 2 « Critère de colinéarité »
	'8d099a87-ac26-4c0c-98fd-39cf18be69f2', // 2 « Produit d'un vecteur par un réel »
	'930711ec-0bb7-4cf0-bd78-c06140bc41c3', // 2 « Déterminant de deux vecteurs »
	'b1b7bfc1-af33-44c8-93dd-e7f18acf405d', // 2 « Démontrer que les hauteurs d'un triangle sont concourantes »
	'b9f06686-9c65-4fe6-bb38-aa787fea30a1', // 2 « Coordonnées d'une somme de vecteurs »
	'bd2b748e-af03-4841-b9d2-5b14f39f9b2e', // 2 « Démontrer que deux vecteurs sont colinéaires si et seulement si leurs coordonnées sont proportionnelles »
	'cf08f061-198f-4432-a312-f903ca7cd5bf', // 2 « Norme d'un vecteur »
	'd4db2207-e392-4b3b-8973-3656a4ab4642', // 1_SPE,2 « Démontrer que les médianes concourent au centre de gravité »
	'f26e24b9-abe3-45ca-84ee-dfeea372a5ef', // 2 « Coordonnées du produit d'un vecteur par un réel »
	'f53ad892-dba0-49b4-badb-0a3b6add8973' // 2 « Deux droites parallèles ? »
];

/** Erreurs prévues des modèles publiés repris dans les séries de la Convexité (Tle spé) */
const CONVEXITE_ERREURS_TSPE: readonly string[] = [
	'05387201-2403-409a-8ebe-5898b6e77e3c', // 1_SPE,1_TECHNO « Équation de la tangente à un polynôme »
	'08f9ad7b-7885-474f-b0a1-630a8847140e', // T_SPE,T_COMP « Abscisse d'un point d'inflexion »
	'50feeefd-27d8-4b73-9e97-e3226091fb0a', // T_SPE,T_COMP « Dérivée de eᵘ, ln u et u² »
	'5ffe398a-1f35-4681-8b47-e123e3ee03f7', // T_SPE,T_COMP « Point d'inflexion lu sur la courbe de f″ »
	'74d77343-34b9-4259-94c2-c9e2c473b052', // 1_SPE « Calculer une dérivée »
	'806c10f4-d04c-44c2-9af1-84a65b636aca', // T_SPE,T_COMP « Limite d'une fonction par opérations, sans forme indéterminée »
	'8997f7c6-4a99-44e0-bd03-e76c7e69c596', // 1_SPE « Dériver un produit »
	'8b599a53-7e46-44a1-8e48-860c4d501b14', // T_SPE,T_COMP « Dériver g(ax + b) »
	'8ce83078-19e4-49fd-93a2-832136139fbc', // T_SPE « Inégalité arithmético-géométrique »
	'9102bbb0-1e20-45d0-9af6-575a6a6f1f86', // T_SPE,T_COMP « Point d'inflexion lu sur la courbe de f′ »
	'9a8bf09c-4d16-4612-b89d-5a0bd8af16b7', // T_SPE « Dérivée n-ième d'une fonction »
	'a3fa892a-6b80-4d70-857d-dbb98ffbc117', // T_SPE,T_COMP « Calculer une dérivée seconde »
	'aa8e1716-c6e1-4247-8d7e-4c77ff910b5c', // T_SPE « Démontrer que la courbe est au-dessus de ses tangentes quand f″ est positive »
	'bc1807a1-400e-4645-9f22-1157addd36bc', // T_SPE « Composée de deux fonctions : calculer v∘u »
	'c4775a3a-114f-41bb-a469-d29c5484dde7', // T_SPE,T_COMP « Intervalle de convexité ou de concavité par le signe de f″ »
	'f1440b52-5a2b-4e6a-a112-7182b029d023', // 1_SPE « Dériver un quotient »
	'f52b93c4-ba45-4bb1-8d4f-e9f34f413f65', // T_SPE « Dérivée d'une composée : √u, uⁿ, cos u, sin u »
	'fdbc6cb0-7612-4c8a-8028-5028b16548df' // T_SPE « Courbe de Lorenz et indice de Gini »
];

/** Chantier series-1spe-geometrie-reperee (2026-12-13) : erreurs prévues des 21 modèles publiés repris dans les
 *  séries de la géométrie repérée (1re spé, Préparation de 2de). Seuls `expectedErrors` et `testSpecs` changent. */
const LOGARITHME_ERREURS_TCOMP: readonly string[] = [
	'14036c68-6854-422b-b06d-3890b3745573', // T_SPE,T_COMP « Résoudre une inéquation avec ln »
	'1a57c0a4-8992-4c3f-8ca7-f1a7ce9320dc', // T_SPE,T_COMP « ln et exp, fonctions réciproques : calculer sans calculatrice »
	'28ede1b8-76ec-4343-aab3-cd4f5f8a37a2', // T_SPE « Problème : demi-vie, doublement (exp et ln) »
	'2d8d1efd-3882-4797-b7ed-adf3b3e40b31', // T_SPE,T_COMP « Démontrer la dérivée de la fonction logarithme népérien »
	'4ee9a359-c6b1-43af-9082-24cc6cdc8c53', // T_SPE « Seuil par la loi binomiale »
	'6137a555-a62d-4382-b509-4a6f7cbd346b', // 1_SPE,T_COMP « Quotient d'exponentielles »
	'66f033c1-32f2-4517-a38c-819fb9b32abe', // T_SPE,T_COMP « Résoudre une équation avec exp »
	'6a5e58da-8015-4d0d-9a1f-6c8e8d9cae4d', // 1_SPE « Résoudre une inéquation du type eᵘ < eᶜ »
	'6fe11613-789b-43c1-a38b-0d72bcb0d44e', // 1_SPE « Résoudre une équation du type eᵘ = eᶜ »
	'7179a3b5-580a-4696-a22e-cd5f89c32c29', // 1_SPE « Résoudre une équation du type eᵘ = eᵛ »
	'723779c8-23a5-4768-9648-a19cab5558be', // T_SPE,T_COMP « Dérivée d'une fonction avec ln »
	'7f13ca89-ad64-4665-9f6b-e11fad8f8b08', // T_SPE,T_COMP « Intervalle de croissance ou de décroissance d'une fonction avec ln »
	'a6b6db45-3c42-42a3-b697-5a31f3e7f0cc', // T_SPE,T_COMP « Limite de b + a ln x en 0 »
	'baf6dc34-8ffb-4e8f-bac7-a59775d18e0d', // T_SPE « Algorithme de Brouncker pour ln 2 en Python »
	'd3301f2d-6293-4766-a789-d432cb11b489', // T_SPE,T_COMP « Résoudre une équation avec ln »
	'e6b429b4-e6b4-41a1-b25b-57b66c989ce4', // 1_SPE,T_COMP « Produit d'exponentielles »
	'f1963ef2-4618-4ae7-9491-9955dacd0258', // T_SPE,T_COMP « Seuil : plus petit entier n tel que qⁿ dépasse une valeur (logarithme) »
	'f455700a-468b-4ca0-bf2d-2b7bde135416', // T_SPE « Algorithme de Briggs pour le logarithme en Python »
	'ffd5c051-3db1-416b-9279-ee740ffb8d34' // T_SPE,T_COMP « Propriétés algébriques du logarithme »
];

const LOGARITHME_ERREURS_TSPE: readonly string[] = [
	'043436d5-b6ad-4525-ab33-6b5bb0ebc48e', // T_SPE « Raisonner par équivalence »
	'2cef3442-e79c-4be5-b139-dce2d32a9fb0', // T_SPE « Croissances comparées : logarithme et puissances »
	'560effd0-8fce-46a7-b59e-bc4988f4f1fc', // T_SPE,T_COMP « Transformer une écriture exponentielle »
	'8a28feb1-5d10-4f61-8215-5550568f2554', // T_SPE « Démontrer que (1 + x/n)ⁿ tend vers eˣ »
	'97309b20-645e-403b-8531-5334374a5996', // T_SPE « Fonction x ↦ xᵃ : définition, valeurs, dérivée »
	'f68e6a98-a41a-4f13-8c25-a5d00730f10e' // T_SPE « Démontrer la limite en 0 de x ln x »
];

const PRODUIT_SCALAIRE_ERREURS_TSPE: readonly string[] = [
	'119b9148-e95b-4865-b0d4-52f0cf264de2', // T_SPE « Espace : norme d'un vecteur »
	'1277a5b6-b979-4e3b-b5b6-e10aedfbedfb', // T_SPE « Espace : calculer un produit scalaire »
	'274804ba-fc76-47aa-93c9-d271a0cf64f6', // T_SPE « Démontrer que le projeté orthogonal sur un plan est le point le plus proche »
	'294206b9-0b78-412f-9528-505d53b372eb', // T_SPE « Espace : orthogonalité, trouver le paramètre »
	'2af3814b-0991-48b3-86bb-5046c91f6e56', // T_SPE « Espace : développer ‖u + v‖² »
	'2edf8213-0225-4ec8-b21f-1872e84661aa', // T_SPE « Espace : calculer une longueur avec le produit scalaire »
	'31d52b00-dfb6-482d-b65f-89534b333522', // T_SPE « Espace : sphère circonscrite à un tétraèdre »
	'49b2182f-67e3-4243-b628-483dc9cea18a', // T_SPE « Espace : symétrie du produit scalaire »
	'4f056eb3-1626-44ad-828c-d0e39d1956da', // T_SPE « Espace : distance d'un point à une droite »
	'74363137-8fef-4a59-bb0a-ce1c0908198f', // 1_SPE « Norme d'une somme ou d'une différence »
	'7c8bd127-d67e-47ba-a4ad-1277833ab12f', // T_SPE « Espace : produit scalaire par polarisation »
	'aaa16821-b175-45c9-9085-84b879d77ae6', // T_SPE « Espace : aire et volume en repère »
	'b6392aeb-fcd3-44ee-bfb3-f832fb0e04b3', // T_SPE « Fonction scalaire de Leibniz »
	'ba8ae428-e22b-4b01-b3d7-9d42af96a6c3', // 1_SPE « Produit scalaire avec les normes et l'angle »
	'ca36b9c4-27b9-4376-ac37-7351a100abf5', // T_SPE « Espace : calculer un angle avec le produit scalaire »
	'd520539a-4d14-492d-8d85-a303a6c30798', // 1_SPE « Bilinéarité du produit scalaire »
	'f42d3f90-8f8e-4c5b-abe3-fcc1ae15fec0', // T_SPE « Espace : bilinéarité du produit scalaire »
	'f7c15433-a944-4440-bb42-4a2f899e5f06', // 1_SPE « Al-Kashi : calculer un angle »
	'fe407c88-478d-419e-aa02-8b3c8e1a917a' // 1_SPE « Produit scalaire avec les coordonnées »
];

const EQUATIONS_ESPACE_ERREURS_TSPE: readonly string[] = [
	'0808e518-9aa6-4241-85b0-5132033fe3c8', // T_SPE « Espace : intersection d'une droite et d'un plan »
	'0dacdcc5-da3b-49ae-bba5-f795d5e1301b', // T_SPE « Démontrer l'équation cartésienne d'un plan dont on connaît un vecteur normal et un point »
	'15f1bdd0-e293-435b-b83e-072be415a5e1', // T_SPE « Espace : intersection d'une sphère et d'une droite »
	'2b240d8c-bdc2-4a55-a8db-a028f02ec889', // T_SPE « Espace : trouver un vecteur directeur ou un vecteur normal »
	'31b49cdf-3d54-44e2-a01d-c4597f335758', // T_SPE « Espace : distance d'un point à un plan »
	'33be404b-d498-4243-8653-dbb819ea7542', // T_SPE « Espace : lire une représentation paramétrique de droite »
	'34b03dee-865d-405c-a284-abfac4248997', // T_SPE « Espace : intersection d'une sphère et d'un plan »
	'646b4cd3-71da-4092-9542-5fee745b3043', // T_SPE « Espace : équation d'une sphère, centre et rayon »
	'86efd357-5bf1-440d-b42f-447a31e513c5', // T_SPE « Espace : reconnaître un plan par son équation »
	'8767110f-dedc-4315-bed7-7023c2d219ec', // T_SPE « Espace : lieux géométriques »
	'91c7b083-8714-4559-9a6e-8e9fe86b59bd', // T_SPE « Espace : vecteur normal lu sur une équation de plan »
	'95f04c3e-03e1-4db4-a16e-36b713a2273f', // T_SPE « Espace : projeté orthogonal sur un plan »
	'b9696ffd-c71c-4560-9872-0d4ee95dd6ad', // T_SPE « Espace : déterminer l'intersection de deux plans »
	'bf13ac32-b462-4f19-bb11-4f281e1c21e0', // T_SPE « Espace : point d'une sphère d'équation donnée »
	'd192da3e-534d-4c3e-b30e-68c9f166b8a9', // T_SPE « Espace : équation cartésienne d'un plan (calculer d) »
	'd6eebe08-5197-4c59-a86f-5600b2f0cabc', // T_SPE « Espace : plan tangent à une sphère en un point »
	'eae25eba-49aa-4be5-a3ae-eef9ec4e0a31' // T_SPE « Espace : projeté orthogonal d'un point sur une droite »
];

const TRIGO_ERREURS_TSPE: readonly string[] = [
	'0a2d3681-eb19-43db-89e9-762c406d9db4', // T_SPE « Dériver une fonction construite avec cos et sin »
	'42f091c1-35f2-47e4-8fb3-e38c1bbf0dfd', // T_SPE « Résoudre cos(2x) = a ou sin(2x) = a sur un intervalle »
	'463f483e-51e1-49f9-a347-2e33bdef954a', // T_SPE « Résoudre cos x ≥ a ou cos x < a sur un tour »
	'5072030d-8036-4621-a92b-75df54d371f9', // T_SPE « Lire la période sur la courbe d'une fonction trigonométrique »
	'5a89b292-e311-40fb-9115-e6572d031e40', // 1_SPE « Cosinus et sinus des angles remarquables »
	'679a2e3e-d034-4c9f-8c8f-5e0b6f545d1a', // 1_SPE « Cosinus et sinus d'angles associés »
	'68db64b0-95a8-4173-9bae-1125a1e36ea3', // T_SPE « Lire une image sur une courbe »
	'7026a36a-dc96-4d46-8c39-950220a60f82', // T_SPE « Étudier les variations d'une fonction avec cos ou sin »
	'77b5e06d-1040-49ca-b8a4-f524ab0448ac', // T_SPE « Variations de cos et sin entre −π et π »
	'7df468d6-647c-4b59-9a6c-026a2279fd86', // T_SPE « Période de x ↦ cos(ax + b) et x ↦ sin(ax + b) »
	'99c772c0-3a0c-4f63-b01e-a7da4de812c4', // T_SPE « Équations trigonométriques sans solution »
	'9c7fb7cf-42b3-462e-9a8b-4c4cd8f37278', // T_SPE « Résoudre cos x ⩽ a ou sin x ⩾ a entre −π et π (bornes comprises) »
	'aad6c700-242c-40a4-bd13-f24b016a8a59', // 1_SPE « Lire le réel associé à un point du cercle »
	'afd9b3ff-c4ee-4061-ab99-7589aa1dc045', // T_SPE « Résoudre sin x = a sur un tour (valeurs remarquables) »
	'cac2d6ed-c215-4e58-aaeb-1b314476f41d', // T_SPE « Optimum d'une fonction avec cos ou sin »
	'f7194c9d-5056-4444-8a66-78205d1dde32', // 1_SPE « Ramener un réel dans ]−π ; π] »
	'f96d3e43-ada2-48e5-a6a8-dc2482a4b650', // T_SPE « Lire un maximum ou un minimum sur une courbe »
	'fccd570b-6e51-4fef-88f9-fa7e61a5c673', // T_SPE « Résoudre sin x > a sur un tour »
	'fe0dd759-e471-42a3-a25b-69201ce36882', // T_SPE « Fonction tangente : propriétés, dérivée, tangente »
	'fece187e-691f-488b-84c6-d37c84173066' // T_SPE « Résoudre cos x = a sur un tour (valeurs remarquables) »
];

const EQUA_DIFF_ERREURS_TSPE: readonly string[] = [
	'e332140f-28aa-4069-bbc2-88ee18c81ea0', // T_SPE « Coefficient d'une primitive de la forme (v′∘u)×u′ »
	'264b9c11-e171-4a2c-9b6e-d5151b309e99', // T_SPE « Primitive de cos(ωx) et sin(ωx) »
	'23402520-cbc3-4d49-b6dc-999e1ff17e3c', // T_SPE « Primitive de sinus et cosinus vérifiant une condition »
	'90ddb100-bd29-43fe-a84c-aa3695c36326', // T_SPE « Autres équations différentielles, équation logistique »
	'e02fb162-ca4e-417c-ae37-e39a3798f16c' // T_SPE « Solution de y′ = ay + f à partir d'une solution particulière »
];

const GRANDS_NOMBRES_ERREURS_TSPE: readonly string[] = [
	'040b57c3-e994-4e93-8cc4-daaef9f5467d', // T_SPE « Démontrer l'espérance de la loi binomiale »,
	'0943e867-e639-45f5-939d-df7492d0ecaf', // T_SPE « Inégalité de Bienaymé-Tchebychev »,
	'32bf80ae-9321-48cd-aa5a-12eeb6fbb9aa', // T_SPE « Variance de aX + b : V(aX) = a²V(X) »,
	'38c8774e-6352-4cc3-974a-ed2f6e19636c', // T_SPE « Estimer une proportion par l'inégalité de Bienaymé-Tchebychev »,
	'3e797f0a-bcb2-49a7-850c-e673cbf32811', // T_SPE « Démontrer la variance de la loi binomiale »,
	'71cb8ab7-664a-45f6-83b0-6b0739ebb5a1', // T_SPE « Somme de variables aléatoires indépendantes : variance »,
	'7974722d-6328-4388-a4fd-418cc0e25600', // T_SPE « Espérance de aX + bY : linéarité »,
	'7f9366af-1eee-44c2-9afc-681370c0a9c7', // T_SPE « Marche aléatoire et loi binomiale »,
	'81353e4d-b232-417e-a8f6-c10244f8b4a3', // T_SPE « E(XY) = E(X)E(Y) et variance d'une somme »,
	'91db0034-86d4-49bf-b190-0884db19e9b7', // T_SPE « Inégalité de concentration : taille d'échantillon »,
	'957c2012-54af-4a3f-90e0-47487acb3d73', // T_SPE « Simuler une marche aléatoire en Python »,
	'95f73515-63c1-45e2-9b99-242335d8ad03', // T_SPE « Inégalité de concentration : majorant »,
	'a24cffa6-79e7-4193-b738-c7a749377ba5', // T_SPE « Écart type des moyennes d'échantillons en Python »,
	'aced2e6c-0f00-49ac-bcde-821d2bc91e9b', // T_SPE « Échantillon de taille n : variance et écart type de Sₙ et Mₙ »,
	'c413489d-a61f-44b4-b58b-fd23b31fb460', // T_SPE « Loi de la somme de deux variables »,
	'd01b1293-f104-48da-a84b-70bd31ec1d41', // T_SPE « Comparer avec Bienaymé-Tchebychev en Python »,
	'daa7f4e5-593c-4948-bf0b-feb3f96e797e', // T_SPE « Probabilité de l'écart à pn en Python »,
	'de8fa591-56a6-4766-8799-0cb72b9f0073', // T_SPE « Échantillon de taille n : espérance de Sₙ »,
	'e8e14e8f-9e4d-4195-ae90-b4203412059a', // T_SPE « Écrire une variable comme somme »,
	'f55ce309-ec88-4b89-86d6-3297a75aa269' // T_SPE « Concentration : sondage, sex ratio, demi-vie »
];

const INTEGRALES_ERREURS_TSPE: readonly string[] = [
	'fc2ea212-c23b-407a-b4b7-6f3a48b40ef5', // T_SPE « Intégration par parties »
	'e68152f7-f990-4788-ae8f-0e49ec6e2778', // T_SPE « Linéarité de l'intégrale »
	'fafe2d94-06f5-43b4-b720-611708835b2b', // T_SPE « Majorer une intégrale par une autre fonction »
	'6035aa61-12d4-4a6e-82b1-9455d46fae82', // T_SPE « Suite d'intégrales »
	'c9cd3e4e-acdf-4696-bf88-6f958e786de5', // T_SPE « Méthode des milieux en Python »
	'22f0fe4b-59dd-4750-ac1b-78417647246b', // T_SPE « Approcher une aire par deux suites adjacentes »
	'a4fab858-4011-4fda-9dec-5a3550ffa589' // T_SPE « Encadrer Hₙ par des intégrales »
];

const BINOMIALE_ERREURS_TSPE: readonly string[] = [
	'13e2d419-770b-4e97-a2f8-972d467cf2fc', // T_SPE,T_COMP « Loi géométrique : P(X = k), P(X ⩽ k), P(X > k) »
	'570f91d5-75e6-4af8-b22b-67fae6c4bde1', // 1_SPE « Probabilité d'un événement du type X ≥ a, X < a ou a ≤ X ≤ b »
	'5925e666-75c5-45a7-91d8-dd92f9853ead', // T_SPE « Deux ou trois tirages sans remise »
	'76b4061b-1b1a-4513-9aeb-c991ca3d5334', // T_SPE,T_COMP « Loi géométrique : nombre moyen de tentatives »
	'7d3632bb-f590-446f-8a4e-26e1e5fdcdbf', // T_SPE,T_COMP « Loi géométrique : absence de mémoire »
	'883c9922-023c-47ee-acef-e112a13ae955', // T_SPE « Compléter l'arbre de trois épreuves »
	'8d03f8c1-0a03-400e-9e1b-fa8ba0879579', // T_SPE « Loi de Poisson, limite de lois binomiales »
	'a362079f-ec81-44c8-84f9-a994048b2f0e', // 1_SPE « Événements {X = a} et {X ⩽ a} »
	'a4b9281f-3e12-4ae3-a4b7-3ac02043f491', // T_SPE,T_TECHNO « Démontrer l'expression de la probabilité de k succès dans un schéma de Bernoulli »
	'd683e906-b1ca-44f0-bed5-8df2a9740b11', // 1_SPE,1_TECHNO « Probabilités de la loi de X à partir d'un arbre pondéré »
	'ea48f760-341d-431b-89aa-49c1798de4d8', // T_SPE « Calculer avec des probabilités conditionnelles »
	'eb12ac14-2618-43aa-995f-491d56a57406', // T_SPE « Arbre d'une succession : chemins, indépendance »
	'ecf4d46b-02d5-4fd1-86db-eac7b017a257' // T_SPE,T_TECHNO « Probabilités totales »
];

const GEOMETRIE_REPEREE_ERREURS_1SPE: readonly string[] = [
	'36c21f21-fee5-4d2e-a191-364b42039cd1', // 2 « Vecteur directeur d'une droite donnée par une équation »
	'3a6583b5-9cc4-4005-9eb8-742828c5f7b4', // 1_SPE « Équation d’un cercle de centre et rayon donnés »
	'518f7f0b-389b-4cf2-b67c-5591ca00afb9', // 1_SPE « Droite perpendiculaire passant par un point »
	'576e8aed-3ea2-4bdd-8584-89d247fd3f03', // 2 « Distance entre deux points »
	'59f818c4-e3e0-460c-8635-857236c61b13', // 2 « Coordonnées du milieu d'un segment »
	'60a428b9-72d0-4375-99a3-26ef6f594d3b', // 1_SPE « Centre et rayon d’un cercle à partir de son équation développée »
	'64f54fc1-1222-4795-bcb9-305262667688', // 1_SPE,2 « Points équidistants de l'axe des abscisses et d'un point »
	'718b7183-415b-4a86-bbf1-70a3c1eb0c6c', // 2 « Point d'intersection de deux droites »
	'71d10661-2f62-47df-9e00-37e2a6789080', // 1_SPE « Lire un vecteur normal sur une équation de droite »
	'7c0f1c1a-e415-499c-97ac-cb6060f99105', // 2 « Équation cartésienne d'une droite »
	'81811b59-b17c-4d94-bbd4-7f5515b4dd6d', // 1_SPE « Équation d'une hauteur d'un triangle »
	'8cbfcf4b-5529-4b6c-bb75-453224840ab3', // 1_SPE « Intersection d'une parabole et d'une droite parallèle à un axe »
	'9bea5ec2-237f-4ad8-bc21-b4374b85c6f4', // 1_SPE « Coordonnées du projeté orthogonal d'un point sur une droite »
	'9f4c4a19-1408-412c-ad7b-0c31c8b0ee42', // 1_SPE « Étudier une configuration dans un repère »
	'a6d7b414-b42d-4378-a3fd-eff48890cc72', // 1_SPE « Équation d’un cercle : centre et point, ou diamètre »
	'a98fd3cf-9e7e-4761-be91-c66ea087c34d', // 1_SPE « Intersection d'un cercle et d'une droite parallèle à un axe »
	'bbafb6dd-72b6-4d13-b435-fbbea6b669ba', // 1_SPE « Synthèse avec le produit scalaire : carré, projeté et cercle »
	'c2add21a-3c8a-4f02-bb87-59755c033510', // 1_SPE « Équation de la médiatrice d'un segment »
	'd8a958ba-c6f2-4e6b-b4c9-ee7b370cc03e', // 2 « Équation d'une droite par un point et un vecteur directeur »
	'e710f32f-993f-4c49-9b18-f06ace3f1af7', // 1_SPE « Équation de droite : un point et un vecteur normal »
	'f6c423de-acdf-4e7e-a622-feabdb289cce' // 1_SPE « Distance d'un point à une droite »
];

/** Erreurs prévues de 9 modèles publiés repris dans les séries de « Notion de fonction » (3e,
 *  chantier series-3e-fonctions, phase 0 validée par David le 2026-12-13) */
const FONCTIONS_ERREURS_3: readonly string[] = [
	'0a470416-e296-4f2b-b11d-dee7150ebc7a', // 3 « Bloc personnalisé »
	'6ad254b4-69c3-49db-9541-fa921964cefc', // 3,1_TECHNO « Formule, tableau de valeurs, courbe »
	'6f3c6c5f-97ed-4a95-9c86-8410543a7216', // 5 « Lire un graphique cartésien »
	'87e396e4-dd51-43a5-b209-2ba406005ff6', // 5 « Lire un tableau de valeurs »
	'bd2aa548-31ca-4cbc-9ae0-b38f93dbcedb', // 4 « Remonter un programme de calcul »
	'cb545bd7-befe-4bec-94f2-1fe37328b73b', // 4 « Produire une formule »
	'd820232a-62a0-422f-9c08-33b279258af1', // 3 « Image et antécédent »
	'e678f1d0-9b29-4829-a3fa-96420eb9cff2', // 4 « Formule, tableau et graphique »
	'edcc194a-bf2a-45ea-a20f-dd1d06713cdc' // 4 « Appliquer un programme de calcul »
];

/** Erreurs prévues de 15 modèles publiés repris dans les séries de « Fonctions linéaires » (3e,
 *  chantier series-3e-fonctions-lineaires, phase 0 validée par David le 2026-12-14) */
const FONCTIONS_LINEAIRES_ERREURS_3: readonly string[] = [
	'19889310-745e-4dba-b236-38b3f813e71d', // 3 « Proportionnalité, graphique et Thalès »
	'24f7a007-bb6a-42a4-b1b0-de257308b375', // 3 « Diminution »
	'290dcf6f-02ee-4c2b-a38f-fa4e860e601c', // 3 « Augmentation »
	'44a3062b-4e55-44e8-b40d-ac7218b58cb7', // 4 « Calculer une quatrième proportionnelle »
	'45247528-23f3-44cc-860e-afe643abaf2b', // 3 « Fonction linéaire et proportionnalité »
	'4f599434-9927-4420-bf62-f8047ca65bec', // 4 « Calculer avec des pourcentages »
	'570a6e6b-5a4c-448e-bbf2-0eff29c4e0ba', // 5 « Reconnaître la proportionnalité par les quotients »
	'76f5f143-14c0-4181-8e8c-525aa4f99292', // 4,3 « Diminution et coefficient multiplicateur »
	'77500c81-ffb6-4404-a096-89476d219565', // 3 « Résoudre f(x) ⩽ k sur un graphique »
	'81dda1bd-cd4f-4055-9427-072d8f7f513c', // 3 « Calculer une image par une fonction linéaire »
	'ae7a332e-c69a-4f4a-aa32-cb38c6b1ef42', // 5 « Déterminer le coefficient de proportionnalité »
	'ccb51039-cf8d-4edf-8d8e-9288e8fa11e2', // 4,3 « Augmentation et coefficient multiplicateur »
	'd727be44-bd71-4697-ba1e-c56167b8ac63', // 4 « Le coefficient multiplicateur »
	'eb04ebf7-8476-4c01-8e6b-25fc488a1acb', // 3 « Résoudre f(x) = k sur un graphique »
	'ef08a256-64ee-49d4-aad7-d87a8a9d7d02' // 5 « Utiliser un pourcentage : réduction »
];

/** Erreurs prévues de 2 modèles publiés et correction de b213f446 v2, repris dans les séries de
 *  « Fonctions affines » (3e, chantier series-3e-fonctions-affines, phase 0 validée par David le
 *  2026-12-15 ; docs/wip/questions/series-3e-fonctions-affines-publies.py) */
const FONCTIONS_AFFINES_ERREURS_3: readonly string[] = [
	'15ddcc75-6c66-4ad1-a9e9-cd843241d006', // 3 « Déterminer une image par une fonction affine »
	'b213f446-242b-4177-851a-2c50978a9f5f', // 3 « Représenter graphiquement une fonction affine »
	'd4f38d30-3575-472f-827c-cc2d8ad6c651' // « Lire les coordonnées d'un point »
];

/** Erreurs prévues de 5 modèles publiés repris dans les séries d'« Équations et inéquations » (3e,
 *  chantier series-3e-equations, liste validée par David) */
const EQUATIONS_ERREURS_3: readonly string[] = [
	'24aff7b0-dded-4530-b743-1072643bd7be', // 3 « Résoudre une inéquation ax ⩾ b »
	'2ab49a6f-2fc4-4583-9cbb-46ace580c019', // 3 « Résoudre une équation produit nul »
	'320f5ac7-b16a-48a7-b136-704d62854138', // 3 « Résoudre ax ⩾ b graphiquement »
	'779ee55a-2fc4-4778-b7b0-4ea4b99e5646', // 4 « Équation linéaire du premier degré »
	'c81c5852-9be1-4bd0-bc87-855faabb54f5' // 4 « Équation linéaire du premier degré »
];

/** Erreurs prévues de 2 modèles publiés repris dans les séries de « Translations et vecteurs » (3e,
 *  chantier series-3e-vecteurs) */
const VECTEURS_ERREURS_3: readonly string[] = [
	'e7ef2835-a2c6-4666-b288-a56c2570e7a5', // 4 « Ce que conserve une translation »
	'95bea43b-c956-47f0-b66b-31c93a79fde6' // 5 « Côtés opposés et diagonales d'un parallélogramme »
];

/** Erreurs prévues de 8 modèles publiés repris dans les séries de « Statistiques » (3e,
 *  chantier series-3e-statistiques) */
const STATISTIQUES_ERREURS_3: readonly string[] = [
	'1bd7378d-e2e3-4c28-af26-16fa904e58dd', // 3 « Lire une boîte à moustaches »
	'4604b429-1559-4406-800a-4d73340c8b8a', // 4 « Calculer une étendue »
	'5c092e43-3bb3-4f5d-8eaf-5f9da9a70039', // 4,3 « Formules du tableur »
	'6acde723-b599-40ec-99b5-eb22f3c578a4', // 3 « Effectifs cumulés croissants »
	'96992ea8-a78f-433d-90e4-5824ed7afb45', // 3 « Médiane d'une série à effectifs »
	'acaa7317-3003-4b1a-bde4-ac95bcd3016c', // 3 « Quartiles d'une série à effectifs »
	'b2908d52-9b12-478e-a0d9-acebce7b013f', // 4 « Déterminer la médiane »
	'c2497d96-498e-463a-82a0-611705a6e249' // 4 « Moyenne pondérée »
];

/** Erreurs prévues de 10 modèles publiés repris dans les séries de « Développer et factoriser » (3e,
 *  chantier series-3e-calcul-litteral, phase 0 validée par David le 2026-12-13) */
const CALCUL_LITTERAL_ERREURS_3: readonly string[] = [
	'1703620c-ceb3-48ec-bc08-de90d54086a1', // 3 « Développer un double produit »,
	'18e2afca-3e36-4dfc-b92b-38c9a6f4bb1a', // 3 « Développer (a + b)² et (a − b)² »,
	'32cf5766-85eb-46c0-8885-4b6a00ee8a97', // 3 « Développer $(a+b)(a-b)$ »,
	'843c3186-afc6-4ccd-83f7-beab64d3e420', // 3 « Déterminer l'opposé d'une expression »,
	'962da675-6cde-45c9-9ba4-56d96a2be9c6', // 3 « Plusieurs variables »,
	'a6a6c491-be89-4a81-8a9d-6412c2396f2d', // 3 « Développer $(a+b)(a-b)$ »,
	'bfbd40fc-0d37-4af1-9c4f-4fe5c793a74c', // 3 « Programmes de calcul équivalents »,
	'c32ebff9-7e10-400e-bc06-c376f6991ea8', // 3 « Enlever les parenthèses »,
	'dcaabf69-d84c-4498-a0d3-4584d5972cd4', // 3 « Factoriser avec un facteur commun »,
	'ff9bb2fb-9104-43af-98a8-344df090f716' // 3 « Factoriser $a^2-b^2$ »
];

/** Erreurs prévues de 44 modèles publiés repris dans les séries de la loi binomiale (Tle comp.,
 *  chantier series-tcomp-binomiale, phase 0 validée par David le 2026-12-13) */
const BINOMIALE_ERREURS_TCOMP: readonly string[] = [
	'04e65a91-c47e-4aa9-a92f-aa652e03adbb', // T_TECHNO,T_COMP « Coefficients binomiaux au triangle de Pascal (n ⩽ 10) »
	'07ebdcbe-dc7c-45cf-ad81-df70231719a2', // T_SPE,T_COMP,T_TECHNO « Coefficients binomiaux : chemins à k succès »
	'1043c29e-4d7c-4128-a5d8-f35ec390900e', // T_SPE,T_COMP « Loi de Bernoulli : variance »
	'1cfc575d-e122-406d-9b4e-60556d3260a5', // 2 « Probabilité d'un chemin dans un arbre pondéré »
	'2c116f4d-d7ef-4d8c-8114-9f113a983c4c', // 1_SPE,T_TECHNO « Contrôle qualité : d'où vient la pièce défectueuse ? »
	'38001c3f-f4e9-46ec-beb7-0d2a373f54d4', // T_SPE,T_COMP « Loi binomiale : variance et écart type »
	'3cb90b97-2ec4-4050-973e-4b194aa65fb3', // T_COMP « Loi uniforme sur {1, …, n} : probabilités »
	'4016b05c-f6cf-4fe1-a1e8-19067a57a931', // 2 « Tableau croisé : probabilités conditionnelles sachant A »
	'42bb2d66-4559-4a1b-8124-de6977fbb0b1', // 1_SPE,1_GEN,1_TECHNO,T_COMP « Arbre de trois épreuves de Bernoulli »
	'4943ca05-f96a-43cf-ab60-a89f56e88ea7', // T_SPE,T_COMP « Loi binomiale : P(X = k) avec une table »
	'4ccf75c2-eae2-4d85-8045-50bdf26add73', // 1_TECHNO,T_COMP « Espérance d'une loi de Bernoulli »
	'4dcbae71-f935-4792-93fe-0357b18e3511', // T_SPE,T_COMP « Coefficients binomiaux particuliers »
	'4ff9d049-afd9-4fd2-be40-f8e242923af4', // T_SPE,T_COMP,T_TECHNO « Loi binomiale : identifier les paramètres n et p »
	'5ba712bc-fda7-4d3c-80ee-b2aa8de6cc4f', // 1_SPE,1_TECHNO,T_TECHNO « Formule des probabilités totales »
	'69a05f98-9dd9-4ce5-b23e-5376e85fbbaf', // 1_SPE,T_TECHNO,T_COMP « Probabilité « inverse » à partir d'un arbre »
	'6c80b4ec-541d-47dc-a652-13b51f9b8b9b', // T_SPE,T_COMP « Loi binomiale : seuil et intervalle avec une table »
	'6dd2f133-e203-4cf6-a422-6a0e716203f3', // 1_SPE,1_TECHNO,T_TECHNO « Construire un arbre pondéré à partir d'un énoncé »
	'6fbc355c-aca7-4e2e-8a55-78b3a5722e17', // 1_SPE,1_TECHNO,T_TECHNO « Espérance à partir d'un énoncé »
	'77d6fedc-1643-4451-a685-2451dc1616cb', // 2 « Parmi les… : modéliser un tableau croisé ou un sondage »
	'7a58b19e-e3bf-4803-884c-0e0918b8cb6a', // T_SPE,T_COMP « Loi binomiale : P(a ⩽ X ⩽ b) avec une table »
	'7e357962-aa93-43cd-a3d5-3c0020f0020b', // T_SPE,T_COMP « Probabilité d'une issue (x₁, …, xₙ) »
	'8354a0e7-f707-48e0-ac3d-f43cc5b2e2fa', // 1_SPE,1_TECHNO,T_TECHNO « Espérance à partir de la loi »
	'88d644e6-24b5-4971-bcc3-f4ce17251412', // T_SPE « Problème de la surréservation en Python »
	'94b22887-26db-491d-aa5e-ca3f828eafb7', // 2 « Faux positifs : P_M(T) ou P_T(M) »
	'96be181c-6cd4-43e9-9291-1cd526955408', // T_SPE,T_TECHNO « Python : ligne du triangle de Pascal »
	'970dab52-4ded-45f7-988f-0ddf6e68c554', // T_SPE,T_COMP « Symétrie des coefficients binomiaux »
	'9d7c4d98-c7fe-4c2e-8993-d162294e1dde', // 2 « Compléter une branche d'un arbre pondéré »
	'9fa1b0e9-82b4-487d-a97b-cc7c16d29a76', // T_TECHNO,T_COMP « La loi binomiale B(n ; p) : ce que compte X »
	'a29488bc-0a0b-4ac8-a799-3d87f9b43d55', // T_SPE,T_TECHNO « Planche de Galton en Python »
	'a95a9c0d-0d5d-4a5a-ab50-294e12bb7f47', // T_SPE,T_COMP,T_TECHNO « Loi binomiale : P(X = k), P(X = 0), P(X ⩾ 1) à la main (n ⩽ 5) »
	'a9c71276-30e3-406f-8082-248cce389824', // 1_SPE,T_TECHNO,T_COMP « Test de dépistage »
	'b535b8fd-1ae5-414d-b20d-964936a307f2', // 1_SPE « Succession de plusieurs épreuves indépendantes »
	'b71b4874-4a12-4655-b306-e56b502414e1', // T_COMP « Loi uniforme sur {1, …, n} : espérance »
	'bacd052e-9780-4f1d-9f6a-2e97733168a9', // T_TECHNO,T_COMP « Diagramme en bâtons d'une loi binomiale »
	'bd9b293f-ddc3-465c-8d9d-3451a897b656', // T_SPE « Univers d'une succession d'épreuves »
	'd5780995-4cd1-49f9-af54-45edca0a27b8', // 1_SPE,1_TECHNO,1_GEN « Deux épreuves indépendantes : « au moins une fois » »
	'd8c9cb60-e9c5-4f38-a8d9-b5c2b83de908', // 1_SPE,1_GEN,1_TECHNO,T_COMP « Probabilités d'une répétition (n ⩽ 4) »
	'dbee4649-3ab6-49f0-8a5e-5814ce15ba43', // T_SPE,T_COMP,T_TECHNO « Loi binomiale : espérance »
	'e82450c7-fbb5-47e4-8a97-7762b8e1c3e6', // T_SPE « Calculer en utilisant l'indépendance »
	'ef34cc66-8aac-4e06-8cb0-d6c4acf93997', // 1_TECHNO,T_COMP « Cours : loi de Bernoulli »
	'ef3c495c-632b-40ec-840d-fbbf7bfc879a', // T_SPE,T_COMP « Relation et triangle de Pascal »
	'f0c8c1fc-d499-4358-aee2-3becbc099f37', // T_SPE,T_COMP « Loi binomiale : P(X > k) avec une table »
	'f2ed0ea0-e285-49fc-93df-9e388cc36eb0', // 1_SPE,1_GEN,1_TECHNO,T_COMP « Répéter une épreuve de Bernoulli »
	'f3e68e4b-9855-4e91-bc0d-7363b7650b86' // 2 « Tableau croisé : probabilité de A sachant B »
];

const AJUSTEMENT_ERREURS_TCOMP: readonly string[] = [
	'007822c5-baf3-49d7-afcc-40fad51bc13c', // T_TECHNO « Effectuer un changement de variable et représenter le nuage »
	'17f35a67-b665-4c4c-9ebf-f0b413ca43d9', // T_COMP « Ajustement par changement de variable z = ln(y) »
	'1c65d58e-8596-4e11-b917-6c8a86d8ef0f', // T_COMP,1_TECHNO,1_GEN « Statistique à deux variables : coordonnées du point moyen »
	'43f1fd84-e598-416a-9df0-1fbeda3ffeba', // T_TECHNO « Chercher le couple (a ; b) qui minimise la somme des carrés »
	'4f328c8c-16c8-40b0-b192-bc2eaa94a867', // 1_GEN,1_TECHNO,T_COMP « Le point moyen d'un nuage de points »
	'68ee10e5-d587-493e-b2cb-75b0e124708b', // T_TECHNO « Conjecturer une relation linéaire entre de nouvelles variables »
	'7461bb44-6811-4f56-9397-6fb3ff82c1b9', // 1_GEN,1_TECHNO,T_COMP « Lire un nuage de points »
	'7d6cf480-b062-4e45-a593-2e85fbeb28b3', // 2,1_SPE,1_GEN,1_TECHNO « Pente d'une droite passant par deux points »
	'7f308eb4-40f9-408e-9c71-012464d0f79d', // 2 « Équation réduite d'une droite »
	'80850db7-d658-4789-b273-bb73635e245d', // T_TECHNO « Ajustement affine après un changement de variable »
	'82ba1365-0c8f-4d04-bce2-4c314748e291', // 2 « Interpréter un quartile »
	'a4de4154-a681-48b9-802a-f5f1b9df6fb9', // 2 « Moyenne après l'ajout ou le retrait d'une valeur »
	'a573d517-be46-442b-a298-03469d286e79', // T_COMP,1_TECHNO,1_GEN « Droite de régression donnée par la calculatrice : estimer une valeur »
	'ba0925ce-e338-4a87-91f5-270c55329e0b', // 2 « Linéarité de la moyenne »
	'd0970fef-774d-4727-8f32-e118b732d9da', // T_COMP « Le rapport interdécile D9 / D1 »
	'e65efb64-9fc9-4d2c-8e3b-8585bd52130a', // T_COMP « Déterminer une droite de régression »
	'f5585668-2ec1-45d1-a279-d82f45903926', // 1_SPE,1_TECHNO,2 « Lire l'équation réduite d'une droite sur un graphique »
	'f88cc70d-a12d-4481-8943-f0532fabd647' // T_TECHNO « Somme des carrés des écarts à une droite »
];

/** Chantier `series-6e-algebre` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Trouver le nombre caché : schémas en barre et motifs » (6e) et dans sa Préparation (CM1, CM2) ;
 *  rien d'autre ne change */
const ALGEBRE_ERREURS_6: readonly string[] = [
	'2af325bb-4e7f-42c2-bb93-c9902bc133d7', // 6 « Schéma en barres : parts égales et un reste »
	'37dd213b-d85f-4774-8e78-b04bd92f774a', // CM1 « Motif évolutif : les trois étapes suivantes »
	'399342ff-6732-450e-82a8-7a934cc04ace', // 6 « Schéma en barres : somme et différence »
	'39bafe0e-3b01-49d8-97d9-a723136a34cf', // 6 « Motif évolutif : trouver la régularité »
	'4c967bde-dc18-457f-867e-de54f9cc7aae', // 6 « Schéma en barres : deux achats pour deux prix »
	'a8ec4c14-04c7-4ebe-9a0c-60234ca6784f', // 6 « Répéter à la main une séquence d'instructions »
	'b28c7f78-5841-4098-955e-16a3df8dca48', // CM1 « Balance : la masse d'un objet »
	'b47f2699-d908-49bb-aa13-d4ba6ccc350d', // CM1 « Suite de nombres : les trois termes suivants »
	'c4011427-3b47-4837-9c98-2fe4b0b93cb1', // CM1 « Schéma en barres : le nombre choisi »
	'd79ea0bc-e25b-4408-9919-50608a10a7ac', // 6 « Schéma en barres : « n fois plus » »
	'd962df2c-671e-4443-988e-a69b2b8a8bc9', // CM2 « Problèmes algébriques : symboles et schémas »
	'e97ca3dd-6e83-429b-a81c-3f23d55b9a7c' // 6 « Schéma en barres : trois parts avec des écarts »
];

/** Chantier series-seconde-droites (2026-12-15) : erreurs prévues ajoutées aux cases d'écriture de
 *  13 modèles publiés repris dans les séries du chapitre « Droites » (2de) ; rien d'autre ne change */
const SERIES_2DE_DROITES: readonly string[] = [
	'2540ca82-26ca-443e-a5f7-5f87a49629e3', // 2 « Lire un vecteur directeur d'une droite sur un graphique »
	'49df6491-f424-4560-8fba-a9c302449e3d', // 2 « Lire la pente d'une droite sur son équation »
	'6564c2bf-4dbc-4558-8a1f-f2aa149991b4', // 2 « Tester l'alignement de trois points en Python »
	'6e074f0e-0c3a-41b8-b70a-82cb402494b3', // 2 « Équation d'une droite passant par deux points »
	'7a3b209d-05b1-400d-98ba-e57d85639d05', // 2 « Trois points alignés : par une équation de droite »
	'7d6cf480-b062-4e45-a593-2e85fbeb28b3', // 2,1_SPE,1_GEN,1_TECHNO « Pente d'une droite passant par deux points »
	'7f308eb4-40f9-408e-9c71-012464d0f79d', // 2 « Équation réduite d'une droite »
	'8009fb19-34db-4736-a1bc-ddf88892a863', // 2 « Partie du plan décrite par des inégalités »
	'9a05a09f-636c-4079-9a8c-210a960644d3', // 2 « Équation réduite d'une droite par deux points, en Python »
	'c23f5a94-269d-4f2d-915a-ca234cec67a6', // 2 « Deux droites données par leurs équations : parallèles ou sécantes ? »
	'c6a96fbf-04be-44c2-a9f0-a8a91689b236', // 2 « Démontrer qu'une droite a une équation de la forme ax + by + c = 0 »
	'e6552232-b549-4966-8863-1cba6f945fcc', // 2 « Équation d'une droite par un point et sa pente »
	'f381c646-80fa-4cd2-86c0-0c3d9ad934be' // 2 « Lire la pente d'une droite sur un graphique »
];

/** Chantier series-seconde-signe (2026-12-15) : erreurs prévues ajoutées aux cases d'écriture de 8 modèles
 *  publiés repris dans les séries du chapitre « Signe d'un produit, d'un quotient » (2de), variations
 *  listées par David (docs/wip/questions/series-seconde-signe-publies.py) ; les variations à tableau de
 *  signes reçoivent `blanks` (cases vides, la réponse vient du tableau) pour les porter ; rien d'autre ne change */
const SERIES_2DE_SIGNE: readonly string[] = [
	'0f673c27-9814-445f-9643-97c5fab9ce5b', // 1_SPE,1_TECHNO,2 « Tableau de signes d'une expression du premier degré »
	'f0163416-0610-49cc-bf2d-83db744dbf43', // 2 « Tableau de signes d'un produit »
	'9c7ab1c7-d3f3-4c78-96f4-c14e5a657574', // 2 « Tableau de signes d'un quotient »
	'd80a7d42-d377-415e-b5b1-5fc0a0b01b5a', // 2 « Résoudre A(x) = 0 avec un tableau de signes »
	'71174c9c-2ab7-4829-9f0f-d8e81e2eb7a8', // 2 « Résoudre A(x) > 0 avec un tableau de signes »
	'284bc012-619b-4692-b0b0-6a26097ca326', // 2 « Résoudre B(x) = 0 avec un tableau de signes (quotient) »
	'118c4696-2486-4ab8-9012-e27ab1986e50', // 2 « Résoudre B(x) > 0 avec un tableau de signes (quotient) »
	'9ed8c72e-60b7-4960-bbbc-fa766f11fd66' // 2 « Résoudre une équation quotient »
];

/** Chantier `series-seconde-tableaux-croises` : erreurs prévues ajoutées à la case du résultat (variation 0)
 *  des 2 modèles publiés en Python repris dans les séries du chapitre des tableaux croisés (2de)
 *  (docs/wip/questions/series-seconde-tableaux-croises-publies.py) ; rien d'autre ne change */
const SERIES_2DE_TABLEAUX_CROISES: readonly string[] = [
	'82101744-ff4a-432e-bd5d-fb55cb16287b', // 2 « Filtrer des individus avec ET, OU, NON, en Python »
	'e5da67bb-79db-47c0-986e-02f99c195ecb' // 2 « Fréquence conditionnelle à partir de deux listes, en Python »
];

/** Chantier `series-seconde-probabilites` : erreurs prévues ajoutées aux cases d'écriture des 9 modèles
 *  publiés repris dans les séries du chapitre des probabilités conditionnelles (2de)
 *  (docs/wip/questions/series-seconde-probabilites-publies.py) ; rien d'autre ne change */
const SERIES_2DE_PROBABILITES: readonly string[] = [
	'0a1ff14f-ac73-4b9e-ab4c-a4d465c78e76', // 2 « Cardinal d'une réunion »
	'23ceafb0-61ea-4ce8-9e38-7a3e1f1a0dd1', // 2 « Construire un tableau croisé d'effectifs »
	'38fe4cd5-90ad-446d-a2cc-936faa2dde13', // 2 « Arbre de deux épreuves indépendantes »
	'5676627b-3989-438c-9c54-5002c0cd7e21', // 2 « Complémentaire d'un ensemble fini »
	'776c4918-08a1-4208-a898-8af3f4cccf79', // 2 « A privé de B »
	'994437aa-6626-4a78-8b6b-f195bb985e9b', // 2 « Notations Ā et E \ A »
	'b28f4a68-de95-4437-9e5a-c423fce38ead', // 2 « Construire un arbre pondéré »
	'cf548ea1-2333-42f8-8d6c-e5af54f2b492', // 2 « Tableau croisé : intersection et probabilité d'un événement »
	'd7507e78-4041-441a-82fc-40de926f92cc' // 2 « Probabilité conditionnelle sur un arbre »
];

/** Chantier `series-6e-triangles` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Calculer un angle sans le mesurer : les triangles » (6e) ; rien d'autre ne change */
/** Erreurs prévues de 22d947f4 v3 et v4, repris dans la Préparation de « Trigonométrie » (3e,
 *  chantier series-3e-trigonometrie, phase 0 validée par David le 2026-12-15 ;
 *  docs/wip/questions/series-3e-trigonometrie-publies.py) */
const TRIGONOMETRIE_ERREURS_3: readonly string[] = [
	'22d947f4-1093-44d1-8d58-96a976520fb7' // 4 « Calculer une longueur avec Pythagore »
];

/** Chantier `series-3e-racine-carree` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre « Résoudre x² = a : racine carrée et fonction carré » (3e), phase 0 validée par David le
 *  2026-12-15 ; docs/wip/questions/series-3e-racine-carree-publies.py) ; rien d'autre ne change */
const RACINE_CARREE_ERREURS_3: readonly string[] = [
	'207d451a-7aba-4824-8bf0-8c70a33a8ad0', // 4 « Encadrer une racine carrée »
	'3806ee3d-efc7-4f7d-ba23-966101aff103', // 3 « Résoudre x² = a »
	'4ce8eb3c-e00a-4a26-adf7-d4f215b8cc3b', // 3 « Boucle « répéter jusqu'à ce que » »
	'70449b92-5917-4aa1-97db-2ae9774ce8e7', // 3 « Problèmes avec la racine carrée »
	'7407f328-e770-49da-8bc8-38cdf6081b6d', // 3 « La courbe de la fonction carré »
	'8cb2cdfd-d905-4e37-bff4-cceeb774fdc9', // 3 « Résoudre x² = a graphiquement »
	'99f5a54a-6ff7-4d8a-abc3-5a942147e0f0', // 4 « Trouver une racine carrée »
	'b14419e7-d24f-4e82-a564-a48723b2dd24', // 3 « Échelle contre un mur »
	'be35cd63-cbd3-4a8e-9171-77c5b2b8f3c6', // 5 « Connaître les carrés »
	'ce6c3465-9f48-4a95-a0eb-457e54e9095b', // 4 « Carré d'une racine »
	'd9eb247d-70e3-49f2-b96a-1f5686cb7e66' // 3 « Agrandir une aire »
];

const TRIANGLES_ERREURS_6: readonly string[] = [
	'7a3e2bc9-bdcc-41b0-b54d-86061d0cba1d', // 6 « Calculer un angle d'un triangle »
	'e4b77481-eacd-43f6-bf5a-6d7e37057a79', // 6 « Les angles des triangles particuliers »
	'ec11ca90-97a1-43b3-b36f-65a0e2f17fc8' // 6 « Le cercle circonscrit à un triangle »
];

/** Chantier `series-6e-durees` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Organiser son temps : horaires et durées » (6e) ; rien d'autre ne change */
const DUREES_ERREURS_6: readonly string[] = [
	'018c28a6-a7a5-4a18-81ab-127ec6ee8083', // 6 « Convertir des durées »
	'0bb7a4ca-9c8c-4d37-a7d9-889aa7ed152a', // 6 « Soustraire des durées (2) »
	'0d7faf05-ac00-4492-a723-7217bb24e765', // 6 « Convertir des durées »
	'16d78592-ccf2-491a-ac33-c83b7a007dce', // CM2 « Quelle heure est-il ? (avec les secondes) »
	'2fda6db8-bec6-4f10-bbef-942d2da65bb5', // CM2 « Problèmes de durées (h, min, s, jours) »
	'311bf024-36c9-4256-9c5a-9444d20086e5', // 6 « Convertir des durées »
	'35ce2472-0efc-4119-9b61-0c25985411d8', // 6 « Convertir des durées »
	'38ba3458-1561-4667-94e8-66302759fe2c', // 6 « Convertir des durées »
	'4c1139bc-b581-4cc2-ab72-d007b6f08ff8', // 6 « Convertir des durées »
	'65c32979-d51b-4c65-9759-f1e8fa9c676e', // 6 « Convertir des durées »
	'66348f97-93b5-4b4e-8671-363d846641ad', // 6 « Ajouter des durées (3) »
	'663fafd3-2a1f-4021-957a-2d94e318481e', // 6 « Soustraire des durées »
	'68134013-62c4-4e4a-bea5-2e87fc4ba199', // CM1 « Problèmes de durées »
	'7a1bce0f-7db4-4e93-a1ea-2bed457995d3', // 6 « Ajouter des durées (2) »
	'9e655e1a-c193-48d5-9190-64ae918e1a03', // CM1 « Quelle heure est-il ? (cadran nu) »
	'b409c04c-81ff-477e-a7fd-f1dc1548e39b', // 6 « Convertir des durées »
	'de806bd6-d768-497c-81ad-c620a8d60aca', // 6 « Ajouter des durées »
	'ebdc9d34-2444-4fe2-847e-7552611e4cfe', // 6 « Convertir des durées »
	'ed61b1c5-4a2a-4c59-bab6-52ee2545fd53', // 6 « Convertir des durées »
	'ee82f057-9b6a-46e6-9892-ca2f9578dd9d', // 6 « Résoudre un problème d'horaires et de durées »
	'f3f00294-bee8-4d32-9a8b-f0218828dc76', // CM1 « Combien de temps a-t-il duré ? (heures et minutes) »
	'ffca5b4a-cb8d-43c2-979e-fb7956046032' // 6 « Années, siècles et millénaires »
];

/** Chantier `series-6e-probabilites` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Mesurer la chance : données et probabilités » (6e) ; rien d'autre ne change */
const PROBABILITES_ERREURS_6: readonly string[] = [
	'07fdaf1b-0faf-47ba-90a9-89fece48b2ac', // CM2 « … chances sur … »
	'101cd4bd-b042-44cc-8065-d27bed53454b', // 6 « Probabilité simple »
	'4290259a-df97-4cd9-a932-a1c22dbf12e7', // 6 « Fréquence »
	'4e196673-02f1-43e1-b895-394185bad8d2', // CM2 6 « Lis la courbe (heure par heure, kg, km) »
	'5081e180-a313-4003-b57a-3f51316b93d5', // CM1 CM2 « Toutes les issues possibles »
	'6cabd2db-ade8-4e08-b1bb-715d0eaa5a99', // 6 « Construire un tableau pour présenter des données »
	'78dcb478-bcde-4234-99bf-4f396d1511e6', // 6 2 « Une probabilité est comprise entre 0 et 1 »
	'9d601156-86e1-4b56-ac11-f6cbf96182b4', // CM2 6 « Lis le diagramme en barres (axe de 100, 200 ou 500) »
	'b371908d-14fc-44a5-a286-d32cc55e6cd5', // 6 « Filtrer les données d'un tableau »
	'c382e240-277c-44eb-a79d-e6a763daa8bf', // CM2 6 « Lis un tableau (grands nombres, décimaux, double entrée) »
	'd8a1484c-3a3c-46ca-8396-5aaacd8c261f' // CM2 6 « Lis le diagramme circulaire »
];

const VOLUMES_ERREURS_6: readonly string[] = [
	'0464c3f6-3b73-49fb-8af2-576574fcaa87', // 6 « Comparer les volumes de deux assemblages de cubes »
	'08337d34-d1fe-4c28-984e-ff71d9833b9e', // CM1 CM2 « Combien de petits cubes ? »
	'5db370fc-6573-4398-aaee-7014947e25b9', // 6 « Connaître le centimètre cube »
	'650dcfc6-19f5-40a5-a9a1-13d3e657d60f', // 6 « Volume d'un assemblage de cubes »
	'ce3c4e11-d2ac-4b56-bf45-58211f085be9' // 6 « Compter les cubes d'un assemblage »
];

/** Chantier `series-3e-probabilites` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Simuler pour prévoir : les probabilités » (3e) ; rien d'autre ne change */
const PROBABILITES_ERREURS_3: readonly string[] = [
	'247fddd1-1467-46db-888a-0871b02617c5', // 4 2 « Évènement contraire »,
	'302655b9-3be3-485c-9d68-0a5fcf49dad4', // 3 « Stabilisation des fréquences »,
	'abd1eeb7-24dd-4f51-bb29-0c85223cd553', // 4 « Contraire, réunion, intersection »,
	'b28ed4fa-8a9c-4aaa-986f-00da7fde2215', // 4 « Deux épreuves »,
	'bb4dc318-4dbc-4411-92f2-5c27a67763e0', // 4 « Fréquences et probabilités »,
	'cd2ffd9b-287b-4409-9384-9060b5ad3fe0', // 3 « Probabilité de A ou B, de A et B »,
	'e73b947f-b2c7-4003-97b3-32ec00ffdaf4' // 4 « Probabilité d'un évènement »
];

/** Chantier `series-3e-espace` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Couper un solide : la sphère et les sections » (3e) ; rien d'autre ne change */
const ESPACE_ERREURS_3: readonly string[] = [
	'0761124d-6ca7-47bd-bd16-eaa31d47025f', // 5 « Volume d'un cube ou d'un pavé droit »,
	'35002b15-46dc-4813-aa6e-d241762d1b69', // 4 « Volume d'un cône »,
	'47971d3d-cc14-4880-8b1b-09f80f703d2a', // 5 « Volume d'un cylindre : valeur exacte »,
	'6a770d04-b763-4887-95a9-336709a92fba', // 4 « Volume d'une pyramide »,
	'7bb95104-9256-4bdb-a481-bdd2aae66a67', // 3 « Sections de solides »,
	'87f79961-03c8-44af-98b5-438165d2f689', // 3 « Volume d'une boule »,
	'cd756e21-af71-4922-8106-8387658a45e1' // 3 « Grands cercles et diamètre d'une sphère »
];

/** Chantier `series-1gen-lineaire` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Ajouter la même quantité : la variation linéaire » (1re générale) ; rien d'autre ne change */
const SERIES_1GEN_LINEAIRE: readonly string[] = [
	'7703e625-8a3e-48bd-b4d3-245201766457', // 1_SPE « Calculer un terme »
	'7247dbb0-eeb4-49f0-9c54-4b6ce26f2db8', // 1_SPE « Calculer un terme d'une suite arithmétique »
	'337d31c3-5d6b-4bd0-b9da-f025ddb26145', // 1_SPE « Calculer un terme d'une suite arithmétique »
	'8ed02829-51de-40e2-af77-8fa47d01ea98', // 1_SPE « Calculer un terme d'une suite arithmétique »
	'a8b51d16-261f-4acd-a2c2-933d3ea9bab5', // 1_SPE « Calculer un terme d'une suite arithmétique »
	'74333045-1969-4a61-85d2-6627e2956f3b', // 1_SPE « Cours : formule du terme général d'une suite arithmétique »
	'45da9678-f16d-4168-9e19-aefcd4197edb', // 1_SPE « De l'énoncé à l'expression de la suite »
	'c23840b6-f01c-4d33-ac40-4c5f9c2b6eab', // 1_SPE « Déterminer la raison d'une suite arithmétique »
	'1315d326-1a4b-4abc-af93-f8ab9aeecc66', // 1_SPE « Déterminer la raison d'une suite arithmétique »
	'0af4bf32-b97e-493d-bea4-917b6bbdf6f2', // 1_SPE « Deviner le terme général à partir d'une liste des premiers termes »
	'98c3f740-1fae-440f-a5d1-142a85029a36', // 1_SPE « Évolution à accroissement constant »
	'8d4e5302-a133-441d-a618-69abb9cb4b63', // 1_SPE « Lire le premier terme et la raison sur un graphique »
	'e17ce5be-7beb-4773-b267-7910d6c8a86b', // 1_GEN « Lire sur la représentation graphique d'une fonction affine »
	'89594aa7-17b2-45cb-9991-0483d311796f', // 1_SPE « Motif : nombre d'éléments à une étape »
	'05edc72b-5253-454c-91d6-b001fa50e12c', // 1_SPE « Motif : relation explicite »
	'eb9517ed-85ed-4702-b8d0-e155f5a5d474', // 1_SPE « Seuil d'une suite arithmétique par le calcul »
	'bd27e002-ca19-444e-948b-f8ed4fc8bbb5', // 1_SPE « Suite arithmétique et fonction affine »
	'65e96f31-31fe-4c2b-b894-e689b998b849', // 1_SPE « Terme général d'une suite arithmétique »
	'373fc5b4-63af-409d-a1b9-1320ae9b3b75', // 1_SPE « Terme général d'une suite arithmétique »
	'103cf8d9-a014-44d0-a4a0-08d94749a60e' // 1_SPE « Valeur d'un placement à intérêts simples »
];

/** Chantier `series-1gen-ajustement` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre de statistiques à deux variables (1re générale) ; énoncé de `ffabe2ce` corrigé (écart V307 :
 *  `${Y}$` affichait « Y » au lieu de l'année) ; rien d'autre ne change */
const SERIES_1GEN_AJUSTEMENT: readonly string[] = [
	'2405ca31-d856-454d-9e1e-682ec371e088', // 1_TECHNO « Tableau croisé d'après des données brutes »
	'3fec6b41-b401-430b-b602-017bd51e5f10', // 1_GEN « Déterminer un ajustement affine »
	'62105594-17b0-4a0e-91e1-f5be360db13f', // 2 « Calculer une fréquence marginale »
	'89e928a4-e0bf-4ba7-a3b8-46ff8abae375', // 2 « Compléter un tableau croisé par les effectifs »
	'9852d62c-4109-4155-aa56-afef8c72d923', // 1_SPE « Angle d'un secteur d'un diagramme circulaire »
	'9bedbaf4-d5d1-4464-947d-19b8946452ab', // 1_GEN « Comparer deux groupes à l'aide de diagrammes »
	'b6ab5599-6995-4eea-9701-cde577c43541', // 2 « Compléter un tableau croisé avec une fréquence conditionnelle »
	'eb0dcd85-af63-442c-9bf4-3848b15891ea', // 2 « Lire un tableau croisé d'effectifs »
	'ed96107e-a0ba-49a2-afad-e5c75d5c4c3e', // 2 « Calculer une fréquence conditionnelle »
	'ffabe2ce-50b2-4e99-ac9f-f58f66cc004e' // T_COMP « Problème : extrapoler avec un ajustement affine »
];

/** Chantier `series-1gen-second-degre` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre « Trouver un sommet : les fonctions du second degré » (1re générale) ; rien d'autre ne change
 *  (cases des tableaux à compléter déclarées dans `blanks`, réponse lue dans le tableau) */
const SERIES_1GEN_SECOND_DEGRE: readonly string[] = [
	'0113c53d-ee4a-4da9-9327-537461ffdc85', // 1_SPE « Variations et extremum d'une fonction du second degré »
	'33dffa7a-8523-440e-99fe-304df3ced8b3', // 1_SPE « Signe d'une fonction lu sur sa courbe »
	'493adeb4-7eb9-4156-bd1b-79996f54c5e4', // 1_GEN « Coordonnées du sommet d'une parabole, par la symétrie »
	'5397c20f-7b3a-4d56-b441-644607e0138a', // 1_SPE « Dresser le tableau de signes d'une fonction lu sur sa courbe »
	'56b1803f-f707-49a9-a0b7-3e6b8220f2d7', // 1_SPE « Déterminer les coordonnées du sommet »
	'82e40d16-6069-4bea-b7e6-df3344d26bd3', // 1_GEN « Signe d'un polynôme du second degré sous forme factorisée »
	'9adefa88-5d73-4fea-b64e-538323a3f45f', // 1_TECHNO « Factoriser un polynôme du second degré connaissant ses racines »
	'aab8e41c-4539-4c90-9c1d-6ee41dc7a1cb', // 1_SPE « Polynôme s'annulant en deux réels donnés »
	'afe51ac4-8552-454e-b45e-46f0edbd9416', // 1_SPE « Signe d'un trinôme sous forme factorisée »
	'e539088a-1eee-4259-8e61-b0f6fa514eaf', // 1_GEN « Tableau de variation d'une fonction du second degré »
	'f81b8735-9b8f-41aa-ada0-08b7415a6076', // 1_GEN « Axe de symétrie d'une parabole, sans formule »
	'f95f05a0-4c66-409f-9ea3-0f9fcdd98759' // 1_GEN « Éléments caractéristiques de ax² + bx + c en résolvant f(x) = c »
];

/** Chantier `series-1gen-geometriques` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre « Évoluer au même taux : les suites géométriques » (1re générale) ; rien d'autre ne change */
const SERIES_1GEN_GEOMETRIQUES: readonly string[] = [
	'0b5c3db6-cb37-40fc-8247-12e3ace03a46', // 1_GEN « Déterminer la raison d'une suite géométrique à termes positifs »
	'1a82af47-4609-4627-b1fb-295afa41d32b', // 1_GEN « Problème de seuil d'une évolution exponentielle, sur un graphique »
	'27d77564-e109-4681-8a64-13a3ee1729cd', // 1_SPE « Valeur d'un placement à intérêts composés »
	'5394f049-d2f5-4b46-a7e9-6e0c964c77f6', // 1_SPE « Cours : formule du terme général d'une suite géométrique »
	'7314d829-b61a-4bf8-8a6a-0df9770bb60c', // 1_GEN « Problème de seuil d'une évolution exponentielle, par le calcul »
	'92120570-1a05-4caa-a0da-5e4d3e20e897', // 1_TECHNO « Rang à partir duquel une suite dépasse une autre »
	'aeb1389d-0805-4421-9b25-1fcb4e4f4670', // 1_SPE « Évolution en pourcentage et suite géométrique »
	'b6753dff-47c1-40c6-8001-aebdf1e436d0', // 1_SPE « Évolution à taux constant »
	'c4887e49-2337-4ac7-a2c9-369434868b65', // 1_GEN « Terme général d'une suite géométrique à termes positifs »
	'e0f3ac2f-3f35-44e6-ac10-4058e12b1481', // 1_GEN « Calculer un terme d'une suite géométrique (récurrence) »
	'e8f08a19-b417-4183-9cd3-fab7f3810211', // 1_GEN « Lire sur le nuage de points d'une suite géométrique »
	'f15045ec-2ecd-41b5-8196-077bf3d7b3a1' // 1_GEN « Calculer un terme d'une suite géométrique (forme explicite) »
];

/** Chantier `series-4e-relatifs` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Prévoir le signe : multiplier et diviser les relatifs » (4e) et de sa Préparation (5e) ;
 *  rien d'autre ne change */
const RELATIFS_ERREURS_4: readonly string[] = [
	'1d41e370-b662-4c43-89c5-519495d8fd2b', // 5 « Soustraire (cas général) »
	'2da974f7-133c-4ad3-9053-dc18a48e4afd', // 4 « Calculer un produit »
	'32469cec-a95f-4a47-9672-870707027eba', // 5 « Calculer une somme »
	'8c7942e4-b81a-4049-9e78-7e2f14d5b055', // 5 « Simplifier l'écriture »
	'92be516e-abb8-44a7-b628-f0db0fd3ce65', // 4 « Somme de deux opposés »
	'995bd551-58e8-4295-bd06-f2d377784a64', // 4 « Diviser »
	'b92b4b51-5ad2-45d9-bd32-a83547f7cc6c' // 5 « Additionner plusieurs nombres relatifs »
];

/** Chantier `series-4e-fractions` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Multiplier des fractions » (4e) ; rien d'autre ne change */
const FRACTIONS_ERREURS_4: readonly string[] = [
	'23b29a15-e08d-4c9c-bccf-97e589587578', // 4 « Compléter une multiplication à trou »
	'25b78a6f-7a6e-4067-a729-761351333b27', // 4 « Calculer un produit »
	'4bbe387a-6577-437f-8ae5-58619f22c115', // 4 « Calculer un produit »
	'4f4a5c94-b162-4250-bc7c-255f9951c365', // 4 « Simplifier une fraction »
	'63a06b04-a830-47e2-a588-ade704b930af', // 4 « Représenter une fraction d'une fraction »
	'70c52ae9-4bdf-45be-b1e5-6fbde1ede513', // 4 « Nombre rationnel »
	'90dca27a-fc58-4821-9648-9cdc406b263f', // 3 « Simplifier une fraction »
	'a635df43-313d-47f7-a445-2020867ed2e4', // 4 « Fraction d'une fraction »
	'b2af6f39-9f24-4491-95ba-7d25d53813fe', // 4 « Simplifier une fraction »
	'd14fe0cf-cbbf-4349-a32d-4fd30de05c7f', // 4 « Simplifier une fraction »
	'f4e3c18f-54ec-489a-8712-182c5ed53637', // 4 « Calculer un produit »
	'f705befd-9b37-45a9-8ee5-1f431e99b884' // 4 « Calculer un produit »
];

/** Chantier `series-4e-inverse` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Diviser par une fraction : l'inverse » (4e) ; rien d'autre ne change */
const INVERSE_ERREURS_4: readonly string[] = [
	'05818fa0-8135-4b5f-8a0c-df283c52b10f', // 4 « Problèmes avec des fractions »
	'2cefbf89-44a7-406b-83e2-e9d7f793c08e', // 4 « Calculer un quotient »
	'30a906e7-b128-437c-9cc8-55361a50db36', // 4 « Calculer un quotient »
	'3527eaae-8a99-47fe-b7a3-8746b1c940f8', // 4 « Calculer un quotient »
	'4115768c-ddd5-4ecd-9436-ae3228dd9eed', // 4 « Calculer l'inverse d'un nombre »
	'62eae788-7844-4b17-a9fa-9b938d566dc7', // 4 « L'inverse d'un nombre »
	'93998734-cf93-4db1-b437-ef073f8611de', // 3 « Problèmes avec des fractions »
	'9c8d35a9-bc07-48e6-b58e-5cf86a43b776', // 4 « Calculer un quotient »
	'a270c7aa-6760-443e-bc1f-647486c33565', // 4 « Enchaîner des calculs de fractions »
	'a395f569-1fa7-4d07-a85d-5c2a45edde3c' // 4 « Calculer un quotient »
];

/** Chantier `series-4e-puissances` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Puissances » (4e) ; rien d'autre ne change */
const PUISSANCES_ERREURS_4: readonly string[] = [
	'0fe6015f-ffa5-4cee-8bd4-9a57de401b84', // 4 « Problèmes avec des puissances »
	'27d0361f-e935-4443-b631-f69d523928ea', // 4 « Multiplier $2$ puissances d'un même nombre. »
	'2d8e7948-bec8-4520-8d3d-4d6ac6d3d34c', // 4 « Puissances de 10 »
	'2e9b26b0-a75f-4531-bb59-49fd2171b2ef', // 4 « Puissance d'un produit »
	'3fe98dd9-7545-4287-8301-7d87e8c1976f', // 4 « Traduire une puissance en produit »
	'9f660581-dcd2-470e-9ad1-6c7b5982ee1c', // 4 « Carré et opposé d'un carré »
	'ac0e5b62-b6bc-4a82-85c4-d1b25a9d4d69', // 4 « Écrire un nombre entier à l'aide d'une puissance de $10$ »
	'ae8ad17a-39ad-486b-aea5-6d1a61f2a885', // 4 « Écrire un nombre entier à l'aide d'une puissance de $10$ »
	'd9f2003b-d028-4bcb-b5ab-2fe93933c5b4', // 4 « Traduire un produit en puissance »
	'de2cd6a1-dd65-41d7-a9ed-92da94178572' // 4 « Multiplier $2$ puissances de $10$. »
];

/** Chantier `series-4e-programmes` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Programmes de calcul » (4e, Préparation de 5e comprise) ; rien d'autre ne change */
const PROGRAMMES_ERREURS_4: readonly string[] = [
	'15dd2a0f-2dc0-45af-974e-e58af07f468a', // 4 « Programme de calcul et lettre »
	'20cb9b55-7ce1-4872-87e9-f2f82904b41b', // 4 « Manipuler une variable »
	'2cc9db57-609f-4b07-9749-3ca403d9d2a3', // 5 « Écrire une formule reliant deux grandeurs »
	'5e4f9ecf-54c1-4096-8b01-e24ff6cfd496', // 5 « Tableau de valeurs à partir d'une formule »
	'bd2aa548-31ca-4cbc-9ae0-b38f93dbcedb', // 4 « Remonter un programme de calcul »
	'cb545bd7-befe-4bec-94f2-1fe37328b73b', // 4 « Produire une formule »
	'edcc194a-bf2a-45ea-a20f-dd1d06713cdc' // 4 « Appliquer un programme de calcul »
];

/** Chantier `series-4e-pythagore` : erreurs prévues ajoutées aux modèles publiés de 4e repris dans les séries
 *  du chapitre « Calculer une longueur dans un triangle rectangle : le théorème de Pythagore » ; rien d'autre
 *  ne change */
const PYTHAGORE_ERREURS_4: readonly string[] = [
	'207d451a-7aba-4824-8bf0-8c70a33a8ad0', // 4 « Encadrer une racine carrée »
	'22d947f4-1093-44d1-8d58-96a976520fb7', // 4 « Calculer une longueur avec Pythagore »
	'4df558f0-37b9-4093-a3e4-fdc45a05e847', // 4 « Carré et racine carrée »
	'8b6f9e98-fb32-4dcb-857b-241890890f95' // 4 « Instruction conditionnelle »
];

/** Chantier `series-4e-calcul-litteral` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre « Transformer une expression : développer et factoriser » ; rien d'autre ne change */
const CALCUL_LITTERAL_ERREURS_4: readonly string[] = [
	'050c8807-34ea-44fa-8bf0-a4f682d03b91', // 4 « Formule de l'aire d'un triangle »
	'11607586-7b7b-404f-8e62-91ddefa75efa', // 4 « Factoriser »
	'2120ce5f-57f3-45cb-bd76-dcf8f8b41e52', // 4 « Factoriser »
	'3abfcd7b-cd0a-4035-970a-609b3e447369', // 4 « Trouver le plus grand facteur commun »
	'43c4f21f-9ccd-45cf-94c3-7615285b3bce', // 4 « Démontrer avec le calcul littéral »
	'54107079-218f-48dd-8df4-3cb4d1f5a801', // 4 « Développer »
	'9a06de2e-ee18-42ef-bae2-7a99f5d51cf0', // 4 « Pairs et impairs »
	'd7f2568a-d8c5-44ef-9746-2a1c6e22e8f7', // 4 « Factoriser »
	'dac2e771-1de1-4379-82fd-0acb5af7d55c' // 4 « Factoriser »
];

/** Chantier `series-4e-statistiques` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre « Comparer des séries : moyenne, médiane, étendue » (4e) et sa Préparation (5e) ; rien d'autre
 *  ne change */
const STATISTIQUES_ERREURS_4: readonly string[] = [
	'087c7c9c-e359-4f9a-8ef8-7cf7b29c1730', // 5 « Calculer une moyenne non entière »
	'21ebfb57-d44b-4be7-878e-d159fefda924', // 5 « Calculer une fréquence »
	'410c104b-81cd-4a6b-8796-01a303d88f54', // 4 « Ajouter une valeur extrême »
	'7bb351d0-be4f-4b90-a70c-471560537518', // 4 « Problèmes avec les indicateurs »
	'c2497d96-498e-463a-82a0-611705a6e249', // 4 « Moyenne pondérée »
	'c73289f0-0dbc-44d4-b66b-f88afb4960d4', // 5 « Calculer une moyenne »
	'e4d9eb0f-a896-45f4-af15-12a737b2da5a' // 4 « Interpréter une étendue »
];

/** Chantier `series-4e-equations` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre « Équations » (4e) et sa Préparation (5e) ; rien d'autre ne change */
const EQUATIONS_ERREURS_4: readonly string[] = [
	'4466d293-33fd-4a47-b707-2e56297ed527', // 4 « Division »
	'53b5e68d-28ae-4bd8-9cb0-a4335ca689a7', // 4 « Multiplication »
	'5e2db3d1-9ba5-4e90-8f64-24a40b6b2caf', // 4 « Mettre en équation ax + b = cx + d »
	'6a60ed10-3090-4278-b39a-292a6601c5c6', // 4 « Multiplication »
	'8c173562-4cfe-4a98-9d03-ca33313ff4e2', // 4 « Équation linéaire du premier degré »
	'aca32223-37cb-4d05-8d4d-5fe27bb9b921', // 5 « Multiplication $a \times x=b$ »
	'b5fb27b0-dd83-4d19-bb23-fec0f51c82bb', // 5 « Addition »
	'd80e2e02-b4eb-4170-84f3-ce4fcbe94875', // 4 « Soustraction (2) $a-x=b$ »
	'dcf060e6-647c-40c7-b5e4-9bb680010bc6' // 4 « Équation linéaire du premier degré »
];

/** Chantier `series-4e-milieux` : erreurs prévues ajoutées aux modèles publiés de 4e repris dans les séries du
 *  chapitre « Démontrer avec les milieux : droite des milieux et cercle circonscrit » ; rien d'autre ne change */
/** Chantier `series-5e-equations` : erreurs prévues ajoutées aux modèles publiés de 5e repris dans les séries du
 *  chapitre « Trouver le nombre inconnu : les équations » ; rien d'autre ne change */
const EQUATIONS_ERREURS_5: readonly string[] = [
	'2c695c23-74d0-44e4-998c-a048ad7d231b', // 5 « Soustraction x − a = b »
	'60274461-d74e-4f9d-bde0-64059d17d7c7', // 5 « Soustraction x − a = b » (b négatif)
	'91d67722-87da-4afd-a5e8-bda65c28ed84', // 5 « Addition » (fractions)
	'8ad66c77-ecb1-44bb-86f6-321248445615', // 5 « Soustraction » (fractions)
	'1a6ff542-94c6-4f90-a4cc-e67f9af3cc59', // 5 « Division x ÷ a = b »
	'59ac62a2-3539-44f4-af7f-7c03cb4617f0' // 5 « Compléter une multiplication à trou »
];

/** Chantier `series-5e-fonctions` : erreurs prévues ajoutées aux modèles publiés de 5e repris dans les séries du
 *  chapitre « Relier deux grandeurs : la notion de fonction » ; consigne de 832df844 v0 corrigée (V355) */
const FONCTIONS_ERREURS_5: readonly string[] = [
	'ef117fcd-d836-4f38-a72b-f3d6ef81f8c2', // 5 « Produire un tableau de valeurs »
	'832df844-77ad-49d1-812b-2eb4fea55f62', // 5 « Interpréter un graphique cartésien »
	'b9e88a6e-40ea-43fa-b763-ad0c12c16d5f' // 5 « Entrées et sorties d'un programme »
];

const VOLUMES_ERREURS_5: readonly string[] = [
	'0761124d-6ca7-47bd-bd16-eaa31d47025f', // 5 « Volume d'un cube ou d'un pavé droit »
	'b79d4cb7-d138-4be0-86e5-57131c8e265d', // 5 « Convertir dans une autre unité »
	'355bd41a-1589-4c25-be09-5f062bada81a', // 5 « Convertir dans une autre unité »
	'9dea9199-078b-4458-8ef5-2f160174d5e1', // 5 « Volume d'un prisme droit »
	'8db109a5-ea7a-41e6-9a6d-62caed1160de', // 5 « Aire d'un disque : valeur exacte »
	'28d7ad74-09ae-4e39-a4da-1a2ab2261af6', // 5 « Aire d'un disque avec π ≈ 3,14 »
	'55b26d32-b3dd-40cc-b294-a63938cc5325' // 5 « Volume d'un cylindre avec π ≈ 3,14 »
];

const MILIEUX_ERREURS_4: readonly string[] = [
	'75713f0c-f3d9-4c89-af22-9d6f3a4f5ee0', // 4 « Triangle inscrit dans un demi-cercle »
	'bdcc75c5-697a-44ae-824a-41ed7dd8ba81', // 4 « Droite des milieux »
	'f7d802ae-0dfa-4bd9-ad31-44bfd9f68254' // 4 « Centre du cercle circonscrit »
];

/** Chantier `series-4e-ratios` : erreurs prévues ajoutées aux modèles publiés de 4e repris dans les séries du
 *  chapitre « Comparer par un rapport : ratios et grandeurs quotients » ; rien d'autre ne change */
const RATIOS_ERREURS_4: readonly string[] = [
	'6b44d220-2485-4d2c-aa35-70e74abec66e', // 4 « Calculer une vitesse moyenne »
	'1dd4d0ea-26d6-40a8-b804-e4dbf412c710', // 4 « Convertir des vitesses »
	'342cff76-193d-4610-be08-e99faca5e9e3', // 4 « Comparer avec un rapport »
	'21c79ea0-cb67-445b-b515-a698de63425e', // 4 « Égalités de rapports »
	'0c5f6039-2a38-4418-b08b-3c890a784f90' // 4 « Partage proportionnel »
];

/** Chantier `series-4e-pourcentages` : erreurs prévues ajoutées au modèle publié de 4e repris dans les séries du
 *  chapitre « Faire évoluer une quantité : les pourcentages » ; rien d'autre ne change */
const POURCENTAGES_ERREURS_4: readonly string[] = [
	'4f599434-9927-4420-bf62-f8047ca65bec' // 4 « Calculer avec des pourcentages »
];

/** Chantier `series-4e-probabilites` : erreurs prévues ajoutées aux modèles publiés de 4e repris dans les séries du
 *  chapitre « Calculer ses chances : les probabilités » ; rien d'autre ne change */
const PROBABILITES_ERREURS_4: readonly string[] = [
	'4d716358-ccc6-42c1-a862-f738aa134357', // 4 « Décrire une expérience aléatoire »
	'abd1eeb7-24dd-4f51-bb29-0c85223cd553' // 4 « Contraire, réunion, intersection »
];

/** Chantier `series-4e-espace` : erreurs prévues ajoutées aux modèles publiés de 4e repris dans les séries du
 *  chapitre « Construire en pointe : pyramides et cônes » ; rien d'autre ne change */
const ESPACE_ERREURS_4: readonly string[] = [
	'0ea43bcd-661b-41f9-a034-81a5f3ebe90d', // 4 « Reconnaître une pyramide, un cône »
	'235df57a-25f4-4701-b787-8ced5e050d81', // 4 « Passer d'une représentation à l'autre »
	'6a770d04-b763-4887-95a9-336709a92fba', // 4 « Volume d'une pyramide »
	'35002b15-46dc-4813-aa6e-d241762d1b69' // 4 « Volume d'un cône »
];

/** Chantier `series-1gen-independance` : erreurs prévues ajoutées aux modèles publiés repris dans les séries
 *  du chapitre « Répéter une expérience : l'indépendance » (1re générale) ; rien d'autre ne change */
const SERIES_1GEN_INDEPENDANCE: readonly string[] = [
	'22332630-20c6-4f63-9929-5c455c62a62d', // 1_SPE « Probabilité lue sur le tableau »
	'2f4f4ae0-9bfc-43ae-84d3-e2f2c941af46', // 1_SPE « Probabilité lue sur l'arbre »
	'36010981-8f6b-4b95-bc86-4fcbf87be4ac', // 1_SPE « Probabilité d'une réunion d'événements indépendants »
	'4bd92a32-9a02-4420-a5e0-3975562135dc', // 1_SPE « Marche aléatoire sur une droite graduée »
	'82e6baff-f309-47a6-be10-c43acb9a92e0', // 1_SPE « Compléter le tableau de deux épreuves »
	'fe6f5606-df06-43c5-882f-afbe0430be0a' // 1_SPE « Compléter l'arbre de deux épreuves »
];

/** Chantier `series-1gen-exponentielles` : erreurs prévues ajoutées aux modèles publiés repris dans les
 *  séries du chapitre « Fonctions exponentielles » (1re générale) ; rien d'autre ne change */
const SERIES_1GEN_EXPONENTIELLES: readonly string[] = [
	'1a82af47-4609-4627-b1fb-295afa41d32b', // 1_GEN « Problème de seuil d'une évolution exponentielle, sur un graphique »
	'3a8ef5f7-402f-48a3-9ddc-aca94723bf56', // 1_GEN « Puissance d'exposant 1/n »
	'4de7638a-64c5-4e4e-9809-6a222bb903bb', // 1_GEN « Modéliser une évolution par une fonction exponentielle »
	'60971c9a-82e7-4ed5-a18a-7520b40c38b2', // 1_GEN,T_TECHNO « Écrire sous la forme d'une seule puissance (exposants réels positifs) »
	'a439df84-9d32-4138-bbc1-cf846616e0ca', // 1_GEN,T_TECHNO « Taux d'évolution moyen de plusieurs évolutions successives »
	'e4e65a69-2710-45d1-9592-1edd100d9067', // 1_GEN,T_TECHNO « Calculer une valeur de a^x (exposant non entier) »
	'f84e23a3-36c0-4cb0-801f-3807134f307d', // 1_GEN,T_TECHNO « Calculer un taux d'évolution moyen »
	'fc27769e-ad53-4b35-8b97-b0d86acef03a' // 1_GEN « Lire sur la courbe d'une fonction exponentielle »
];

/** Chantier `series-5e-priorites` : erreurs prévues ajoutées aux modèles publiés repris dans les séries du
 *  chapitre « Les priorités opératoires » (5e ; 78feafed est de 4e) ; rien d'autre ne change */
const PRIORITES_ERREURS_5: readonly string[] = [
	'053391dc-f050-4e0a-afe0-9e5f8071035e', // 5 « Utiliser la distributivité »
	'091c2784-a53e-4535-9a26-f5fdb9703ab9', // 5 « Traduire un programme de calcul »
	'2250fe9f-4b62-4492-9cf2-1e16e66a710d', // 5 « Calculer une expression sans parenthèses »
	'2de1b93d-925e-40f7-a074-f8d7de584d04', // 5 « Factoriser »
	'49e31496-47be-4f0c-b462-3b65a8f26f42', // 5 « Calculer un quotient »
	'5007877e-3abe-4cbf-ba69-0d48e78b31b3', // 5 « Enchaîner des opérations »
	'55615796-d445-4f2d-8cdf-aec271a303f1', // 5 « Prévoir la valeur d'une expression »
	'78feafed-650f-44e0-a2c3-1e677809722b', // 4 « Traduire une phrase en expression mathématique »
	'7d004582-6216-4a5b-845a-ebb96c424fc9', // 5 « Calculer une expression sans parenthèses »
	'8e571049-5485-4812-bdbd-3ae0b2b0942b', // 5 « Enchaîner des opérations »
	'98c41bde-bb56-4569-88ec-76f09f21e783', // 5 « Utiliser la distributivité »
	'9c7978da-6bf9-4ff6-b117-f26733bda9f0', // 5 « Calculer un quotient »
	'a869c2c1-cd5a-432a-927c-565495c3c872', // 5 « Utiliser la distributivité »
	'c241cf63-6aac-48dd-8ff7-73fb82212d6b', // 5 « Problèmes à deux opérations »
	'c7fc49c4-1778-415a-b036-42180236ff48', // 5 « Traduire une succession d'opérations »
	'd9811133-1a11-4fc8-86f7-cc391654a463', // 5 « Traduire un problème en une seule expression »
	'e5cf940b-0b97-41ba-8667-839c44c3e029' // 5 « Calculer une expression sans parenthèses »
];

const RELATIFS_ERREURS_5: readonly string[] = [
	'0f182533-6669-43f5-b5d8-3ce9955e9dee', // 5 « Trouver l'opposé d'un nombre »
	'2f1302fe-9caf-42b8-823d-a33dcd9c7681', // 5 « Lire l'abscisse d'un point sur une droite graduée »
	'3b9d3ec2-502e-4443-b03d-6a098a97dd41', // 5 « Donner la valeur absolue d'un nombre »
	'756bdbb7-edaa-4263-bd19-493620183371', // 5 « Nombre négatif défini par une soustraction »
	'a5418354-54b4-4063-95f5-a63cc91ea21c', // 5 « Lire une abscisse décimale relative »
	'c52836ad-e754-4523-9a3e-04cb5822aefd', // 5 « Traduire une situation par un nombre relatif »
	'd4f38d30-3575-472f-827c-cc2d8ad6c651', // 5 « Lire les coordonnées d'un point »
	'f7f22023-19cd-4745-aa96-8a3c930cde0f' // 5 « Une soustraction enfin possible »
];

const RELATIFS_CALCULS_ERREURS_5: readonly string[] = [
	'0b491d0e-3063-426f-91aa-847b71fa9057', // 5 « Calculer un écart »
	'1b866448-717d-44a8-8a6e-648c4ec55a48', // 5 « Transformer une soustraction en addition »
	'26cfe6ef-55b4-4284-a431-495e0f18cf30', // 5 « Enlever un nombre positif à un nombre positif en dépassant $0$ »
	'31144f5f-04e1-40d3-8972-871527d5669c', // 5 « Ajouter deux nombres négatifs »
	'347eb0d0-4607-4fdb-8f0f-2ecc42ff40b8', // 5 « Calculer une somme ou une différence »
	'3c0464a3-4904-4e0d-b1a8-60e50e3e1f82', // 5 « Ajouter un nombre positif à un nombre négatif en dépassant $0$ »
	'469f1c9d-9f38-43e7-8464-ab4af7dfb682', // 5 « Variation de température ou d'altitude »
	'5b53b1be-f9e7-4fc1-bbeb-be84e180a4fd', // 5 « Calculer une somme ou une différence »
	'6661b9ae-ece2-4d5c-8bcf-91f6825cf56f', // CM2 « Compléter une addition à trou »
	'abc5d417-7638-4048-b710-0394c4ccc42c', // 5 « Calculer une somme algébrique »
	'b896b6ce-9cf0-430a-87ef-b242204cbc3b', // 5 « Ajouter $2$ nombres opposés »
	'd5d1f676-561b-4cc1-acf6-8e0de532089b' // 5 « Additionner plusieurs nombres relatifs »
];

const SYMETRIE_ERREURS_5: readonly string[] = [
	'a69eb7f7-599b-4962-9751-5be7b8cd850d', // 5 « Angles et droites parallèles »
	'b05fcd29-73ce-4b7f-8223-109ce7fd48a2', // 5 « Propriétés de la symétrie centrale »
	'ddf4a07c-1a2b-43a9-9a31-83e797e0efbd' // 5 « Les angles de l'équerre »
];

/** Lot d'écarts `ecarts-modeles-contenu` : contenu de modèles publiés corrigé en place ; V297 (`\textcolor`
 *  hors `$` dans la correction des variations 2 et 3 de `ec2ccb2b`), C70 (case `<…>` non reconnue dans le
 *  bloc scratch de `ee0bb30c`, remplacée par la case vide `<>`), V293 (`496f958d` : forme `(…)eˣ` exigée
 *  par un motif, −(3x−1)eˣ n'est plus juste ; trois erreurs prévues par variation) ; rien d'autre ne change */
const ECARTS_MODELES_CONTENU: readonly string[] = [
	'496f958d-4733-45a2-be3c-243dc9f7dd66', // 1_SPE « Dériver un produit de fonction affine et d'exponentielle » (V293)
	'ec2ccb2b-2b2e-49f2-b1b6-fbca9f6f4e77', // 1_SPE « Cours : comparer la dispersion de deux lois » (V297)
	'ee0bb30c-5d44-4edb-9c64-6244751b0976' // 3 « Balayage : la condition d'arrêt de la boucle » (C70)
];

const TRIANGLES_ERREURS_5: readonly string[] = [
	'6bf0a792-4b71-4117-af9d-1fcbce1ca65c', // 5 « Le troisième angle d'un triangle »
	'0b7c4059-9ab3-48f0-86a8-1731ac53965b', // 5 « Cercle circonscrit d'un triangle particulier »
	'd8991c01-e90b-482e-8daf-3b19cd623248', // 5 « Hauteurs et médianes des triangles particuliers »
	'4a1e0767-7d1a-416c-aff4-9818165924e3', // 5 « Trouver la base d'un triangle quelconque. »
	'91c0f9a0-3c4d-4ee1-86be-aed4b02b38fa', // 5 « Trouver la hauteur d'un triangle quelconque. »
	'd006d936-c7a9-431f-819e-2f06da722c0e' // 5 « Trouver le deuxième côté de l'angle droit. »
];

/** Chantier `series-5e-fractions` : erreurs prévues ajoutées aux modèles publiés de 5e repris dans les séries
 *  du chapitre « Ajouter des parts différentes : les fractions » ; rien d'autre ne change */
const FRACTIONS_ERREURS_5: readonly string[] = [
	'71ee6212-6739-4b1c-adf9-358cfda13cea', // 5 « Additionner des fractions » (dénominateurs multiples)
	'e100ea6c-c52e-4f35-aec5-df72768d2041', // 5 « Soustraire des fractions » (dénominateurs multiples)
	'176e619d-52e2-45d5-8a9d-6b015f7a865e', // 5 « Additionner ou soustraire » (fraction et entier)
	'79a9aaa1-5b7a-44fd-b97d-fdfedfc62ffd' // 5 « Additionner ou soustraire » (simplifier d'abord)
];

/** Chantier `series-5e-statistiques` : erreurs prévues ajoutées aux 11 modèles publiés de 5e repris dans les
 *  séries du chapitre de statistiques et probabilités (5e) ; rien d'autre ne change */
const STATISTIQUES_ERREURS_5: readonly string[] = [
	'06c07f43-dff7-40ba-ae44-2c414e76c8c9', // 5 « Lire un graphique »
	'0d7dca16-40f1-4718-8e94-af13433dcf4f', // 5 « Expérience aléatoire, issue, évènement »
	'21ebfb57-d44b-4be7-878e-d159fefda924', // 5 « Calculer une fréquence »
	'273050b8-866b-45e4-8e78-25d39f585588', // 5 « Compter des effectifs »
	'446c1b41-3c6c-4371-a955-817094e16e38', // 5 « Interpréter un tableau »
	'593cb70b-4e39-4a9a-a971-35cc010f5f14', // 5 « Lire un diagramme circulaire »
	'5d0dc0e5-2de4-4528-abd3-a6627f076af1', // 5 « Probabilité : issues équiprobables »
	'c5aa0dd9-10e2-4d9d-93b7-1479c4308be6', // 5 « Lire un tableau »
	'd85ade81-efb4-40ec-92f3-4d55f96fb9d1', // 5 « Ranger des données dans un tableau »
	'eeba38c7-b5f2-47d5-a3ff-8d6f4bc19221', // 5 « Lire un diagramme en barres »
	'f4f0d076-e95e-4662-b0a4-d04b0b5416c9' // 5 « Probabilité en décimal ou en pourcentage »
];

const PROPORTIONNALITE_ERREURS_5: readonly string[] = [
	'950cfa36-7eb8-44ba-9912-21c5e42d3bd9', // 5 « Calculer 1 % d'une quantité »
	'ade95ae4-5374-4bb3-b31b-02b61e3c1ccc', // 5 « Exprimer une proportion en pourcentage »
	'8a3191ce-0c5a-488e-ad3f-d59d97cd6245' // 5 « Déterminer le coefficient de proportionnalité » (valeur entière)
];

const PARALLELOGRAMMES_ERREURS_5: readonly string[] = [
	'95bea43b-c956-47f0-b66b-31c93a79fde6', // 5 « Côtés opposés et diagonales d'un parallélogramme »
	'bd4bc904-6299-4c72-9a1f-08c839bdde0a', // 5 « Rectangle, losange, carré : propriétés »
	'810fd3be-3d56-4638-bd8f-7e29c90deabd', // 5 « Calcul de l'aire d'un parallélogramme. »
	'5fb2d24b-a4d7-4513-a706-1077ace12e48', // 5 « Trouver la base d'un parallélogramme. »
	'1de71a20-4bd4-4cb2-a0d3-369bef2e2afd', // 5 « Trouver la hauteur d'un parallélogramme. »
	'f628c809-526e-4a24-bbb2-2f1c28a3b5fc' // 5 « Problèmes de conversions d'aires »
];

const PUISSANCES_ERREURS_5: readonly string[] = [
	'7b08589b-c870-4632-9f36-50d6c441b15b', // 5 « Le cube de 10 »
	'5edc1514-51d0-4905-8982-2205086e9ae8', // 5 « Trouver un nombre positif de carré donné »
	'9d9b2301-700d-4613-bba3-5c62017fb193' // 5 « Calculer avec des carrés et des cubes »
];

const CALCUL_LITTERAL_ERREURS_5: readonly string[] = [
	'9815bed5-0680-42da-8e41-5840cfae89f8', // 5 « Écrire une formule »
	'61ffb696-de5f-4c8f-a09d-7298682b5a0c', // 5 « Écrire une formule de périmètre ou d'aire »
	'd0e52256-07bd-40b5-bfbf-4f768c232ef8', // 5 « Calculer en substituant une valeur »
	'6f196b0c-bb7f-47b0-a842-de67922c3566', // 5 « Calculer en substituant les variables »
	'027d1e21-9904-4684-99a9-7f118be80df9', // 5 « Calculer une expression avec un carré ou un cube » (entiers)
	'e1f18ff5-bf48-4354-a1e5-c8ed17acd925', // 5 « Calculer une expression avec un carré ou un cube » (décimaux)
	'9356e80e-54a5-4a3d-b581-77d4f5c4dd4c', // 5 « Réduire une somme »
	'378f7535-ea7f-44ef-98ea-bb7d9c3c105f', // 5 « Réduire une somme »
	'8af22815-8c2a-4413-bad8-168028fcb30a', // 5 « Réduire une expression »
	'ac5d0413-2eee-4bed-998b-d540701667a0', // 5 « Réduire une somme »
	'08a3f943-6c02-448b-b157-32b19c568e76', // 5 « Réduire un produit »
	'7410800b-83d3-40a3-8a2d-dc4b16a4679d', // 5 « Simplifier à l'aide d'un carré ou d'un cube »
	'd4679e2d-e8dc-4577-b7c4-1ef739189f8e', // 5 « Développer »
	'2f556139-902b-4d03-853b-ad07d8fafc61', // 5 « Développer avec un facteur décimal »
	'e66089e0-b7bd-49fe-a968-9a8df3d325fd', // 5 « Trouver un facteur commun »
	'9231b54b-4e3d-4eef-9382-f27f18544c66', // 5 « Factoriser »
	'1e68327e-c5eb-47ba-88b0-c3af2e9525ba' // 5 « Factoriser ax + bx »
];

/** Lot d'écarts `ecarts-modeles-pool` (V430) : les mots à taper, jamais montrés à l'élève, deviennent deux
 *  cases choix (sens de variation, nature de l'extremum) ; les cases nombres et le corrigé ne changent pas */
const ECARTS_MODELES_POOL: readonly string[] = [
	'0113c53d-ee4a-4da9-9327-537461ffdc85' // 1_SPE « Variations et extremum d'une fonction du second degré »
];

/** Chantier `mots-proposes` : la devinette « Qui suis-je ? » (5e variation) reçoit des mots proposés
 *  pendant la frappe (`pool`) ; rien d'autre ne change. ⚠️ Après la mise en prod de l'outil */
const MOTS_PROPOSES: readonly string[] = [
	'b80d1619-1738-4a0e-ba1a-4d13fc9f2507' // CM1, CM2 « Nommer un solide, prisme droit compris »
];

const LOTS: Record<string, Lot> = {
	'second-degre': { dossier: 'scripts/questions/second-degre-existants', cibles: SECOND_DEGRE },
	suites: { dossier: 'scripts/questions/suites-existants', cibles: SUITES },
	derivation: { dossier: 'scripts/questions/derivation-existants', cibles: DERIVATION },
	'textcolor-2de': { dossier: 'scripts/questions/2de-textcolor-existants', cibles: TEXTCOLOR_2DE },
	'niveaux-2de-probabilites': {
		dossier: 'scripts/questions/2de-niveaux-probabilites-existants',
		cibles: NIVEAUX_2DE_PROBABILITES
	},
	'textcolor-hors-2de': {
		dossier: 'scripts/questions/textcolor-hors-2de-existants',
		cibles: TEXTCOLOR_HORS_2DE
	},
	'tracer-droites-2de': {
		dossier: 'scripts/questions/2de-tracer-droites-existants',
		cibles: TRACER_DROITES_2DE
	},
	'tableau-signes-2de': {
		dossier: 'scripts/questions/2de-tableau-signes-existants',
		cibles: TABLEAU_SIGNES_2DE
	},
	'valeur-absolue-droite-2de': {
		dossier: 'scripts/questions/2de-valeur-absolue-droite-existants',
		cibles: VALEUR_ABSOLUE_DROITE_2DE
	},
	'resoudre-graphique-droite-3': {
		dossier: 'scripts/questions/3-resoudre-graphique-existants',
		cibles: RESOUDRE_GRAPHIQUE_DROITE_3
	},
	'somme-vecteurs-2de': {
		dossier: 'scripts/questions/2de-somme-vecteurs-existants',
		cibles: SOMME_VECTEURS_2DE
	},
	'triangle-cm-6': { dossier: 'scripts/questions/6-triangle-existants', cibles: TRIANGLE_CM_6 },
	'blockly-6-210': { dossier: 'scripts/questions/6-blockly-existants', cibles: BLOCKLY_6_210 },
	'blockly-5-106': { dossier: 'scripts/questions/5-blockly-existants', cibles: BLOCKLY_5_106 },
	'variable-e': { dossier: 'scripts/questions/variable-e-existants', cibles: VARIABLE_E },
	'totaux-ce': { dossier: 'scripts/questions/ce-totaux-existants', cibles: TOTAUX_CE },
	'horloges-ce-zeros': {
		dossier: 'scripts/questions/ce-horloges-zeros',
		cibles: HORLOGES_CE_ZEROS
	},
	'motifs-allumettes': {
		dossier: 'scripts/questions/motifs-allumettes',
		cibles: MOTIFS_ALLUMETTES
	},
	'cp-demi-droite': { dossier: 'scripts/questions/cp-demi-droite', cibles: CP_DEMI_DROITE },
	'factoriser-impossible-1spe': {
		dossier: 'scripts/questions/1spe-factoriser-impossible',
		cibles: FACTORISER_IMPOSSIBLE_1SPE
	},
	'quotient-simplifie-1spe': {
		dossier: 'scripts/questions/1spe-quotient-simplifie-existants',
		cibles: QUOTIENT_SIMPLIFIE_1SPE
	},
	'decimaux-erreurs-6': {
		dossier: 'scripts/questions/6e-series-decimaux-erreurs',
		cibles: DECIMAUX_ERREURS_6
	},
	'operations-erreurs-6': {
		dossier: 'scripts/questions/6e-series-operations-erreurs',
		cibles: OPERATIONS_ERREURS_6
	},
	'cercle-erreurs-6': {
		dossier: 'scripts/questions/6e-series-cercle-erreurs',
		cibles: CERCLE_ERREURS_6
	},
	'division-erreurs-6': {
		dossier: 'scripts/questions/6e-series-division-erreurs',
		cibles: DIVISION_ERREURS_6
	},
	'fractions-erreurs-6': {
		dossier: 'scripts/questions/6e-series-fractions-erreurs',
		cibles: FRACTIONS_ERREURS_6
	},
	'symetrie-erreurs-6': {
		dossier: 'scripts/questions/6e-series-symetrie-erreurs',
		cibles: SYMETRIE_ERREURS_6
	},
	'perimetres-aires-erreurs-6': {
		dossier: 'scripts/questions/6e-series-perimetres-aires-erreurs',
		cibles: PERIMETRES_AIRES_ERREURS_6
	},
	'angles-erreurs-6': {
		dossier: 'scripts/questions/6e-series-angles-erreurs',
		cibles: ANGLES_ERREURS_6
	},
	'proportionnalite-erreurs-6': {
		dossier: 'scripts/questions/6e-series-proportionnalite-erreurs',
		cibles: PROPORTIONNALITE_ERREURS_6
	},
	'pourcentages-erreurs-6': {
		dossier: 'scripts/questions/6e-series-pourcentages-erreurs',
		cibles: POURCENTAGES_ERREURS_6
	},
	'equa-diff-erreurs-tcomp': {
		dossier: 'scripts/questions/tcomp-series-equa-diff-erreurs',
		cibles: EQUA_DIFF_ERREURS_TCOMP
	},
	'integration-erreurs-tcomp': {
		dossier: 'scripts/questions/tcomp-series-integration-erreurs',
		cibles: INTEGRATION_ERREURS_TCOMP
	},
	'densite-erreurs-tcomp': {
		dossier: 'scripts/questions/tcomp-series-densite-erreurs',
		cibles: DENSITE_ERREURS_TCOMP
	},
	'series-2de-arithmetique': {
		dossier: 'scripts/questions/2-series-arithmetique-publies',
		cibles: SERIES_2DE_ARITHMETIQUE
	},
	'series-2de-calcul': {
		dossier: 'scripts/questions/2-series-calcul-publies',
		cibles: SERIES_2DE_CALCUL
	},
	'binomiale-erreurs-tcomp': {
		dossier: 'scripts/questions/tcomp-series-binomiale-erreurs',
		cibles: BINOMIALE_ERREURS_TCOMP
	},
	'geometrie-reperee-erreurs-1spe': {
		dossier: 'scripts/questions/1spe-series-geometrie-reperee-erreurs',
		cibles: GEOMETRIE_REPEREE_ERREURS_1SPE
	},
	'calcul-litteral-erreurs-3': {
		dossier: 'scripts/questions/3-series-calcul-litteral-publies',
		cibles: CALCUL_LITTERAL_ERREURS_3
	},
	'fonctions-erreurs-3': {
		dossier: 'scripts/questions/3-series-fonctions-publies',
		cibles: FONCTIONS_ERREURS_3
	},
	'fonctions-affines-erreurs-3': {
		dossier: 'scripts/questions/3-series-fonctions-affines-publies',
		cibles: FONCTIONS_AFFINES_ERREURS_3
	},
	'fonctions-lineaires-erreurs-3': {
		dossier: 'scripts/questions/3-series-fonctions-lineaires-publies',
		cibles: FONCTIONS_LINEAIRES_ERREURS_3
	},
	'equations-erreurs-3': {
		dossier: 'scripts/questions/3-series-equations-publies',
		cibles: EQUATIONS_ERREURS_3
	},
	'vecteurs-erreurs-3': {
		dossier: 'scripts/questions/3-series-vecteurs-publies',
		cibles: VECTEURS_ERREURS_3
	},
	'statistiques-erreurs-3': {
		dossier: 'scripts/questions/3-series-statistiques-publies',
		cibles: STATISTIQUES_ERREURS_3
	},
	'convexite-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-convexite-erreurs',
		cibles: CONVEXITE_ERREURS_TSPE
	},
	'logarithme-erreurs-tcomp': {
		dossier: 'scripts/questions/tcomp-series-logarithme-erreurs',
		cibles: LOGARITHME_ERREURS_TCOMP
	},
	'logarithme-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-logarithme-erreurs',
		cibles: LOGARITHME_ERREURS_TSPE
	},
	'produit-scalaire-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-produit-scalaire-erreurs',
		cibles: PRODUIT_SCALAIRE_ERREURS_TSPE
	},
	'equations-espace-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-equations-espace-erreurs',
		cibles: EQUATIONS_ESPACE_ERREURS_TSPE
	},
	'trigo-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-trigo-erreurs',
		cibles: TRIGO_ERREURS_TSPE
	},
	'equa-diff-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-equa-diff-erreurs',
		cibles: EQUA_DIFF_ERREURS_TSPE
	},
	'grands-nombres-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-grands-nombres-erreurs',
		cibles: GRANDS_NOMBRES_ERREURS_TSPE
	},
	'integrales-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-integrales-erreurs',
		cibles: INTEGRALES_ERREURS_TSPE
	},
	'binomiale-erreurs-tspe': {
		dossier: 'scripts/questions/tspe-series-binomiale-erreurs',
		cibles: BINOMIALE_ERREURS_TSPE
	},
	'series-2de-information': {
		dossier: 'scripts/questions/2-series-information-publies',
		cibles: SERIES_2DE_INFORMATION
	},
	'series-2de-vecteurs': {
		dossier: 'scripts/questions/2-series-vecteurs-publies',
		cibles: SERIES_2DE_VECTEURS
	},
	'series-2de-equations': {
		dossier: 'scripts/questions/2-series-equations-publies',
		cibles: SERIES_2DE_EQUATIONS
	},
	'series-2de-variations': {
		dossier: 'scripts/questions/2-series-variations-publies',
		cibles: SERIES_2DE_VARIATIONS
	},
	'series-2de-statistiques': {
		dossier: 'scripts/questions/2-series-statistiques-publies',
		cibles: SERIES_2DE_STATISTIQUES
	},
	'series-2de-reference': {
		dossier: 'scripts/questions/2-series-reference-publies',
		cibles: SERIES_2DE_REFERENCE
	},
	'ajustement-erreurs-tcomp': {
		dossier: 'scripts/questions/tcomp-series-ajustement-erreurs',
		cibles: AJUSTEMENT_ERREURS_TCOMP
	},
	'algebre-erreurs-6': {
		dossier: 'scripts/questions/6e-series-algebre-erreurs',
		cibles: ALGEBRE_ERREURS_6
	},
	'series-2de-droites': {
		dossier: 'scripts/questions/2-series-droites-publies',
		cibles: SERIES_2DE_DROITES
	},
	'series-2de-signe': {
		dossier: 'scripts/questions/2-series-signe-publies',
		cibles: SERIES_2DE_SIGNE
	},
	'triangles-erreurs-6': {
		dossier: 'scripts/questions/6e-series-triangles-erreurs',
		cibles: TRIANGLES_ERREURS_6
	},
	'series-1gen-lineaire': {
		dossier: 'scripts/questions/1gen-series-lineaire-publies',
		cibles: SERIES_1GEN_LINEAIRE
	},
	'trigonometrie-erreurs-3': {
		dossier: 'scripts/questions/3-series-trigonometrie-publies',
		cibles: TRIGONOMETRIE_ERREURS_3
	},
	'durees-erreurs-6': {
		dossier: 'scripts/questions/6e-series-durees-erreurs',
		cibles: DUREES_ERREURS_6
	},
	'series-1gen-ajustement': {
		dossier: 'scripts/questions/1gen-series-ajustement-publies',
		cibles: SERIES_1GEN_AJUSTEMENT
	},
	'series-1gen-second-degre': {
		dossier: 'scripts/questions/1gen-series-second-degre-erreurs',
		cibles: SERIES_1GEN_SECOND_DEGRE
	},
	'series-1gen-geometriques': {
		dossier: 'scripts/questions/1gen-series-geometriques-erreurs',
		cibles: SERIES_1GEN_GEOMETRIQUES
	},
	'series-1gen-independance': {
		dossier: 'scripts/questions/1gen-series-independance-erreurs',
		cibles: SERIES_1GEN_INDEPENDANCE
	},
	'series-1gen-exponentielles': {
		dossier: 'scripts/questions/1gen-series-exponentielles-erreurs',
		cibles: SERIES_1GEN_EXPONENTIELLES
	},
	'relatifs-erreurs-4': {
		dossier: 'scripts/questions/4e-series-relatifs-erreurs',
		cibles: RELATIFS_ERREURS_4
	},
	'fractions-erreurs-4': {
		dossier: 'scripts/questions/4e-series-fractions-erreurs',
		cibles: FRACTIONS_ERREURS_4
	},
	'inverse-erreurs-4': {
		dossier: 'scripts/questions/4e-series-inverse-erreurs',
		cibles: INVERSE_ERREURS_4
	},
	'puissances-erreurs-4': {
		dossier: 'scripts/questions/4e-series-puissances-erreurs',
		cibles: PUISSANCES_ERREURS_4
	},
	'programmes-erreurs-4': {
		dossier: 'scripts/questions/4e-series-programmes-erreurs',
		cibles: PROGRAMMES_ERREURS_4
	},
	'pythagore-erreurs-4': {
		dossier: 'scripts/questions/4e-series-pythagore-erreurs',
		cibles: PYTHAGORE_ERREURS_4
	},
	'calcul-litteral-erreurs-4': {
		dossier: 'scripts/questions/4e-series-calcul-litteral-erreurs',
		cibles: CALCUL_LITTERAL_ERREURS_4
	},
	'statistiques-erreurs-4': {
		dossier: 'scripts/questions/4-series-statistiques-erreurs',
		cibles: STATISTIQUES_ERREURS_4
	},
	'equations-erreurs-4': {
		dossier: 'scripts/questions/4-series-equations-erreurs',
		cibles: EQUATIONS_ERREURS_4
	},
	'milieux-erreurs-4': {
		dossier: 'scripts/questions/4e-series-milieux-erreurs',
		cibles: MILIEUX_ERREURS_4
	},
	'ratios-erreurs-4': {
		dossier: 'scripts/questions/4e-series-ratios-erreurs',
		cibles: RATIOS_ERREURS_4
	},
	'pourcentages-erreurs-4': {
		dossier: 'scripts/questions/4e-series-pourcentages-erreurs',
		cibles: POURCENTAGES_ERREURS_4
	},
	'probabilites-erreurs-4': {
		dossier: 'scripts/questions/4e-series-probabilites-erreurs',
		cibles: PROBABILITES_ERREURS_4
	},
	'espace-erreurs-4': {
		dossier: 'scripts/questions/4e-series-espace-erreurs',
		cibles: ESPACE_ERREURS_4
	},
	'equations-erreurs-5': {
		dossier: 'scripts/questions/5e-series-equations-erreurs',
		cibles: EQUATIONS_ERREURS_5
	},
	'fonctions-erreurs-5': {
		dossier: 'scripts/questions/5e-series-fonctions-erreurs',
		cibles: FONCTIONS_ERREURS_5
	},
	'volumes-erreurs-5': {
		dossier: 'scripts/questions/5e-series-volumes-erreurs',
		cibles: VOLUMES_ERREURS_5
	},
	'ecarts-modeles-contenu': {
		dossier: 'scripts/questions/ecarts-modeles-contenu',
		cibles: ECARTS_MODELES_CONTENU
	},
	'ecarts-modeles-pool': {
		dossier: 'scripts/questions/ecarts-modeles-pool',
		cibles: ECARTS_MODELES_POOL
	},
	'mots-proposes': { dossier: 'scripts/questions/mots-proposes', cibles: MOTS_PROPOSES },
	'racine-carree-erreurs-3': {
		dossier: 'scripts/questions/3-series-racine-carree-publies',
		cibles: RACINE_CARREE_ERREURS_3
	},
	'probabilites-erreurs-6': {
		dossier: 'scripts/questions/6e-series-probabilites-erreurs',
		cibles: PROBABILITES_ERREURS_6
	},
	'volumes-erreurs-6': {
		dossier: 'scripts/questions/6e-series-volumes-erreurs',
		cibles: VOLUMES_ERREURS_6
	},
	'priorites-erreurs-5': {
		dossier: 'scripts/questions/5e-series-priorites-erreurs',
		cibles: PRIORITES_ERREURS_5
	},
	'relatifs-erreurs-5': {
		dossier: 'scripts/questions/5e-series-relatifs-erreurs',
		cibles: RELATIFS_ERREURS_5
	},
	'relatifs-calculs-erreurs-5': {
		dossier: 'scripts/questions/5e-series-relatifs-calculs-erreurs',
		cibles: RELATIFS_CALCULS_ERREURS_5
	},
	'symetrie-erreurs-5': {
		dossier: 'scripts/questions/5e-series-symetrie-erreurs',
		cibles: SYMETRIE_ERREURS_5
	},
	'triangles-erreurs-5': {
		dossier: 'scripts/questions/5e-series-triangles-erreurs',
		cibles: TRIANGLES_ERREURS_5
	},
	'fractions-erreurs-5': {
		dossier: 'scripts/questions/5e-series-fractions-erreurs',
		cibles: FRACTIONS_ERREURS_5
	},
	'statistiques-erreurs-5': {
		dossier: 'scripts/questions/5e-series-statistiques-erreurs',
		cibles: STATISTIQUES_ERREURS_5
	},
	'proportionnalite-erreurs-5': {
		dossier: 'scripts/questions/5e-series-proportionnalite-erreurs',
		cibles: PROPORTIONNALITE_ERREURS_5
	},
	'parallelogrammes-erreurs-5': {
		dossier: 'scripts/questions/5e-series-parallelogrammes-erreurs',
		cibles: PARALLELOGRAMMES_ERREURS_5
	},
	'puissances-erreurs-5': {
		dossier: 'scripts/questions/5e-series-puissances-erreurs',
		cibles: PUISSANCES_ERREURS_5
	},
	'calcul-litteral-erreurs-5': {
		dossier: 'scripts/questions/5e-series-calcul-litteral-erreurs',
		cibles: CALCUL_LITTERAL_ERREURS_5
	},
	'probabilites-erreurs-3': {
		dossier: 'scripts/questions/3-series-probabilites-publies',
		cibles: PROBABILITES_ERREURS_3
	},
	'espace-erreurs-3': {
		dossier: 'scripts/questions/3-series-espace-publies',
		cibles: ESPACE_ERREURS_3
	},
	'series-2de-tableaux-croises': {
		dossier: 'scripts/questions/2-series-tableaux-croises-publies',
		cibles: SERIES_2DE_TABLEAUX_CROISES
	},
	'series-2de-probabilites': {
		dossier: 'scripts/questions/2-series-probabilites-publies',
		cibles: SERIES_2DE_PROBABILITES
	}
};

/** Champs écrits ; tout le reste doit être identique entre le fichier et la base */
const CHAMPS_ECRITS = [
	'shared', // seulement pour l'ajout de `cleanCoefficients: true` (voir `sharedAEcrire`)
	'variations',
	'options',
	'testSpecs',
	'title',
	'description',
	'level',
	'delay'
] as const;
type ChampEcrit = (typeof CHAMPS_ECRITS)[number];

/** Champs comparés sans être écrits (un écart = arrêt) */
const CHAMPS_FIGES = [
	'grades',
	'status',
	'exerciseInstruction',
	'defaultDisplayOptions',
	'multipleAnswers'
] as const;

// ============================================================================
// FONCTIONS
// ============================================================================

function colonne(champ: ChampEcrit): keyof TablesUpdate<'question_templates'> {
	return champ === 'testSpecs' ? 'test_specs' : champ;
}

function valeurColonne(modele: QuestionTemplate, champ: ChampEcrit): unknown {
	const valeur = modele[champ];
	if (champ === 'description') return valeur || null;
	if (champ === 'title' || champ === 'level' || champ === 'delay') return valeur;
	return toJson(valeur ?? null);
}

function diff(ancien: string, nouveau: string): string {
	const dossier = mkdtempSync(join(tmpdir(), 'maj-modele-'));
	writeFileSync(join(dossier, 'base'), `${ancien}\n`);
	writeFileSync(join(dossier, 'fichier'), `${nouveau}\n`);
	try {
		execFileSync('diff', ['-u', join(dossier, 'base'), join(dossier, 'fichier')]);
		return '';
	} catch (error) {
		// `diff` sort en 1 quand les fichiers diffèrent : c'est le cas attendu
		const sortie = (error as { stdout?: Buffer }).stdout?.toString() ?? '';
		return sortie.split('\n').slice(2).join('\n');
	}
}

interface Preparation {
	id: string;
	fichier: string;
	base: QuestionTemplate;
	cible: QuestionTemplate;
	changes: ChampEcrit[];
}

async function main(): Promise<number> {
	const publier = hasFlag('--publier');
	const nomLot = argValue('--lot');
	const lot = nomLot ? LOTS[nomLot] : undefined;
	if (!lot) {
		console.error(`Usage : … --lot <${Object.keys(LOTS).join(' | ')}> [--publier]`);
		return 2;
	}
	const seulement = argValue('--seulement')?.split(',');
	const ids = lot.cibles.filter((id) => !seulement || seulement.some((p) => id.startsWith(p)));
	const { supabase, target } = createScriptClient(publier);
	console.log(`${publier ? '✍️  ÉCRITURE' : '🔍 SIMULATION'} — base ${target}\n`);

	// 1. Tout préparer et vérifier AVANT la moindre écriture
	const preparations: Preparation[] = [];
	for (const id of ids) {
		const fichier = join(lot.dossier, `${id.slice(0, 8)}.json`);
		const brut = JSON.parse(readFileSync(fichier, 'utf8')) as QuestionTemplate;
		if (brut.id !== id) throw new Error(`${fichier} : id ${brut.id} ≠ cible ${id}`);
		const { data, error } = await supabase
			.from('question_templates')
			.select('*')
			.eq('id', id)
			.single();
		if (error || !data) throw new Error(`${id} : lecture impossible — ${error?.message}`);
		const base = toQuestionTemplate(data);
		for (const champ of CHAMPS_FIGES) {
			if (canonique(brut[champ]) !== canonique(base[champ])) {
				throw new Error(
					`${fichier} : « ${champ} » diffère de la base — ce script ne l'écrit pas\n${diff(canonique(base[champ]), canonique(brut[champ]))}`
				);
			}
		}
		const shared = sharedAEcrire(base.shared, brut.shared);
		if (typeof shared === 'object' && 'refus' in shared) {
			throw new Error(
				`${fichier} : « shared » — ${shared.refus}\n${diff(canonique(base.shared), canonique(brut.shared))}`
			);
		}
		const cible: QuestionTemplate = { ...base };
		for (const champ of CHAMPS_ECRITS) {
			if (champ === 'shared') continue;
			Object.assign(cible, { [champ]: brut[champ] });
		}
		// Valeur reconstruite depuis la base (jamais copiée du fichier)
		if (shared !== 'identique') cible.shared = shared.valeur as QuestionTemplate['shared'];
		// Champs d'audit hors du schéma strict de l'éditeur (erreur `created_at` de `question:specs`)
		const { created_at: _c, updated_at: _u, created_by: _b, ...verifiable } = cible;
		const rapport = checkTemplate(verifiable, { instances: 100 });
		if (!rapport.passed) {
			throw new Error(`${fichier} : checkTemplate refuse — ${rapport.reasons.join(' ; ')}`);
		}
		const changes = CHAMPS_ECRITS.filter(
			(champ) => canonique(valeurColonne(base, champ)) !== canonique(valeurColonne(cible, champ))
		);
		const specs = `${rapport.specs.length} specs vertes, ${rapport.generation.attempts} tirages`;
		console.log(
			`■ ${id.slice(0, 8)} « ${base.title} » (${base.status}) — ${specs} — ${changes.length ? `à modifier : ${changes.join(', ')}` : 'identique'}`
		);
		if (!publier) {
			// Preuve rouge : les specs du fichier, jouées sur le contenu ACTUEL de la base
			const actuel = runAllTestSpecs({ ...base, testSpecs: cible.testSpecs });
			const rouges = actuel.filter((r) => !r.passed);
			console.log(
				`  specs du fichier sur le contenu actuel : ${actuel.length - rouges.length}/${actuel.length} vertes`
			);
			for (const r of rouges) {
				console.log(
					`    🔴 ${r.spec.description} — ${r.error ?? `obtenu ${r.actual.status} [${r.actual.constraintViolations.join(', ')}]`}`
				);
			}
			if (hasFlag('--sans-diff')) {
				preparations.push({ id, fichier, base, cible, changes });
				continue;
			}
			for (const champ of changes) {
				console.log(`  ── ${champ}`);
				console.log(
					diff(canonique(valeurColonne(base, champ)), canonique(valeurColonne(cible, champ)))
				);
			}
		}
		preparations.push({ id, fichier, base, cible, changes });
	}

	// Niveaux changés
	const aDeplacer = preparations.filter((p) => p.changes.includes('level'));
	for (const p of aDeplacer) {
		console.log(`  ↕ ${p.id.slice(0, 8)} : niveau ${p.base.level} → ${p.cible.level}`);
	}

	if (!publier) {
		console.log(`\n${preparations.length} cible(s) — simulation, rien d'écrit.`);
		return 0;
	}

	// 2. Écriture des champs, puis relecture
	let ecrits = 0;
	for (const p of preparations) {
		if (p.changes.length === 0) continue;
		const maj: TablesUpdate<'question_templates'> = {};
		for (const champ of p.changes)
			Object.assign(maj, { [colonne(champ)]: valeurColonne(p.cible, champ) });
		const { data, error } = await supabase
			.from('question_templates')
			.update(maj)
			.eq('id', p.id)
			.eq('status', p.base.status)
			.select('*');
		// La RLS échoue en silence : exiger la ligne rendue
		if (error || data?.length !== 1) {
			throw new Error(`${p.id} : mise à jour non confirmée — ${error?.message ?? 'aucune ligne'}`);
		}
		const relu = toQuestionTemplate(data[0]);
		for (const champ of [...CHAMPS_ECRITS, ...CHAMPS_FIGES]) {
			const attendu = (CHAMPS_ECRITS as readonly string[]).includes(champ) ? p.cible : p.base;
			if (canonique(relu[champ]) !== canonique(attendu[champ])) {
				throw new Error(`${p.id} : « ${champ} » relu différent de l'attendu`);
			}
		}
		console.log(
			`  ✍️  ${p.id.slice(0, 8)} : ${p.changes.join(', ')} — relu conforme (${relu.status})`
		);
		ecrits++;
	}
	console.log(`\n${preparations.length} cible(s), ${ecrits} modifiée(s).`);
	return 0;
}

main()
	.then((code) => process.exit(code))
	.catch((e) => {
		console.error(`⛔ ${e instanceof Error ? e.message : String(e)}`);
		process.exit(1);
	});
