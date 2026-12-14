# Découpage et composition des séries de « Modéliser un phénomène périodique : sinus et cosinus » (Tle spé,
# chapitre 11)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…, phase 0 du lot) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni démonstration,
# ni « Pour aller plus loin »), plus une question de chaque neuf évaluable.
# t = 'Préparation' : section « Préparation » (niveauxPreparation ["1_SPE"]).
import json
import sys

P1 = 'Les fonctions sinus et cosinus'
P2 = 'Équations, inéquations et problèmes'
FT = 'Fonctions trigonométriques'
PP = 'parité et périodicité'
DV = 'dérivées et variations'
S = [
 # --- Partie 1 : Les fonctions sinus et cosinus ---------------------------------------------------------------
 dict(p=P1, g='Courbes et cercle trigonométrique', r=FT, t='Cours', m=[], ecrire=[
  "N1 Carte : fonctions x ↦ cos x et x ↦ sin x définies sur ℝ par le cercle trigonométrique (cos x abscisse, sin x ordonnée du point M associé à x) ; valeurs entre −1 et 1 ; allure des deux courbes sur [−2π ; 2π], points remarquables (0 ; 1), (π/2 ; 1), (π ; 0)… — TSPE-453",
  "N2 Vrai ou faux (4 var. : pour tout réel x, −1 ⩽ sin x ⩽ 1 — vrai ; la courbe de cosinus passe par l'origine — faux ; sin x est l'ordonnée du point du cercle associé à x — vrai ; la fonction sinus atteint son maximum en un seul réel — faux) ×2 — TSPE-599"],
  note="3 questions. Aucun Cours de Tle spé aujourd'hui sur les fonctions sinus et cosinus elles-mêmes."),
 dict(p=P1, g='Courbes et cercle trigonométrique', r=FT, t='Applications',
  m=[('96b90f36', 3), ('7b4b149a', 3), ('68db64b0', 2), ('f96d3e43', 2)], ecrire=[],
  note="10 questions : du cercle à la courbe (point P de la courbe ↔ point du cercle), reconnaître une courbe (cos, sin, a cos, cos(2x)…), lire une image, un maximum ou un minimum. Rangée sous la notion : les modèles sont rangés sous elle et sous « cosinus et sinus d'un réel »."),
 dict(p=P1, g='Parité et périodicité', r=PP, t='Cours', m=[('7eec7032', 2, [0, 1]), ('8afc09bc', 1)], ecrire=[
  "N3 Carte : cos est paire (cos(−x) = cos x, courbe symétrique par rapport à l'axe des ordonnées), sin est impaire (sin(−x) = −sin x, symétrique par rapport à l'origine) ; cos et sin sont 2π-périodiques (courbe invariante par la translation de vecteur 2πi⃗) — TSPE-597",
  "N4 Vrai ou faux (4 var. : cos(−x) = −cos x — faux ; la courbe de sinus est symétrique par rapport à l'origine — vrai ; cos(x + π) = cos x — faux ; il suffit de tracer la courbe sur un intervalle de longueur 2π et de la translater — vrai) ×2 — TSPE-456"],
  note="6 questions : la carte, deux vrai ou faux, la parité de cos et de sin (7eec7032 v1, v2, « À savoir » : Cours, pas Applications) et la période de sinus (8afc09bc)."),
 dict(p=P1, g='Parité et périodicité', r=PP, t='Méthodes', m=[], ecrire=[
  "N5 « Quelle démarche ? » (choix simple, 4 var. : montrer que f est paire → calculer f(−x) et trouver f(x) ; montrer que f est impaire → trouver −f(x) ; montrer que f est T-périodique → calculer f(x + T) ; f paire et 2π-périodique : sur quel intervalle suffit-il de l'étudier ? → [0 ; π]) ×3 — TSPE-598"],
  note="3 questions : choisir sans calculer. Aucune Méthode aujourd'hui."),
 dict(p=P1, g='Parité et périodicité', r=PP, t='Applications',
  m=[('7eec7032', 2, [2, 3, 4, 5, 6, 7]), ('4c4d43dc', 3), ('18855802', 2), ('5072030d', 2), ('7df468d6', 2)], ecrire=[],
  note="11 questions : parité par le calcul de f(−x) (fonctions simples puis composées), parité et période lues sur une courbe, période de cos(ax + b). Une de plus que la dizaine : la lecture graphique (TSPE-456, 601) et le calcul (597, 598) sont deux capacités du BO, deux questions chacune."),
 dict(p=P1, g='Dérivées et variations', r=DV, t='Cours', m=[], ecrire=[
  "N6 Carte : sin′ = cos, cos′ = −sin ; (cos(ax + b))′ = −a sin(ax + b), (sin(ax + b))′ = a cos(ax + b) ; tableaux de variations de cos et sin sur [−π ; π] — TSPE-454",
  "N7 Vrai ou faux (4 var. : la dérivée de cos est sin — faux ; sin est croissante sur [−π/2 ; π/2] — vrai ; cos est décroissante sur [0 ; π] — vrai ; la dérivée de x ↦ sin(2x) est x ↦ cos(2x) — faux) ×2 — TSPE-600"],
  note="3 questions. Aucun Cours aujourd'hui sur les dérivées de sin et cos."),
 dict(p=P1, g='Dérivées et variations', r=DV, t='Méthodes', m=[], ecrire=[
  "N8 « Quelle démarche ? » (choix simple, 4 var. : dériver cos(3x + 1) → formule de cos(ax + b) ; dériver x sin x → formule du produit ; signe de f′(x) = 1 − 2cos x sur [0 ; π] → résoudre cos x < 1/2 sur le cercle ; maximum de f sur [0 ; π] → tableau de variations à partir du signe de f′) ×3 — TSPE-459"],
  note="3 questions. Aucune Méthode aujourd'hui."),
 dict(p=P1, g='Dérivées et variations', r=DV, t='Applications',
  m=[('77b5e06d', 3), ('0a2d3681', 3), ('f52b93c4', 2, [2, 3]), ('7026a36a', 2)], ecrire=[],
  note="10 questions : variations de cos et sin sur [−π ; π], dériver une somme ou un produit avec cos et sin, cos(ax + b) et sin(ax²) (variations 3 et 4 de f52b93c4, laissées à ce chapitre par la Convexité), plus grand intervalle de croissance d'une fonction comme x − 2 sin x."),
 dict(p=P1, g=None, r=FT, t='Bilan', m='BILAN', ecrire=[], note=''),
 dict(p=P1, g='Pour aller plus loin', r=FT, t='Problèmes', m=[('fe0dd759', 4, [0, 1, 2, 3, 4])], ecrire=[],
  note="4 questions, hors bilan : la fonction tangente (TSPE-460, seul approfondissement du BO) : domaine et propriétés, dérivée par le quotient, nombre dérivé, tangente en π/4."),
 # --- Partie 2 : Équations, inéquations et problèmes ---------------------------------------------------------
 dict(p=P2, g='Équations', r='équations', t='Cours', m=[], ecrire=[
  "N9 Carte : sur ]−π ; π], cos x = cos α ⇔ x = α ou x = −α ; sur [0 ; 2π[ (ou un tour), sin x = sin α ⇔ x = α ou x = π − α ; dans ℝ, on ajoute 2kπ ; pas de solution si |a| > 1 ; lecture sur le cercle (droite verticale x = a pour cos, horizontale y = a pour sin) — TSPE-457",
  "N10 Vrai ou faux (4 var. : cos x = 2 n'a pas de solution — vrai ; sur ]−π ; π], cos x = 1/2 a une seule solution — faux ; si α est solution de cos x = a, −α aussi — vrai ; dans ℝ, sin x = 0 a exactement deux solutions — faux) ×2 — TSPE-457"],
  note="3 questions. Aucun Cours aujourd'hui sur les équations."),
 dict(p=P2, g='Équations', r='équations', t='Méthodes', m=[], ecrire=[
  "N11 Ranger les étapes (2 var. : résoudre cos x = −1/2 sur ]−π ; π] ; résoudre sin x = √2/2 sur [0 ; 2π[ : repérer a sur l'axe, tracer la droite, lire les points du cercle, nommer les réels par une valeur remarquable et une symétrie, écrire S) ×2 — TSPE-457"],
  note="2 questions : la démarche sur le cercle, que les Applications font ensuite."),
 dict(p=P2, g='Équations', r='équations', t='Applications',
  m=[('fece187e', 3), ('afd9b3ff', 3), ('99c772c0', 1), ('4314e62e', 1), ('32696595', 1), ('42f091c1', 1)], ecrire=[],
  note="10 questions : cos x = a sur ]−π ; π] et sin x = a sur [0 ; 2π[ (valeurs remarquables, 0, ±1), une équation sans solution, solutions dans ℝ, équation lue sur le cercle, et une équation en 2x (42f091c1 : au-delà du « type cos x = a » du BO, une seule question)."),
 dict(p=P2, g='Inéquations', r='inéquations', t='Méthodes', m=[], ecrire=[
  "N12 Ranger les étapes (2 var. : résoudre cos x ⩽ 1/2 sur [−π ; π] ; résoudre sin x > −√3/2 sur [−π ; π] : résoudre d'abord l'équation, placer les deux points, colorier l'arc où l'abscisse (ou l'ordonnée) convient, lire les bornes dans le sens direct, écrire S en réunion si besoin) ×2 — TSPE-458"],
  note="2 questions. Pas de Cours à part : la carte N9 et les vrai ou faux des équations suffisent ; l'inéquation se lit sur la même figure."),
 dict(p=P2, g='Inéquations', r='inéquations', t='Applications',
  m=[('9c7fb7cf', 3), ('463f483e', 2), ('fccd570b', 2), ('7d552757', 2)], ecrire=[],
  note="9 questions : cos x ⩽ a, cos x ⩾ a, cos x < a, sin x > a, sin x ⩾ a sur [−π ; π], et l'inéquation lue sur un arc coloré."),
 dict(p=P2, g="Étudier une fonction trigonométrique", r=DV, t='Problèmes', m=[('cac2d6ed', 3)], ecrire=[
  "N13 Problème géométrique (cases) : trapèze inscrit dans un demi-cercle de rayon 1, angle θ ∈ [0 ; π/2] ; aire A(θ) = (1 + cos θ) sin θ ; A′(θ) = 2cos²θ + cos θ − 1 donnée, on demande sa factorisation (2cos θ − 1)(cos θ + 1), le θ du maximum (π/3) et l'aire maximale (3√3/4) — TSPE-459",
  "N14 Problème de modélisation (cases, 3 var. : hauteur de marée h(t) = a + b cos(πt/6), ressort ou grande roue) : période, hauteur maximale, premier instant où elle est atteinte, instants où h(t) = a + b/2 sur une période — TSPE-459"],
  note="5 questions : optimum d'une fonction avec cos ou sin (cac2d6ed), un problème géométrique (« notamment géométrique » du BO) et un phénomène périodique, qui donne son titre au chapitre. Rangée sous « dérivées et variations », comme TSPE-459."),
 dict(p=P2, g=None, r=FT, t='Bilan', m='BILAN', ecrire=[], note=''),
 # --- Préparation (1re spé) ----------------------------------------------------------------------------------
 dict(p='Préparation', g='Le cercle trigonométrique', r=None, t='Préparation',
  m=[('99c7a066', 1), ('aad6c700', 2), ('f7194c9d', 2), ('6a461989', 1)], ecrire=[],
  note="6 questions de 1re spé : réel et point du cercle, mesure principale dans ]−π ; π], réel de [0 ; 2π[ : les deux intervalles des équations du chapitre."),
 dict(p='Préparation', g='Cosinus et sinus d\'un réel', r=None, t='Préparation',
  m=[('8841143f', 2), ('2985f0c7', 1), ('5a89b292', 3), ('9e1f0575', 1), ('679a2e3e', 2)], ecrire=[],
  note="9 questions de 1re spé : définition sur le cercle, cos² + sin² = 1, signes, valeurs remarquables et multiples de π/2, angles associés (−x, π − x, π + x) : tout ce que les équations et la parité réemploient."),
]

