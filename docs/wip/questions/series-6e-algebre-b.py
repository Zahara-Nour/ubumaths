"""Écrit les 7 modèles neufs de la partie « Motifs » du chantier series-6e-algebre (6e, « Trouver le nombre
caché : schémas en barre et motifs ») dans scripts/questions/6e-series-algebre/ (préfixe `b-`).

Phase 0 validée par David le 2026-12-15 : docs/wip/series-6e-algebre-progress.md, section « Lot des
modèles : phase 0 », partie B (C3, C4, M6, M7, M8, P4, P5). Tous : `grades: ['6']`, point 6-143, nœud
« suites de motifs ».

Formes (comme le lot series-6e-perimetres-aires) :
- Cours : carte à retourner (C3 : `courseCard`, modèle à part, non évaluable) et vrai/faux (C4 :
  `melanger: non`, Vrai = 0, Faux = 1, trois affirmations toutes fausses), marqueur `courseQuestion`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0) ;
  le piège de chaque proposition fausse est dit dans la correction ; aucune erreur prévue (case choix).
- Problèmes : cases à saisie (nombre seul), trois erreurs prévues par case, messages en mots, une spec
  `correct` et une spec `incorrect` par erreur.
Un coup de pouce et une correction par variation.

Dessins : bloc ```figure, segments « marron » d'épaisseur 3 pour les allumettes (comme 39bafe0e et
37dd213b), étapes côte à côte avec leur étiquette.

Plages (vérifiées par `verifier_plages()` en fin de script, sur tous les tirages) :
- C4 : étape 1 ≠ ajout sur tous les tirages (sinon « étape n = ajout × n » et « doubler l'étape double
  le nombre » deviennent vrais).
- M6, M7 : étape 1 > ajout (sinon « n fois à partir de 0 », « étape 1 × n », « N ÷ l'ajout » donnent la
  bonne réponse par hasard).
- M8 : R de 40 à 99, bloc de 3 à 6, reste non nul ; le quotient et R ÷ b arrondi dépassent toujours le
  reste (aucun piège ne tombe juste par hasard).
- P4 : n de 20 à 40 ; la case « 1 maison » ne prend pas 6 × n, 5 × n, 6 + n × 5 (6 × 1 = 6 = la
  réponse) mais 4 (toit oublié), 7 (toit de trois allumettes), 5 (l'ajout pris pour la première maison).
- P5 : n de 6 à 15 tables ; N = 2t + 2 personnes avec t impair de 9 à 25 (N ÷ 4 reste entier), n ≠ t.

Usage : python3 docs/wip/questions/series-6e-algebre-b.py scripts/questions/6e-series-algebre
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-perimetres-aires)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, noeud, point, variations, specs, description, cours=False, carte=False,
           delay=30, shared=None):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': e} for n, e in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def saisies(enonce, cases, steps, hint, variables=None, conditions=None):
    """Plusieurs cases à saisie : `cases` = [(réponse attendue, [erreurs prévues])]."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': a, 'expectedErrors': errs} for a, errs in cases],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_cases(vi, variables, justes, erreurs_par_case):
    """`justes` = réponses de toutes les cases ; `erreurs_par_case[i]` = [(valeur, message)].
    Une spec `incorrect` par erreur prévue : la case fautive, les autres justes."""
    out = [spec('Réponses justes : ' + ', '.join(str(j) for j in justes), vi,
                [str(j) for j in justes], 'correct', variables)]
    for i, erreurs in enumerate(erreurs_par_case):
        for valeur, message in erreurs:
            reponses = [str(j) for j in justes]
            reponses[i] = str(valeur)
            out.append(spec(f'Case {i + 1}, erreur prévue : ' + message, vi, reponses,
                            'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


N_MOT = 'Algèbre > Premiers pas algébriques > suites de motifs'
POINT = '6-143'
ALLU = 'couleur="marron", epaisseur=3'


# ---------------------------------------------------------------------------------------------
# Dessins
# ---------------------------------------------------------------------------------------------


def fig_maisons():
    """Étapes 1, 2, 3 : une rangée de 1, 2 puis 3 maisons d'allumettes accolées (6, 11, 16)."""
    lignes = []
    x0 = 0.0
    for etape in (1, 2, 3):
        p = f'M{etape}'
        for i in range(etape + 1):
            lignes.append(f'{p}B{i} = point({x0 + i:g}, 0, visible=faux)')
            lignes.append(f'{p}H{i} = point({x0 + i:g}, 1, visible=faux)')
        for i in range(etape):
            lignes.append(f'{p}T{i} = point({x0 + i + 0.5:g}, 1.6, visible=faux)')
        for i in range(etape):
            lignes.append(f'segment({p}B{i}, {p}B{i + 1}, {ALLU})')
            lignes.append(f'segment({p}H{i}, {p}H{i + 1}, {ALLU})')
        for i in range(etape + 1):
            lignes.append(f'segment({p}B{i}, {p}H{i}, {ALLU})')
        for i in range(etape):
            lignes.append(f'segment({p}H{i}, {p}T{i}, {ALLU})')
            lignes.append(f'segment({p}T{i}, {p}H{i + 1}, {ALLU})')
        nom = 'maison' if etape == 1 else 'maisons'
        lignes.append(f'texte({x0 + etape / 2:g}, -0.9, "{etape} {nom}")')
        x0 += etape + 1.5
    return ('\n\n```figure\nfenetre: -0.5 ; 9.5 ; -1.5 ; 2.1\ntaille: grande\n'
            'description: Trois étapes d\'un motif d\'allumettes : une rangée de 1, 2 puis 3 maisons'
            ' accolées (un carré surmonté d\'un toit en triangle), qui comptent 6, 11 puis 16'
            ' allumettes.\n---\n' + '\n'.join(lignes) + '\n```')


def fig_tables():
    """1, 2 puis 3 tables carrées accolées en ligne, avec leurs places (4, 6, 8)."""
    lignes = []
    x0 = 0.5
    for etape in (1, 2, 3):
        p = f'T{etape}'
        for i in range(etape):
            q = f'{p}{i}'
            lignes += [f'{q}a = point({x0 + i:g}, 0, visible=faux)',
                       f'{q}b = point({x0 + i + 1:g}, 0, visible=faux)',
                       f'{q}c = point({x0 + i + 1:g}, 1, visible=faux)',
                       f'{q}d = point({x0 + i:g}, 1, visible=faux)',
                       f'polygone({q}a, {q}b, {q}c, {q}d, couleur="marron", epaisseur=2,'
                       f' remplissage="marron", opacite_fond=0.3)']
        places = [(x0 + i + 0.5, 1.35) for i in range(etape)]
        places += [(x0 + i + 0.5, -0.35) for i in range(etape)]
        places += [(x0 - 0.35, 0.5), (x0 + etape + 0.35, 0.5)]
        for k, (x, y) in enumerate(places):
            lignes.append(f'{p}S{k} = point({x:g}, {y:g}, visible=faux)')
            lignes.append(f'cercle({p}S{k}, rayon=0.2, couleur="bleu", remplissage="bleu",'
                          ' opacite_fond=1)')
        nom = 'table' if etape == 1 else 'tables'
        lignes.append(f'texte({x0 + etape / 2:g}, -1.1, "{etape} {nom}")')
        x0 += etape + 2
    return ('\n\n```figure\nfenetre: -0.3 ; 11.3 ; -1.6 ; 1.8\ntaille: grande\n'
            'description: Des tables carrées accolées en ligne, vues de dessus, avec un rond par'
            ' place : 1 table et 4 places, 2 tables et 6 places, 3 tables et 8 places.\n---\n'
            + '\n'.join(lignes) + '\n```')


# =============================================================================================
# Motifs évolutifs · Cours
# =============================================================================================

ajouter('b-C3-cours-carte-motif-evolutif', modele(
    'Cours : le motif évolutif', N_MOT, POINT,
    [carte_v("Qu'est-ce qu'un motif évolutif ? Comment trouver le nombre d'allumettes d'une étape"
             " lointaine, sans dessiner toutes les étapes ?" + fig_maisons(),
             ["Un **motif évolutif** est une suite de dessins numérotés : l'étape $1$, l'étape $2$,"
              " l'étape $3$… D'une étape à la suivante, on **ajoute toujours la même quantité** :"
              " ici $5$ allumettes, car chaque nouvelle maison prend un mur à la précédente.",
              "De l'étape $1$ à l'étape $n$, on ajoute $n - 1$ fois : **étape $n$ = étape $1$ +"
              " $(n - 1)$ × l'ajout**.",
              "On range ses calculs dans un tableau :\n\n"
              "| Nombre de maisons | Nombre d'allumettes |\n|---|---|\n"
              "| $1$ | $6$ |\n| $2$ | $6 + 5 = 11$ |\n| $3$ | $6 + 2 \\times 5 = 16$ |\n"
              "| $25$ | $6 + 24 \\times 5 = 126$ |\n\n"
              "Pour $25$ maisons, il faut $126$ allumettes."],
             "Compare deux étapes qui se suivent : qu'a-t-on ajouté ?")],
    [], "Carte de cours : étapes numérotées, même ajout d'une étape à la suivante, étape n = étape 1"
    " + (n − 1) × l'ajout, tableau, exemple des maisons d'allumettes (6 + 24 × 5 = 126)",
    cours=True, carte=True))

ajouter('b-C4-cours-vrai-faux-motif-evolutif', modele(
    'Cours : vrai ou faux sur le motif évolutif', N_MOT, POINT,
    [vrai_faux("De l'étape $1$ à l'étape ${{n}}$ d'un motif évolutif, on ajoute ${{n}}$ fois la même"
               " quantité.", False,
               ["On ajoute une fois pour passer de l'étape $1$ à l'étape $2$, une deuxième fois pour"
                " passer à l'étape $3$… L'étape $1$ est le départ : elle ne compte pas d'ajout.",
                "Jusqu'à l'étape ${{n}}$, on ajoute donc $" + P('{{eval:n-1}}') + "$ fois, pas"
                " ${{n}}$ fois."],
               "Compte les ajouts sur un petit exemple : de l'étape $1$ à l'étape $3$, combien"
               " d'ajouts ?",
               [('n', '8..15')]),
     vrai_faux("Un motif compte ${{a}}$ allumettes à l'étape $1$, et on ajoute ${{b}}$ allumettes à"
               " chaque étape. L'étape ${{n}}$ en compte donc ${{b}} \\times {{n}}$.", False,
               ["On part des ${{a}}$ allumettes de l'étape $1$ et on ajoute ${{b}}$ allumettes"
                " ${{eval:n-1}}$ fois : ${{a}} + {{eval:n-1}} \\times {{b}} = "
                + P('{{eval:a+(n-1)*b}}') + "$.",
                "${{b}} \\times {{n}} = {{eval:b*n}}$ ferait comme si l'étape $1$ comptait ${{b}}$"
                " allumettes ; elle en compte ${{a}}$."],
               "Combien d'allumettes à l'étape $1$ ? Combien d'ajouts jusqu'à l'étape ${{n}}$ ?",
               [('b', '2..5'), ('d', '1..3'), ('a', 'eval:b+d'), ('n', '15..30')]),
     vrai_faux("Un motif compte ${{a}}$ allumettes à l'étape $1$, et on ajoute ${{b}}$ allumettes à"
               " chaque étape. Il compte ${{eval:a+(n-1)*b}}$ allumettes à l'étape ${{n}}$, donc"
               " ${{eval:2*(a+(n-1)*b)}}$ à l'étape ${{eval:2*n}}$.", False,
               ["Étape ${{eval:2*n}}$ : ${{a}} + {{eval:2*n-1}} \\times {{b}} = "
                + P('{{eval:a+(2*n-1)*b}}') + "$ allumettes, pas ${{eval:2*(a+(n-1)*b)}}$.",
                "Doubler le numéro de l'étape ne double pas le nombre d'allumettes : les ${{a}}$"
                " allumettes de l'étape $1$ ne sont comptées qu'une fois. Ce serait vrai seulement"
                " si l'étape $1$ comptait exactement l'ajout."],
               "Calcule l'étape ${{eval:2*n}}$ à partir de l'étape $1$, sans doubler.",
               [('b', '2..5'), ('d', '1..3'), ('a', 'eval:b+d'), ('n', '3..6')])],
    specs_vf(0, False, {'n': 10}) + specs_vf(1, False, {'b': 3, 'd': 1, 'n': 20})
    + specs_vf(2, False, {'b': 3, 'd': 2, 'n': 4}),
    "Vrai ou faux, trois affirmations fausses : n ajouts au lieu de n − 1 ; étape n = ajout × n"
    " quand l'étape 1 compte plus que l'ajout ; doubler le numéro double le nombre (valeurs tirées,"
    " étape 1 ≠ ajout)", cours=True))


# =============================================================================================
# Motifs évolutifs · Méthodes
# =============================================================================================

ENONCE_MOTIF = ("Un motif d'allumettes compte ${{a}}$ allumettes à l'étape $1$, et on ajoute ${{b}}$"
                " allumettes à chaque étape.")

ajouter('b-M6-methode-combien-d-ajouts', modele(
    "Méthode : combien d'ajouts jusqu'à l'étape n ?", N_MOT, POINT,
    [choix(ENONCE_MOTIF + " Pour trouver le nombre d'allumettes de l'étape ${{n}}$, combien de fois"
           " ajoute-t-on ${{b}}$ allumettes ?",
           "${{eval:n-1}}$ fois, aux ${{a}}$ allumettes de l'étape $1$",
           ["${{n}}$ fois, aux ${{a}}$ allumettes de l'étape $1$",
            "${{n}}$ fois, en partant de $0$ allumette",
            "Aucune fois : on multiplie ${{a}}$ par ${{n}}$"],
           ["L'étape $1$ est le départ ; un ajout mène à l'étape $2$, un deuxième à l'étape $3$…"
            " Jusqu'à l'étape ${{n}}$, on ajoute $" + P('{{eval:n-1}}') + "$ fois :"
            " ${{a}} + {{eval:n-1}} \\times {{b}} = {{eval:a+(n-1)*b}}$ allumettes.",
            "${{n}}$ ajouts, c'est un de trop : l'étape $1$ n'a pas d'ajout. Partir de $0$ oublie"
            " que l'étape $1$ compte ${{a}}$ allumettes, pas ${{b}}$. Multiplier ${{a}}$ par ${{n}}$"
            " recopie l'étape $1$ entière à chaque étape, alors qu'on n'ajoute que ${{b}}$"
            " allumettes."],
           "Compte les ajouts sur un petit exemple : de l'étape $1$ à l'étape $3$, combien"
           " d'ajouts ?",
           [('a', '5..9'), ('b', '2..4'), ('n', '20..60')])],
    specs_choix(0, 'n − 1 ajouts', ['n ajouts', 'n ajouts depuis 0', 'étape 1 × n'],
                {'a': 6, 'b': 3, 'n': 50}),
    "Choix de la démarche : n − 1 ajouts à l'étape 1 pour atteindre l'étape n (valeurs tirées,"
    " étape 1 > ajout ; pièges : n fois, n fois depuis 0, étape 1 × n)", delay=45))

ajouter('b-M7-methode-quelle-etape', modele(
    'Méthode : à quelle étape le motif compte-t-il N éléments ?', N_MOT, POINT,
    [choix(ENONCE_MOTIF + " Pour trouver l'étape qui compte ${{N}}$ allumettes, que faut-il faire ?",
           "Retirer ${{a}}$ de ${{N}}$, diviser par ${{b}}$, puis ajouter $1$",
           ["Diviser ${{N}}$ par ${{b}}$",
            "Retirer ${{a}}$ de ${{N}}$, et s'arrêter là",
            "Retirer ${{a}}$ de ${{N}}$, diviser par ${{b}}$, et s'arrêter là"],
           ["${{N}} - {{a}} = {{eval:N-a}}$ : ce sont les allumettes ajoutées après l'étape $1$.",
            "${{eval:N-a}} \\div {{b}} = {{eval:s-1}}$ : on a ajouté ${{eval:s-1}}$ fois. Avec"
            " l'étape $1$, c'est l'étape $" + P('{{s}}') + "$.",
            "Diviser ${{N}}$ par ${{b}}$ oublie que l'étape $1$ compte ${{a}}$ allumettes, pas"
            " ${{b}}$. ${{N}} - {{a}}$ est un nombre d'allumettes, pas un numéro d'étape. Sans"
            " ajouter $1$, on a le nombre d'ajouts, pas le numéro de l'étape."],
           "Combien d'allumettes ont été ajoutées après l'étape $1$ ? Combien d'ajouts cela fait-il ?",
           [('a', '5..9'), ('b', '2..4'), ('s', '15..40'), ('N', 'eval:a+(s-1)*b')])],
    specs_choix(0, 'retirer, diviser, + 1', ['N ÷ ajout', 'retirer seulement', 'sans + 1'],
                {'a': 6, 'b': 3, 's': 20}),
    "Choix de la démarche : étape = (N − étape 1) ÷ ajout + 1 (valeurs tirées, étape 1 > ajout ;"
    " pièges : N ÷ ajout, N − étape 1, oublier + 1)", delay=45))


# =============================================================================================
# Motifs répétitifs · Méthodes
# =============================================================================================

ajouter('b-M8-methode-forme-motif-repetitif', modele(
    "Méthode : la forme n° R d'un motif répétitif", N_MOT, POINT,
    [choix("Une frise répète toujours le même bloc de ${{b}}$ formes, dans le même ordre. Pour"
           " trouver la forme n° ${{R}}$, que faut-il faire ?",
           "Diviser ${{R}}$ par ${{b}}$ : le reste donne la place de la forme dans le bloc",
           ["Diviser ${{R}}$ par ${{b}}$ : le quotient donne la place de la forme dans le bloc",
            "Calculer ${{R}} - {{b}}$ : le résultat donne la place de la forme dans le bloc",
            "Calculer ${{R}} \\div {{b}}$ et l'arrondir : le résultat donne la place de la forme"
            " dans le bloc"],
           ["${{R}} = {{b}} \\times {{eval:floor(R/b)}} + {{eval:mod(R,b)}}$ : avant la forme"
            " n° ${{R}}$, il y a ${{eval:floor(R/b)}}$ blocs entiers, puis ${{eval:mod(R,b)}}$"
            " formes de plus. La forme n° ${{R}}$ est donc à la place $"
            + P('{{eval:mod(R,b)}}') + "$ du bloc.",
            "Le quotient compte les blocs entiers, pas la place dans le bloc. ${{R}} - {{b}}$ ne"
            " retire qu'un seul bloc. Arrondir ${{R}} \\div {{b}}$ perd le reste, qui est justement"
            " la réponse."],
           "Combien de blocs entiers avant la forme n° ${{R}}$ ? Combien de formes en plus ?",
           [('b', '3..6'), ('R', '40..99')], ['mod(R,b)!=0'])],
    specs_choix(0, 'le reste', ['le quotient', 'R − b', 'R ÷ b arrondi'], {'b': 4, 'R': 58}),
    "Choix de la démarche : le reste de la division de R par la longueur du bloc donne la place"
    " dans le bloc (valeurs tirées, reste non nul ; pièges : le quotient, R − b, R ÷ b arrondi)",
    delay=45))


# =============================================================================================
# Problèmes de motifs · Problèmes
# =============================================================================================

M1_TOIT = "Tu n'as compté que le carré : le toit demande encore deux allumettes."
M1_TROIS = ("Le toit ne demande que deux allumettes : sa base est le haut du carré, qui est déjà"
            " compté.")
M1_AJOUT = ("Cinq, c'est ce qu'on ajoute pour chaque nouvelle maison. Une maison seule a ses quatre"
            " murs et son toit.")
M_SIX = ("Tu as compté six allumettes par maison : chaque nouvelle maison prend un mur à la"
         " précédente, elle n'en demande que cinq.")
M_CINQ = ("Tu as compté cinq allumettes pour chaque maison, la première aussi : la première maison en"
          " demande six.")
M_TROP = ("Tu as ajouté cinq allumettes une fois de trop : la première maison en compte six, et on"
          " ajoute une maison de moins que le nombre de maisons.")

ajouter('b-P4-probleme-maisons-d-allumettes', modele(
    "Problème : les maisons d'allumettes", N_MOT, POINT,
    [saisies("Avec des allumettes, on construit une rangée de maisons accolées : chaque nouvelle"
             " maison partage un mur avec la précédente." + fig_maisons()
             + "\n\nPour $1$ maison, il faut $?$ allumettes.\n\n"
             "Pour $4$ maisons, il faut $?$ allumettes.\n\n"
             "Pour ${{n}}$ maisons, il faut $?$ allumettes.",
             [('{{eval:6}}', [E('{{eval:4}}', M1_TOIT, 'Toit oublié'),
                              E('{{eval:7}}', M1_TROIS, 'Toit de trois allumettes'),
                              E('{{eval:5}}', M1_AJOUT, "L'ajout pris pour la première")]),
              ('{{eval:21}}', [E('{{eval:24}}', M_SIX, '6 × 4'),
                               E('{{eval:20}}', M_CINQ, '5 × 4'),
                               E('{{eval:26}}', M_TROP, '6 + 4 × 5')]),
              ('{{eval:5*n+1}}', [E('{{eval:6*n}}', M_SIX, '6 × n'),
                                  E('{{eval:5*n}}', M_CINQ, '5 × n'),
                                  E('{{eval:5*n+6}}', M_TROP, '6 + n × 5')])],
             ["**La régularité.** Une maison seule demande $6$ allumettes : $4$ pour le carré, $2$"
              " pour le toit. Chaque nouvelle maison prend un mur à la précédente : on ajoute $5$"
              " allumettes.",
              "**Pour $4$ maisons.** On ajoute $3$ maisons à la première : $6 + 3 \\times 5 = "
              + P('21') + "$.",
              "**Pour ${{n}}$ maisons.** On ajoute ${{eval:n-1}}$ maisons à la première :"
              " $6 + {{eval:n-1}} \\times 5 = " + P('{{eval:5*n+1}}') + "$."],
             "Compte les allumettes d'une maison seule, puis celles qu'il faut pour chaque nouvelle"
             " maison.",
             [('n', '20..40')])],
    specs_cases(0, {'n': 25}, [6, 21, 126],
                [[(4, M1_TOIT), (7, M1_TROIS), (5, M1_AJOUT)],
                 [(24, M_SIX), (20, M_CINQ), (26, M_TROP)],
                 [(150, M_SIX), (125, M_CINQ), (131, M_TROP)]]),
    "Problème : maisons d'allumettes accolées (exemple du BO), 1, 4 et n maisons, 6 + (n − 1) × 5"
    " (n tiré de 20 à 40 ; erreurs prévues : toit oublié, toit de trois allumettes, l'ajout pris"
    " pour la première maison ; 6 × n, 5 × n, 6 + n × 5)", delay=120))

T_QUATRE = ("Tu as compté quatre places par table : quand deux tables se touchent, les places de ces"
            " côtés disparaissent.")
T_BOUTS = ("Tu as oublié les deux places des bouts : chaque table a une place en haut et une en bas,"
           " et il reste une place à chaque bout de la rangée.")
T_UNE = ("Tu as retiré une seule place là où deux tables se touchent : chacune des deux tables perd"
         " la place de ce côté, donc deux places disparaissent.")
N_QUATRE = ("Tu as compté quatre personnes par table : une fois accolées, les tables n'en ont plus que"
            " deux chacune, plus une à chaque bout de la rangée.")
N_BOUTS = ("Tu as oublié les deux personnes assises aux bouts : retire-les d'abord, puis compte deux"
           " personnes par table.")
N_AJOUT = ("Tu as ajouté les deux personnes des bouts au lieu de les retirer : elles s'assoient au"
           " bout d'une table déjà comptée.")

ajouter('b-P5-probleme-tables-accolees', modele(
    'Problème : les tables accolées', N_MOT, POINT,
    [saisies("Une table carrée accueille $4$ personnes, une de chaque côté. Pour un repas, on accole"
             " des tables en ligne, comme sur le dessin." + fig_tables()
             + "\n\nAvec ${{n}}$ tables, il y a $?$ places.\n\n"
             "Pour ${{N}}$ personnes, il faut $?$ tables.",
             [('{{eval:2*n+2}}', [E('{{eval:4*n}}', T_QUATRE, '4 × n'),
                                  E('{{eval:2*n}}', T_BOUTS, '2 × n'),
                                  E('{{eval:3*n+1}}', T_UNE, 'Une place retirée par jonction')]),
              ('{{t}}', [E('{{eval:N/4}}', N_QUATRE, 'N ÷ 4'),
                         E('{{eval:N/2}}', N_BOUTS, 'N ÷ 2'),
                         E('{{eval:(N+2)/2}}', N_AJOUT, '(N + 2) ÷ 2')])],
             ["**Les places.** Dans la rangée, chaque table garde une place en haut et une en bas :"
              " $2$ places par table. Il reste en plus une place à chaque bout de la rangée.",
              "**Avec ${{n}}$ tables** : $2 \\times {{n}} + 2 = " + P('{{eval:2*n+2}}')
              + "$ places.",
              "**Pour ${{N}}$ personnes** : on retire les $2$ personnes des bouts,"
              " ${{N}} - 2 = {{eval:N-2}}$, puis on compte $2$ personnes par table :"
              " ${{eval:N-2}} \\div 2 = " + P('{{t}}') + "$ tables."],
             "Regarde le dessin : combien de places garde chaque table dans la rangée ? Et aux deux"
             " bouts ?",
             [('n', '6..15'), ('k', '4..12'), ('t', 'eval:2*k+1'), ('N', 'eval:2*t+2')],
             ['n!=t'])],
    specs_cases(0, {'n': 8, 'k': 6}, [18, 13],
                [[(32, T_QUATRE), (16, T_BOUTS), (25, T_UNE)],
                 [(7, N_QUATRE), (14, N_BOUTS), (15, N_AJOUT)]]),
    "Problème : tables carrées accolées en ligne, 2 × n + 2 places, (N − 2) ÷ 2 tables (valeurs"
    " tirées ; erreurs prévues : 4 × n, 2 × n, une place retirée par jonction ; N ÷ 4, N ÷ 2,"
    " (N + 2) ÷ 2)", delay=90))


# ---------------------------------------------------------------------------------------------
# Vérification des plages, sur tous les tirages
# ---------------------------------------------------------------------------------------------


def verifier_plages():
    n_tirages = 0
    # C4 : les trois affirmations sont fausses sur tous les tirages
    for n in range(8, 16):
        assert n - 1 != n
        n_tirages += 1
    for b in range(2, 6):
        for d in range(1, 4):
            a = b + d
            for n in range(15, 31):
                assert b * n != a + (n - 1) * b, ('C4 v2', a, b, n)
                n_tirages += 1
            for n in range(3, 7):
                assert 2 * (a + (n - 1) * b) != a + (2 * n - 1) * b, ('C4 v3', a, b, n)
                n_tirages += 1
    # M6, M7 : aucun piège ne tombe juste par hasard
    for a in range(5, 10):
        for b in range(2, 5):
            for n in range(20, 61):
                juste = a + (n - 1) * b
                for faux in (a + n * b, n * b, a * n):
                    assert faux != juste, ('M6', a, b, n)
                n_tirages += 1
            for s in range(15, 41):
                N = a + (s - 1) * b
                assert N % b != 0 or N // b != s, ('M7 N ÷ b', a, b, s)
                assert N - a != s, ('M7 N − a', a, b, s)
                assert (N - a) // b != s, ('M7 sans + 1', a, b, s)
                n_tirages += 1
    # M8 : reste non nul ; quotient, R − b et R ÷ b arrondi ≠ reste
    for b in range(3, 7):
        for R in range(40, 100):
            if R % b == 0:
                continue
            r = R % b
            for faux in (R // b, R - b, round(R / b), R // b + 1):
                assert faux != r, ('M8', b, R)
            n_tirages += 1
    # P4 : aucune erreur prévue n'égale la bonne réponse
    assert 6 not in (4, 7, 5) and 21 not in (24, 20, 26)
    for n in range(20, 41):
        juste = 5 * n + 1
        for err in (6 * n, 5 * n, 5 * n + 6):
            assert err != juste, ('P4', n)
        assert juste < 10000
        n_tirages += 1
    # P5
    for n in range(6, 16):
        for k in range(4, 13):
            t = 2 * k + 1
            N = 2 * t + 2
            if n == t:
                continue
            juste1 = 2 * n + 2
            for err in (4 * n, 2 * n, 3 * n + 1):
                assert err != juste1, ('P5 c1', n)
            assert N % 4 == 0 and N % 2 == 0
            for err in (N // 4, N // 2, (N + 2) // 2):
                assert err != t, ('P5 c2', N)
            assert juste1 < 10000 and t < 10000
            n_tirages += 1
    return n_tirages


def sans_barre(x):
    """`\\'` des chaînes → apostrophe simple ; `\\n\\n` littéral → vrais sauts de ligne."""
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


print(verifier_plages(), 'tirages vérifiés (aucun piège ni erreur prévue = bonne réponse)')
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
