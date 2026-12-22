"""Écrit les 14 modèles neufs du chantier series-seconde-information (2de, « Mesurer une hausse ou une
baisse : l'information chiffrée ») dans scripts/questions/2-series-information/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-seconde-information-progress.md, section
« Lot des modèles : phase 0 », groupes A à E.

Formes (comme le lot series-seconde-calcul) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes et « proportion ou évolution ? » : choix simple (bonne proposition écrite en premier,
  index 0), sans calcul.
Aucune case d'écriture : les erreurs prévues sont les pièges des choix. Un coup de pouce par
variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-13).

Usage : python3 docs/wip/questions/series-seconde-information.py scripts/questions/2-series-information
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_EFF = 'Statistiques > Représenter des données > effectifs et fréquences'
N_POUR = 'Proportionnalité > Pourcentages > calculs de pourcentages'
N_COMP = 'Algèbre > Inégalités > comparaison et encadrement'
N_VAR = 'Proportionnalité > Évolutions > variations en pourcentage'
N_SUCC = 'Proportionnalité > Évolutions > évolutions successives et réciproque'
PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status):
    return {'description': desc, 'variationIndex': vi, 'variables': {},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, level, variations, specs, description, carte=False, delay=30):
    options = {'courseQuestion': True}
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
            'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
            'status': 'draft', 'options': options, 'shared': {}, 'variations': variations,
            'testSpecs': specs}


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def serie_vf(items, hint):
    """items = [(affirmation, vrai, steps)] → (variations, specs)."""
    variations, specs = [], []
    for k, (aff, vrai, steps) in enumerate(items):
        variations.append(vrai_faux(aff, vrai, steps, hint))
        specs += specs_vf(k, vrai)
    return variations, specs


def serie_choix(items, hint):
    """items = [(enonce, bonne, autres, steps, (juste, erreurs))] → (variations, specs)."""
    variations, specs = [], []
    for k, (enonce, bonne, autres, steps, (juste, erreurs)) in enumerate(items):
        variations.append(choix(enonce, bonne, autres, steps, hint))
        specs += specs_choix(k, juste, erreurs)
    return variations, specs


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# A. Proportions et pourcentages · Cours (2-375) et Méthodes (2-490)
# =============================================================================================

ajouter('C1-cours-carte-proportion', modele(
    "Cours : proportion d'une partie dans un tout", N_EFF, '2-375', 1,
    [carte_v(r"Qu'est-ce que la proportion d'une partie dans un tout ? Sous quelles formes"
             r" l'écrit-on ? Comment retrouver la partie, ou le tout ?",
             [r"Une partie de $n$ éléments dans un tout de $N$ éléments : la proportion est"
              r" $p=\dfrac{n}{N}$. Elle est comprise entre $0$ et $1$ (entre $0\,\%$ et $100\,\%$).",
              r"Trois écritures d'une même proportion : $\dfrac{3}{4}=0{,}75=75\,\%$.",
              r"La partie : $n=p\times N$. Le tout : $N=\dfrac{n}{p}$. Par exemple, $30\,\%$ des"
              r" élèves sont $60$ élèves : $N=\dfrac{60}{0{,}3}=200$ élèves.",
              r"Un pourcentage dit une **proportion** (« $30\,\%$ des élèves sont internes ») ou une"
              r" **évolution** (« les prix ont augmenté de $30\,\%$ »)."],
             'Pense à « partie sur tout ».')],
    [], 'Carte de cours : p = n/N, entre 0 et 1, trois écritures, n = pN, N = n/p, proportion ou'
    ' évolution', carte=True))

H_C2 = "Une proportion, c'est « partie sur tout ». Quel est le tout, quelle est la partie ?"
V_C2, S_C2 = serie_vf([
    (r"Vrai ou faux : une proportion peut dépasser $100\,\%$.", False,
     [r"La partie est contenue dans le tout : $n\leqslant N$, donc $p=\dfrac{n}{N}\leqslant1$,"
      r" c'est-à-dire $p\leqslant100\,\%$."]),
    (r"Vrai ou faux : $0{,}4=4\,\%$.", False,
     [r"$4\,\%=\dfrac{4}{100}=0{,}04$. Et $0{,}4=\dfrac{40}{100}=" + PRIM + r"{40\,\%}$."]),
    (r"Vrai ou faux : $12$ élèves sur $48$, c'est $25\,\%$ des élèves.", True,
     [r"$\dfrac{12}{48}=\dfrac{1}{4}=0{,}25=" + PRIM + r"{25\,\%}$."]),
    (r"Vrai ou faux : si $30\,\%$ des élèves d'un lycée sont $60$ élèves, alors le lycée compte"
     r" $200$ élèves.", True,
     [r"Le tout est $N=\dfrac{n}{p}=\dfrac{60}{0{,}3}=" + PRIM + r"{200}$ élèves."]),
    (r"Vrai ou faux : $\dfrac{3}{8}=37{,}5\,\%$.", True,
     [r"$\dfrac{3}{8}=3\div8=0{,}375=\dfrac{37{,}5}{100}=" + PRIM + r"{37{,}5\,\%}$."])],
    H_C2)
ajouter('C2-cours-vrai-faux-proportions', modele(
    'Cours : proportions, vrai ou faux', N_EFF, '2-375', 1, V_C2, S_C2,
    'Vrai ou faux : proportion > 100 %, 0,4 = 4 %, 12 sur 48 = 25 %, le tout à partir de 30 %,'
    ' 3/8 = 37,5 %'))

H_M1 = 'Que connaît-on : la partie, le tout, la proportion ? Lequel des trois cherche-t-on ?'
V_M1, S_M1 = serie_choix([
    (r"Dans un club, on connaît le nombre d'adhérents et le nombre d'adhérents de moins de $18$"
     r" ans. Pour obtenir la proportion d'adhérents de moins de $18$ ans, quel calcul fait-on ?",
     r"(nombre de moins de $18$ ans) $\div$ (nombre d'adhérents)",
     [r"(nombre d'adhérents) $\div$ (nombre de moins de $18$ ans)",
      r"(nombre d'adhérents) $-$ (nombre de moins de $18$ ans)",
      r"(nombre d'adhérents) $\times$ (nombre de moins de $18$ ans)"],
     [r"La proportion est « partie sur tout » : $p=\dfrac{n}{N}$, toujours entre $0$ et $1$."],
     ('partie ÷ tout', ['tout ÷ partie', 'différence', 'produit'])),
    (r"Un lycée compte $N$ élèves, dont une proportion $p$ sont internes. Pour obtenir le nombre"
     r" d'internes, quel calcul fait-on ?",
     r"$p\times N$",
     [r"$\dfrac{N}{p}$", r"$\dfrac{p}{N}$", r"$N-p$"],
     [r"La partie vaut la proportion du tout : " + p(r"n=p\times N") + r"."],
     ('p × N', ['N ÷ p', 'p ÷ N', 'N − p'])),
    (r"Dans un lycée, une proportion $p$ des élèves sont internes, et on connaît le nombre $n$"
     r" d'internes. Pour obtenir le nombre total d'élèves, quel calcul fait-on ?",
     r"$\dfrac{n}{p}$",
     [r"$p\times n$", r"$\dfrac{p}{n}$", r"$n+p$"],
     [r"De $n=p\times N$, on tire " + p(r"N=\dfrac{n}{p}") + r". Par exemple $60$ élèves pour"
      r" $30\,\%$ : $N=\dfrac{60}{0{,}3}=200$."],
     ('n ÷ p', ['p × n', 'p ÷ n', 'n + p'])),
    (r"Dans un lycée, $40\,\%$ des élèves sont internes, et $25\,\%$ des internes sont en"
     r" seconde. Pour obtenir la proportion des élèves du lycée qui sont des internes de seconde,"
     r" quel calcul fait-on ?",
     r"$0{,}4\times0{,}25$",
     [r"$40\,\%+25\,\%$", r"$40\,\%-25\,\%$", r"$\dfrac{0{,}25}{0{,}4}$"],
     [r"Les internes de seconde sont $25\,\%$ **des internes**, qui sont eux-mêmes $40\,\%$ des"
      r" élèves : on prend une proportion d'une proportion, on multiplie.",
      r"$0{,}4\times0{,}25=" + PRIM + r"{0{,}1}$, soit $10\,\%$ des élèves."],
     ('produit', ['somme', 'différence', 'quotient']))],
    H_M1)
ajouter('M1-methode-proportion-que-calcule-t-on', modele(
    'Méthode : proportion, partie ou tout, quel calcul', N_POUR, '2-490', 2, V_M1, S_M1,
    'Choisir le calcul : partie ÷ tout, p × N, n ÷ p, proportion de proportion = produit (pièges :'
    ' tout ÷ partie, p × n, ajouter les pourcentages)', delay=45))


# =============================================================================================
# B. Pourcentage de pourcentage · Cours, 2-364
# =============================================================================================

H_C3 = "On prend un pourcentage d'un pourcentage : ajoute-t-on, ou multiplie-t-on ?"
V_C3, S_C3 = serie_vf([
    (r"Vrai ou faux : $50\,\%$ de $40\,\%$, c'est $20\,\%$.", True,
     [r"$0{,}5\times0{,}4=0{,}2=" + PRIM + r"{20\,\%}$."]),
    (r"Vrai ou faux : $50\,\%$ de $40\,\%$, c'est $90\,\%$.", False,
     [r"On ne les ajoute pas : la moitié de $40\,\%$ est plus petite que $40\,\%$.",
      r"$0{,}5\times0{,}4=" + PRIM + r"{0{,}2}$, soit $20\,\%$."]),
    (r"Vrai ou faux : $10\,\%$ de $10\,\%$, c'est $1\,\%$.", True,
     [r"$0{,}1\times0{,}1=0{,}01=" + PRIM + r"{1\,\%}$."]),
    (r"Vrai ou faux : dans un lycée, $20\,\%$ des filles sont internes. Donc $20\,\%$ des élèves"
     r" du lycée sont des filles internes.", False,
     [r"Les $20\,\%$ portent sur **les filles**, pas sur tous les élèves.",
      r"Si les filles sont la moitié des élèves, les filles internes sont"
      r" $0{,}5\times0{,}2=0{,}1$, soit $" + PRIM + r"{10\,\%}$ des élèves."]),
    (r"Vrai ou faux : la proportion d'une partie d'une partie est le produit des deux"
     r" proportions.", True,
     [r"Si $A$ est une proportion $p_1$ du tout, et $B$ une proportion $p_2$ de $A$, alors $B$ est"
      r" la proportion " + p(r"p_1\times p_2") + r" du tout."])],
    H_C3)
ajouter('C3-cours-vrai-faux-pourcentage-de-pourcentage', modele(
    'Cours : pourcentage de pourcentage, vrai ou faux', N_POUR, '2-364', 1, V_C3, S_C3,
    'Vrai ou faux : 50 % de 40 % = 20 % (et non 90 %), 10 % de 10 % = 1 %, ensemble de référence,'
    ' proportion de proportion = produit'))


# =============================================================================================
# C. Comparer par une différence ou un rapport · Cours (2-425, 2-428), Méthodes (2-427)
# =============================================================================================

ajouter('C4-cours-carte-comparer-deux-nombres', modele(
    'Cours : comparer deux nombres par une différence ou un rapport', N_COMP, '2-425', 1,
    [carte_v(r"Comment comparer deux nombres $a$ et $b$ par leur différence ? Par leur rapport ?"
             r" Que dit chacune de ces comparaisons ?",
             [r"Par la différence : $a-b>0$ équivaut à $a>b$ ; $a-b<0$ équivaut à $a<b$.",
              r"Par le rapport, pour $a>0$ et $b>0$ : $\dfrac{a}{b}>1$ équivaut à $a>b$ ;"
              r" $\dfrac{a}{b}<1$ équivaut à $a<b$.",
              r"La différence dit « **combien de plus** » (variation additive) : $a-b=3$, $a$ vaut"
              r" $3$ de plus que $b$.",
              r"Le rapport dit « **combien de fois plus** » (variation multiplicative) :"
              r" $\dfrac{a}{b}=1{,}2$, $a$ vaut $1{,}2$ fois $b$, il est $20\,\%$ plus grand."],
             'Pense au signe d\'une différence, et à la position d\'un quotient par rapport à 1.')],
    [], 'Carte de cours : a − b > 0 ⇔ a > b ; a/b > 1 ⇔ a > b pour a, b > 0 ; « de plus » ou'
    ' « fois plus »', carte=True))

H_C5 = "La différence dit « combien de plus », le rapport « combien de fois plus »."
V_C5, S_C5 = serie_vf([
    (r"Vrai ou faux : $a-b=3$, donc $a$ est $3$ fois plus grand que $b$.", False,
     [r"La différence dit « combien de plus » : $a$ vaut $3$ **de plus** que $b$.",
      r"Par exemple $a=5$ et $b=2$ : $a-b=3$, mais $\dfrac{a}{b}=2{,}5$."]),
    (r"Vrai ou faux : $a$ et $b$ sont strictement positifs et $\dfrac{a}{b}=0{,}8$, donc $a<b$.",
     True,
     [r"Pour $b>0$, $\dfrac{a}{b}<1$ équivaut à $a<b$ : ici " + p(r"a=0{,}8\,b<b") + r"."]),
    (r"Vrai ou faux : $\dfrac{a}{b}>1$, donc $a>b$, quels que soient les réels $a$ et $b$"
     r" ($b\neq0$).", False,
     [r"Il faut $b>0$. Avec $a=-6$ et $b=-3$ : $\dfrac{a}{b}=2>1$, et pourtant $a<b$.",
      r"On ne compare par le rapport que des nombres strictement positifs."]),
    (r"Vrai ou faux : $\dfrac{a}{b}=1{,}5$ avec $a$ et $b$ strictement positifs, donc $a$ est"
     r" $50\,\%$ plus grand que $b$.", True,
     [r"$a=1{,}5\,b=b+0{,}5\,b$ : $a$ dépasse $b$ de $" + PRIM + r"{50\,\%}$ de $b$."]),
    (r"Vrai ou faux : $a-b<0$, donc $a<b$.", True,
     [r"Ajouter $b$ aux deux membres de $a-b<0$ donne " + p(r"a<b") + r"."])],
    H_C5)
ajouter('C5-cours-vrai-faux-comparer', modele(
    'Cours : comparer par une différence ou un rapport, vrai ou faux', N_COMP, '2-428', 1,
    V_C5, S_C5,
    'Vrai ou faux : différence ≠ « fois plus », rapport < 1, signe de b, rapport 1,5 = + 50 %,'
    ' différence négative'))

H_M2 = 'Que demande la question : « combien de plus », ou « combien de fois plus » ?'
DIFF = 'calculer la différence'
RAPP = 'calculer le rapport'
AUTRES_D = [RAPP, 'calculer la somme', 'calculer le produit']
AUTRES_R = [DIFF, 'calculer la somme', 'calculer le produit']
V_M2, S_M2 = serie_choix([
    (r"Deux forfaits de téléphone coûtent $A$ € et $B$ € par mois. On veut savoir combien"
     r" d'euros de plus coûte le forfait $A$. Quelle comparaison choisir ?",
     DIFF, AUTRES_D,
     [r"« Combien d'euros de plus » : c'est une variation additive, " + p('A-B') + r"."],
     ('différence', ['rapport', 'somme', 'produit'])),
    (r"La ville $A$ compte $a$ habitants, la ville $B$ en compte $b$. On veut savoir combien de"
     r" fois plus d'habitants compte $A$. Quelle comparaison choisir ?",
     RAPP, AUTRES_R,
     [r"« Combien de fois plus » : c'est une variation multiplicative, " + p(r'\dfrac{a}{b}')
      + r" (deux nombres strictement positifs)."],
     ('rapport', ['différence', 'somme', 'produit'])),
    (r"On veut comparer $\dfrac{7}{9}$ et $\dfrac{5}{6}$. Quelle comparaison choisir ?",
     DIFF, AUTRES_D,
     [r"Le signe de la différence se lit après réduction au même dénominateur :"
      r" $\dfrac{7}{9}-\dfrac{5}{6}=\dfrac{14-15}{18}=-\dfrac{1}{18}<0$, donc"
      r" " + p(r'\dfrac{7}{9}<\dfrac{5}{6}') + r"."],
     ('différence', ['rapport', 'somme', 'produit'])),
    (r"On veut comparer $3\times10^{8}$ et $4\times10^{9}$. Quelle comparaison choisir ?",
     RAPP, AUTRES_R,
     [r"Avec des puissances, le rapport se simplifie :"
      r" $\dfrac{4\times10^{9}}{3\times10^{8}}=\dfrac{40}{3}>1$, donc"
      r" " + p(r'4\times10^{9}>3\times10^{8}') + r", plus de $13$ fois plus grand."],
     ('rapport', ['différence', 'somme', 'produit'])),
    (r"Pour tout réel $x$, on veut comparer $x^2+9$ et $6x$. Quelle comparaison choisir ?",
     DIFF, AUTRES_D,
     [r"$6x$ peut être négatif ou nul : le rapport ne convient pas.",
      r"$x^2+9-6x=(x-3)^2\geqslant0$, donc " + p(r'x^2+9\geqslant6x') + r"."],
     ('différence', ['rapport (signe inconnu)', 'somme', 'produit']))],
    H_M2)
ajouter('M2-methode-difference-ou-rapport', modele(
    'Méthode : comparer par une différence ou par un rapport', N_COMP, '2-427', 2, V_M2, S_M2,
    'Choisir la comparaison : « de plus » → différence, « fois plus » → rapport, fractions →'
    ' différence, puissances → rapport, x² + 9 et 6x → différence (pièges : l\'autre comparaison,'
    ' somme, produit)', delay=45))


# =============================================================================================
# D. Variation absolue, coefficient multiplicateur, taux · Cours (2-366, 2-367), Méthodes (2-377)
# =============================================================================================

ajouter('C6-cours-carte-evolution-d-une-grandeur', modele(
    "Cours : évolution d'une grandeur, variation absolue, coefficient, taux", N_VAR, '2-366', 1,
    [carte_v(r"Une grandeur passe de $V_1$ à $V_2$. Quelle est sa variation absolue ? Son"
             r" coefficient multiplicateur ? Son taux d'évolution ? Quel lien entre les deux"
             r" derniers ?",
             [r"Variation absolue : $V_2-V_1$ (en unités de la grandeur).",
              r"Coefficient multiplicateur : $c=\dfrac{V_2}{V_1}$, de sorte que $V_2=c\times V_1$.",
              r"Taux d'évolution : $t=\dfrac{V_2-V_1}{V_1}$, et $c=1+t$.",
              r"Augmenter de $5\,\%$, c'est multiplier par $1{,}05$ ; diminuer de $5\,\%$, c'est"
              r" multiplier par $0{,}95$. Hausse si $c>1$, baisse si $c<1$."],
             'Une différence, un quotient, puis le quotient de la différence par la valeur de'
             ' départ.')],
    [], 'Carte de cours : V₂ − V₁, c = V₂/V₁, t = (V₂ − V₁)/V₁, c = 1 + t, ± 5 % = × 1,05 ou'
    ' × 0,95', carte=True))

H_C7 = "Le coefficient multiplicateur vaut 1 + t, où t est le taux écrit en nombre décimal."
V_C7, S_C7 = serie_vf([
    (r"Vrai ou faux : une hausse de $150\,\%$ multiplie la grandeur par $2{,}5$.", True,
     [r"$c=1+t=1+1{,}5=" + PRIM + r"{2{,}5}$."]),
    (r"Vrai ou faux : une grandeur positive peut baisser de $120\,\%$.", False,
     [r"Le coefficient serait $1-1{,}2=-0{,}2<0$ : la grandeur deviendrait négative.",
      r"Une baisse ne dépasse jamais $100\,\%$ (et $-100\,\%$, c'est tomber à $0$)."]),
    (r"Vrai ou faux : multiplier une grandeur par $0{,}3$, c'est la faire baisser de $30\,\%$.",
     False,
     [r"$c=0{,}3$ donne $t=c-1=-0{,}7$ : c'est une baisse de $" + PRIM + r"{70\,\%}$.",
      r"Baisser de $30\,\%$, c'est multiplier par $0{,}7$."]),
    (r"Vrai ou faux : un taux d'évolution de $-20\,\%$ correspond au coefficient multiplicateur"
     r" $0{,}8$.", True,
     [r"$c=1+t=1-0{,}2=" + PRIM + r"{0{,}8}$."]),
    (r"Vrai ou faux : doubler une grandeur, c'est l'augmenter de $200\,\%$.", False,
     [r"Doubler, c'est multiplier par $2$ : $t=2-1=1$, soit une hausse de $" + PRIM
      + r"{100\,\%}$.",
      r"Une hausse de $200\,\%$ multiplie par $3$ : elle triple la grandeur."])],
    H_C7)
ajouter('C7-cours-vrai-faux-coefficient-et-taux', modele(
    'Cours : coefficient multiplicateur et taux, vrai ou faux', N_VAR, '2-366', 1, V_C7, S_C7,
    'Vrai ou faux : + 150 % = × 2,5, baisse de 120 %, × 0,3 ≠ − 30 %, − 20 % = × 0,8, doubler ='
    ' + 100 %'))

H_C8 = ("Le pourcentage compare-t-il une partie à un tout, ou une valeur à une valeur d'avant ?")
PROP = "une proportion : une partie comparée à un tout"
EVOL = "une évolution : une valeur comparée à sa valeur d'avant"


def c8(phrase, est_prop, explication):
    bonne, autre = (PROP, EVOL) if est_prop else (EVOL, PROP)
    return (r"« " + phrase + r" » Dans cette phrase, le pourcentage exprime :", bonne, [autre],
            [explication], ('proportion' if est_prop else 'évolution',
                            ['évolution' if est_prop else 'proportion']))


V_C8, S_C8 = serie_choix([
    c8(r"$30\,\%$ des élèves du lycée sont internes.", True,
       r"Les internes (la partie) sont comparés à tous les élèves (le tout) : c'est une"
       r" **proportion**."),
    c8(r"Les prix ont augmenté de $3\,\%$ en un an.", False,
       r"Les prix de cette année sont comparés à ceux de l'an dernier : c'est une **évolution**."),
    c8(r"La part des filles dans le club est de $52\,\%$.", True,
       r"Les filles (la partie) sont comparées à tous les adhérents (le tout) : c'est une"
       r" **proportion**."),
    c8(r"Le nombre d'abonnés de la chaîne a baissé de $12\,\%$.", False,
       r"Le nombre d'abonnés est comparé à sa valeur d'avant : c'est une **évolution**.")],
    H_C8)
ajouter('C8-cours-proportion-ou-evolution', modele(
    'Cours : un pourcentage, proportion ou évolution', N_VAR, '2-367', 1, V_C8, S_C8,
    'Choisir : le pourcentage exprime-t-il une proportion (partie / tout) ou une évolution (avant /'
    ' après) ? Quatre phrases'))

H_M3 = 'Que connaît-on : la valeur de départ, la valeur d\'arrivée, le taux ? Que cherche-t-on ?'
V_M3, S_M3 = serie_choix([
    (r"Un prix $V_1$ augmente de $t\,\%$. Pour obtenir le nouveau prix $V_2$, quel calcul"
     r" fait-on ?",
     r"$V_1\times\left(1+\dfrac{t}{100}\right)$",
     [r"$V_1+t$", r"$V_1\times\dfrac{t}{100}$", r"$V_1\div\left(1+\dfrac{t}{100}\right)$"],
     [r"Augmenter de $t\,\%$, c'est multiplier par le coefficient $1+\dfrac{t}{100}$ :"
      r" " + p(r"V_2=V_1\times\left(1+\dfrac{t}{100}\right)") + r"."],
     ('× (1 + t/100)', ['+ t', 'la hausse seule', 'diviser'])),
    (r"Après une baisse de $t\,\%$, un article coûte $V_2$. Pour retrouver son prix de départ"
     r" $V_1$, quel calcul fait-on ?",
     r"$V_2\div\left(1-\dfrac{t}{100}\right)$",
     [r"$V_2\times\left(1+\dfrac{t}{100}\right)$", r"$V_2\times\left(1-\dfrac{t}{100}\right)$",
      r"$V_2+t$"],
     [r"$V_2=V_1\times\left(1-\dfrac{t}{100}\right)$ : on divise par le coefficient,"
      r" " + p(r"V_1=V_2\div\left(1-\dfrac{t}{100}\right)") + r".",
      r"Ajouter $t\,\%$ au prix d'arrivée ne ramène pas au départ : les $t\,\%$ portaient sur"
      r" $V_1$, pas sur $V_2$."],
     ('diviser par le coefficient', ['ajouter t %', 'multiplier', '+ t'])),
    (r"Un prix passe de $V_1$ à $V_2$. Pour obtenir son taux d'évolution, quel calcul fait-on ?",
     r"$\dfrac{V_2-V_1}{V_1}$",
     [r"$V_2-V_1$", r"$\dfrac{V_2-V_1}{V_2}$", r"$\dfrac{V_2}{V_1}$"],
     [r"Le taux est la variation absolue rapportée à la valeur **de départ** :"
      r" " + p(r"t=\dfrac{V_2-V_1}{V_1}") + r".",
      r"$V_2-V_1$ est la variation absolue, $\dfrac{V_2}{V_1}$ le coefficient multiplicateur."],
     ('(V₂ − V₁)/V₁', ['variation absolue', 'diviser par V₂', 'coefficient'])),
    (r"Le prix d'un article a doublé. Quel est son taux d'évolution ?",
     r"$+100\,\%$",
     [r"$+200\,\%$", r"$+2\,\%$", r"$+50\,\%$"],
     [r"Doubler, c'est multiplier par $2$ : $t=c-1=2-1=1$, soit " + p(r"+100\,\%") + r"."],
     ('+ 100 %', ['+ 200 %', '+ 2 %', '+ 50 %']))],
    H_M3)
ajouter('M3-methode-evolution-quel-calcul', modele(
    'Méthode : évolution en pourcentage, quel calcul', N_VAR, '2-377', 2, V_M3, S_M3,
    'Choisir le calcul : V₁ × (1 + t), V₂ ÷ (1 − t), (V₂ − V₁)/V₁, doubler = + 100 % (pièges :'
    ' ajouter t, multiplier au lieu de diviser, diviser par V₂)', delay=45))


# =============================================================================================
# E. Évolutions successives et réciproque · Cours (2-368, 2-378), Méthodes (2-379)
# =============================================================================================

ajouter('C9-cours-carte-evolutions-successives', modele(
    'Cours : évolutions successives et évolution réciproque', N_SUCC, '2-368', 1,
    [carte_v(r"Une grandeur subit deux évolutions de coefficients $c_1$ puis $c_2$. Quel est le"
             r" coefficient global ? Quelle évolution la ramène à sa valeur de départ ?",
             [r"Coefficient global : $c=c_1\times c_2$ (on multiplie, on n'ajoute pas les taux).",
              r"Évolution réciproque d'une évolution de coefficient $c$ : coefficient"
              r" $\dfrac{1}{c}$.",
              r"$+10\,\%$ puis $-10\,\%$ : $1{,}1\times0{,}9=0{,}99$, soit $-1\,\%$ : on ne revient"
              r" pas au départ.",
              r"$-20\,\%$ se compense par $+25\,\%$, car $\dfrac{1}{0{,}8}=1{,}25$."],
             'Pense aux coefficients multiplicateurs.')],
    [], 'Carte de cours : coefficient global = produit, réciproque = inverse, + 10 % puis − 10 % ='
    ' − 1 %, − 20 % compensé par + 25 %', carte=True))

H_C10 = 'Écris le coefficient multiplicateur de chaque évolution.'
V_C10, S_C10 = serie_vf([
    (r"Vrai ou faux : augmenter de $10\,\%$ puis de $20\,\%$, c'est augmenter de $30\,\%$.",
     False,
     [r"$1{,}1\times1{,}2=1{,}32$ : c'est une hausse de $" + PRIM + r"{32\,\%}$."]),
    (r"Vrai ou faux : augmenter de $50\,\%$ puis baisser de $50\,\%$ ramène à la valeur de"
     r" départ.", False,
     [r"$1{,}5\times0{,}5=0{,}75$ : c'est une baisse de $" + PRIM + r"{25\,\%}$."]),
    (r"Vrai ou faux : baisser de $20\,\%$ puis augmenter de $25\,\%$ ramène à la valeur de"
     r" départ.", True,
     [r"$0{,}8\times1{,}25=" + PRIM + r"{1}$ : la grandeur reprend sa valeur de départ."]),
    (r"Vrai ou faux : le coefficient multiplicateur de deux évolutions successives est le"
     r" produit de leurs coefficients.", True,
     [r"$V_2=c_1V_1$ puis $V_3=c_2V_2=" + PRIM + r"{c_1c_2}\,V_1$."]),
    (r"Vrai ou faux : après une hausse de $10\,\%$, une baisse de $10\,\%$ ramène à la valeur de"
     r" départ.", False,
     [r"$1{,}1\times0{,}9=0{,}99$ : on perd $1\,\%$.",
      r"L'évolution réciproque a pour coefficient $\dfrac{1}{1{,}1}\approx0{,}909$ : une baisse"
      r" d'environ $" + PRIM + r"{9{,}1\,\%}$."])],
    H_C10)
ajouter('C10-cours-vrai-faux-evolutions-successives', modele(
    'Cours : évolutions successives, vrai ou faux', N_SUCC, '2-378', 1, V_C10, S_C10,
    'Vrai ou faux : + 10 % puis + 20 % ≠ + 30 %, + 50 % puis − 50 %, − 20 % puis + 25 %, produit'
    ' des coefficients, réciproque de + 10 %'))

H_M4 = 'Écris chaque évolution par son coefficient multiplicateur.'
V_M4, S_M4 = serie_choix([
    (r"Un prix augmente de $a\,\%$ puis baisse de $b\,\%$. Pour obtenir le taux d'évolution"
     r" global, que fait-on ?",
     r"multiplier les coefficients $\left(1+\dfrac{a}{100}\right)\left(1-\dfrac{b}{100}\right)$,"
     r" puis retrancher $1$",
     [r"calculer $a-b$", r"calculer $a+b$",
      r"multiplier les taux : $\dfrac{a}{100}\times\dfrac{b}{100}$"],
     [r"Les évolutions s'enchaînent : les coefficients se multiplient, le taux global est"
      r" " + p(r"c_1c_2-1") + r"."],
     ('produit des coefficients', ['a − b', 'a + b', 'produit des taux'])),
    (r"Un prix a augmenté de $t\,\%$. Pour obtenir le taux qui le ramène à sa valeur de départ,"
     r" que fait-on ?",
     r"calculer l'inverse du coefficient, $\dfrac{1}{1+\dfrac{t}{100}}$, puis retrancher $1$",
     [r"prendre l'opposé du taux : $-t\,\%$", r"calculer $1-\dfrac{t}{100}$",
      r"diviser le taux par $2$"],
     [r"Le coefficient réciproque est " + p(r"\dfrac{1}{c}") + r" : $c\times\dfrac{1}{c}=1$.",
      r"L'opposé du taux ne convient pas : $+10\,\%$ puis $-10\,\%$ donne $-1\,\%$."],
     ('inverse du coefficient', ['opposé du taux', '1 − t', 'moitié'])),
    (r"Une grandeur augmente de $t\,\%$ par an pendant $n$ ans. Pour obtenir le coefficient"
     r" multiplicateur global, que fait-on ?",
     r"élever le coefficient à la puissance $n$ : $\left(1+\dfrac{t}{100}\right)^n$",
     [r"multiplier le taux par $n$ : $1+\dfrac{n\times t}{100}$",
      r"multiplier le coefficient par $n$ : $n\left(1+\dfrac{t}{100}\right)$",
      r"ajouter $n$ au coefficient"],
     [r"$n$ évolutions de même coefficient $c$ : le coefficient global est"
      r" $c\times c\times\cdots\times c=" + PRIM + r"{c^n}$."],
     ('cⁿ', ['n × t', 'n × c', 'c + n'])),
    (r"Un prix évolue deux fois ; on connaît le coefficient $c_1$ de la première évolution et le"
     r" coefficient global $c$. Pour obtenir le coefficient $c_2$ de la seconde, que fait-on ?",
     r"diviser : $c_2=\dfrac{c}{c_1}$",
     [r"soustraire : $c_2=c-c_1$", r"multiplier : $c_2=c\times c_1$",
      r"soustraire les taux : $t_2=t-t_1$"],
     [r"$c=c_1\times c_2$, donc " + p(r"c_2=\dfrac{c}{c_1}") + r"."],
     ('c ÷ c₁', ['c − c₁', 'c × c₁', 'différence des taux']))],
    H_M4)
ajouter('M4-methode-evolutions-successives', modele(
    'Méthode : évolutions successives et réciproque, quelle démarche', N_SUCC, '2-379', 2,
    V_M4, S_M4,
    'Choisir la démarche : produit des coefficients, inverse du coefficient, cⁿ, c ÷ c₁ (pièges :'
    ' ajouter les taux, l\'opposé du taux, n × t)', delay=45))


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