ECARTES = {
 'ab0f98c4': "limite de suite par encadrement avec cos n : séries du ch. 1 (suites)",
 'f52b93c4': "variations 1, 2, 5, 6 (√u, uⁿ, exponentielle) : séries du ch. 5 (convexité) ; seules v3 et v4 (cos u, sin u) sont reprises",
 '1fd789e2': "nacelle de grande roue (1re spé) : problème de 1re, la Préparation s'en tient au cercle et aux valeurs",
 'ee4e2ac6': "cos x connaissant sin x (1re spé) : non réemployé dans ce chapitre",
 '7dba5a1d': "sin x connaissant cos x (1re spé) : idem",
}

# Modèles publiés repris sans erreur prévue sur une case d'écriture (variations retenues) : complétés au lot.
SANS_ERREUR = {}  # rempli par sans_erreur() depuis l'export de prod

CARTES = set()  # aucune carte publiée retenue : les quatre cartes sont des neufs (N1, N3, N6, N9)


def bilans():
    """Remplit chaque bilan : un exemplaire de chaque modèle évaluable des séries de sa partie, plus les neufs."""
    for b in S:
        if b['m'] != 'BILAN':
            continue
        vus, items, neufs = set(), [], []
        for s in S:
            if s['p'] != b['p'] or s['m'] == 'BILAN' or s['t'] in ('Démonstrations', 'Algorithmes') \
                    or s['g'] == 'Pour aller plus loin':
                continue
            for m in s['m']:
                if m[0] in CARTES:
                    continue
                if m[0] in vus:  # même modèle dans deux séries de la partie : variations réunies
                    i = next(k for k, it in enumerate(items) if it[0] == m[0])
                    if len(items[i]) > 2 and len(m) > 2:
                        items[i] = (m[0], 1, sorted(set(items[i][2]) | set(m[2])))
                    continue
                vus.add(m[0])
                items.append((m[0], 1, m[2]) if len(m) > 2 else (m[0], 1))
            neufs += [e.split(' ')[0] for e in s['ecrire'] if 'Carte' not in e.split(':')[0]]
        b['m'], b['neufs'] = items, neufs
        b['note'] = f"{len(items) + len(neufs)} questions : un exemplaire de chaque modèle évaluable de la partie" \
            + (f", plus {', '.join(neufs)}" if neufs else '') + '. Ni démonstration, ni programme.'


def sans_erreur(dossiers):
    """Cases d'écriture sans erreur prévue, variation par variation (case choix : ni erreur ni avertissement)."""
    import glob
    import os
    fichiers = {os.path.basename(f)[:8]: f for d in dossiers for f in glob.glob(os.path.join(d, '*.json'))}
    for s in S:
        if s['t'] == 'Bilan':
            continue
        for m in s['m']:
            d = json.load(open(fichiers[m[0]]))
            retenues = m[2] if len(m) > 2 else range(len(d['variations']))
            manque = []
            for i in retenues:
                v = d['variations'][i]
                if '```choix' in v.get('statement', '') or '```ranger' in v.get('statement', ''):
                    continue
                if any(isinstance(b, dict) and not b.get('expectedErrors') for b in v.get('blanks') or []):
                    manque.append(f'v{i + 1}')
            if manque:
                SANS_ERREUR.setdefault(m[0], set()).update(manque)


bilans()
if __name__ == '__main__':
    if '--sans-erreur' in sys.argv:
        sans_erreur(sys.argv[sys.argv.index('--sans-erreur') + 1:])
        for k, v in sorted(SANS_ERREUR.items()):
            print(k, ', '.join(sorted(v, key=lambda x: int(x[1:]))))
    if '--json' in sys.argv:
        json.dump(dict(series=S, ecartes=ECARTES), sys.stdout, ensure_ascii=False, indent=1)
    if '--resume' in sys.argv:
        tot = 0
        for s in S:
            n = sum(m[1] for m in s['m']) + sum(int(e.split('×')[-1].split(' ')[0]) if '×' in e else 1
                                                for e in s['ecrire'])
            if s['t'] == 'Bilan':
                n = len(s['m']) + len(s['neufs'])
            tot += n
            print(f"{s['p'][:12]:12} | {str(s['g'])[:38]:38} | {s['t']:14} | {n}")
        print('total', tot, 'séries', len(S))
