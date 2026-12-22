"""Écrit les 11 modèles neufs du chantier series-seconde-arithmetique (2de, « Raisonner sur les
entiers : multiples et diviseurs ») dans scripts/questions/2-series-arithmetique/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-seconde-arithmetique-progress.md,
section « Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-3e-thales) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), sans calcul.
Aucune case d'écriture : les erreurs prévues sont les pièges des choix. Un coup de pouce par
variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-13).

Usage : python3 docs/wip/questions/series-seconde-arithmetique.py scripts/questions/2-series-arithmetique
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_MULT = 'Arithmétique > Divisibilité > multiples et diviseurs'
N_PAIR = 'Arithmétique > Divisibilité > pair ou impair'
N_PROP = 'Logique > Proposition mathématique'
N_QUANT = 'Logique > Quantificateurs et négation > pour tout, il existe'
N_IMPL = 'Logique > Implication et équivalence'
N_RAIS = 'Logique > Raisonnements > contre-exemple'
PRIM = r'\textcolor{{{color:primary.0}}}'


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
# A. Multiples et diviseurs · Cours
# =============================================================================================

# C1 — carte « Multiples et diviseurs », 2-236
ajouter('C1-cours-carte-multiples-et-diviseurs', modele(
    'Cours : multiple et diviseur d\'un entier, la définition', N_MULT, '2-236', 1,
    [carte_v(r'Soit $a$ et $b$ deux entiers. Que veut dire « $a$ est un multiple de $b$ » ?'
             r' Comment le dit-on autrement ?',
             [r'$a$ est un **multiple** de $b$ s\'il existe un **entier** $k$ tel que $a=kb$.'
              r' On dit aussi que $b$ est un **diviseur** de $a$, ou que $b$ **divise** $a$.',
              r'Pour $b\neq0$ : c\'est dire que le reste de la division euclidienne de $a$ par $b$'
              r' est nul.',
              r'Les entiers naturels forment $\mathbb{N}=\{0;1;2;\ldots\}$, les entiers relatifs'
              r' $\mathbb{Z}=\{\ldots;-2;-1;0;1;2;\ldots\}$ : $-12=(-3)\times4$ est un multiple de $4$.',
              r'$0=0\times b$ : $0$ est un multiple de tout entier.',
              r'Les diviseurs vont par **paires** : $36=4\times9$, donc $4$ et $9$ sont deux'
              r' diviseurs de $36$.'],
             'Pense à une multiplication par un entier.')],
    [], 'Carte de cours : a = kb avec k entier, diviseur, divise, reste nul, ℕ et ℤ, 0 multiple'
    ' de tout entier, diviseurs par paires', carte=True))

# C2 — vrai ou faux sur les multiples, 2-418
V_C2, S_C2 = serie_vf([
    (r'$0$ est un multiple de $7$.', True,
     [r'$0=0\times7$, et $0$ est un entier.', r'$0$ est un multiple de tout entier.']),
    (r'$1$ divise tout entier.', True,
     [r'Pour tout entier $a$, $a=a\times1$, avec $a$ entier.',
      r'Donc tout entier est un multiple de $1$ : $1$ divise tout entier.']),
    (r'$-12$ est un multiple de $4$.', True,
     [r'$-12=(-3)\times4$, et $-3$ est un entier (relatif).',
      r'Les multiples de $4$ sont aussi négatifs : $\ldots;-8;-4;0;4;8;\ldots$']),
    (r'Si $a$ est un multiple de $b$, alors $b$ est un multiple de $a$.', False,
     [r'$12$ est un multiple de $4$ ($12=3\times4$), mais $4$ n\'est pas un multiple de $12$.',
      r'C\'est l\'inverse : si $a$ est un multiple de $b$, alors $b$ est un **diviseur** de $a$.']),
    (r'$7$ est un diviseur de $7$.', True,
     [r'$7=1\times7$, avec $1$ entier.', r'Tout entier est un diviseur de lui-même.']),
    (r'$2{,}5\times4=10$, donc $10$ est un multiple de $2{,}5$.', False,
     [r'Multiple et diviseur ne se disent que pour des **entiers** : $a=kb$ avec $a$, $b$ et $k$'
      r' entiers.',
      r'$2{,}5$ n\'est pas un entier : on ne dit pas que $10$ est un multiple de $2{,}5$.'])],
    'Reviens à la définition : $a$ est un multiple de $b$ s\'il existe un entier $k$ tel que $a=kb$.')
ajouter('C2-cours-vrai-faux-multiples-et-diviseurs', modele(
    'Cours : vrai ou faux sur les multiples et les diviseurs', N_MULT, '2-418', 1, V_C2, S_C2,
    'Vrai ou faux : 0 multiple de 7, 1 divise tout, −12 multiple de 4, multiple ≠ diviseur,'
    ' 7 divise 7, pas de multiple d\'un décimal'))


# =============================================================================================
# B. Multiples et diviseurs · Méthodes, 2-236
# =============================================================================================

H_M1 = 'Prouver « est un multiple » : une écriture $k\\times b$ ; prouver « n\'est pas » : un reste non nul.'
V_M1, S_M1 = serie_choix([
    (r'Pour tout entier $n$, on veut montrer que $6n+15$ est un multiple de $3$. Quelle démarche'
     r' choisir ?',
     r'factoriser : $6n+15=3\times(2n+5)$, et $2n+5$ est un entier',
     [r'vérifier pour $n=0$, $n=1$ et $n=2$',
      r'poser la division de $6n+15$ par $3$ pour une valeur de $n$',
      r'vérifier que $6$ et $15$ se terminent par un chiffre pair'],
     [r'Il faut une preuve **pour tout** entier $n$ : quelques valeurs ne suffisent pas.',
      r'On écrit $6n+15=' + PRIM + r'{3\times(2n+5)}$ ; $2n+5$ est un entier, donc $6n+15$ est'
      r' un multiple de $3$.'],
     ('factoriser par 3', ['quelques valeurs', 'une seule valeur', 'chiffre des unités'])),
    (r'On veut savoir si $1\,001$ est un multiple de $7$. Quelle démarche choisir ?',
     r'poser la division euclidienne de $1\,001$ par $7$ et regarder si le reste est nul',
     [r'regarder si le chiffre des unités est $7$',
      r'additionner les chiffres et regarder si la somme est un multiple de $7$',
      r'chercher les diviseurs de $7$'],
     [r'Il n\'y a pas de critère simple de divisibilité par $7$ : on pose la division.',
      r'$1\,001=7\times143+0$ : le reste est ' + r'$' + PRIM + r'{0}$, donc $1\,001$ est un multiple'
      r' de $7$.'],
     ('division euclidienne', ['chiffre des unités', 'somme des chiffres', 'diviseurs de 7'])),
    (r'On veut montrer que $100$ n\'est **pas** un multiple de $7$. Quelle démarche choisir ?',
     r'poser la division euclidienne : $100=7\times14+2$, le reste n\'est pas nul',
     [r'remarquer que $100$ n\'est pas dans la table de $7$ jusqu\'à $7\times10$',
      r'remarquer que $100$ est pair et $7$ impair',
      r'remarquer que $100$ ne se termine pas par $7$'],
     [r'$100=7\times14+2$ avec $0\leqslant2<7$ : le reste $' + PRIM + r'{2}$ n\'est pas nul.',
      r'Donc $100$ n\'est pas un multiple de $7$. Les autres arguments ne prouvent rien : $14$ est'
      r' pair et multiple de $7$.'],
     ('reste non nul', ['table jusqu\'à 10', 'parité', 'chiffre des unités'])),
    (r'On veut trouver **tous** les diviseurs de $84$. Quelle démarche choisir ?',
     r'tester les entiers de $1$ à $9$ (car $10^2>84$), et noter chaque diviseur avec son'
     r' associé : $84=1\times84=2\times42=\ldots$',
     [r'tester les entiers de $1$ à $42$, la moitié de $84$',
      r'tester les entiers de $1$ à $9$ et noter seulement ceux qui divisent $84$',
      r'écrire les multiples de $84$'],
     [r'Les diviseurs vont par paires $d\times d\'$ ; dans chaque paire, le plus petit vérifie'
      r' $d\times d\leqslant84$, donc $d\leqslant9$ ($10^2=100>84$).',
      r'$84=1\times84=2\times42=3\times28=4\times21=6\times14=7\times12$ : $' + PRIM
      + r'{12}$ diviseurs.'],
     ('par paires jusqu\'à 9', ['jusqu\'à 42', 'sans les associés', 'multiples']))],
    H_M1)
ajouter('M1-methode-prouver-multiple-ou-non', modele(
    'Méthode : choisir comment prouver qu\'un entier est, ou n\'est pas, un multiple', N_MULT,
    '2-236', 2, V_M1, S_M1,
    'Choisir la démarche : factoriser, division euclidienne, reste non nul, diviseurs par paires'
    ' (pièges : quelques valeurs, jusqu\'à n/2, oublier l\'associé)', delay=45))


# =============================================================================================
# C. Pair, impair · Cours, 2-419
# =============================================================================================

ajouter('C3-cours-carte-pair-impair', modele(
    'Cours : entier pair, entier impair, la définition', N_PAIR, '2-419', 1,
    [carte_v(r'Que veut dire « l\'entier $n$ est pair » ? « impair » ? Que sait-on de la somme et'
             r' du produit d\'entiers pairs ou impairs ?',
             [r'$n$ est **pair** s\'il existe un entier $k$ tel que $n=2k$ ; **impair** s\'il existe'
              r' un entier $k$ tel que $n=2k+1$.',
              r'De deux entiers consécutifs $n$ et $n+1$, l\'un est pair, l\'autre impair.',
              r'pair $+$ pair et impair $+$ impair sont pairs ; pair $+$ impair est impair.',
              r'pair $\times$ n\'importe quel entier est pair ; impair $\times$ impair est impair.'],
             'Pense à la table de $2$.')],
    [], 'Carte de cours : n = 2k, n = 2k + 1, entiers consécutifs, parité d\'une somme et d\'un'
    ' produit', carte=True))

V_C4, S_C4 = serie_vf([
    (r'La somme de deux entiers impairs est impaire.', False,
     [r'$(2k+1)+(2m+1)=2k+2m+2=2(k+m+1)$, avec $k+m+1$ entier.',
      r'La somme de deux impairs est **paire** : $3+5=8$.']),
    (r'Le produit d\'un entier pair par n\'importe quel entier est pair.', True,
     [r'$2k\times m=2(km)$, avec $km$ entier.', r'Par exemple $4\times7=28$.']),
    (r'Pour tout entier $n$, $n(n+1)$ est pair.', True,
     [r'$n$ et $n+1$ sont consécutifs : l\'un des deux est pair.',
      r'Le produit d\'un pair par un entier est pair.']),
    (r'Pour tout entier $k$, $2k+1$ est impair.', True,
     [r'C\'est la définition : $n$ est impair s\'il existe un entier $k$ tel que $n=2k+1$.',
      r'Par exemple $k=4$ donne $9$.']),
    (r'Pour tout entier $n$, $3n$ est impair.', False,
     [r'Contre-exemple : pour $n=2$, $3n=6$ est pair.',
      r'$3n$ a la parité de $n$ : pair si $n$ est pair.'])],
    'Écris les entiers sous la forme $2k$ ou $2k+1$, ou essaie un exemple.')
ajouter('C4-cours-vrai-faux-pair-impair', modele(
    'Cours : vrai ou faux sur les entiers pairs et impairs', N_PAIR, '2-419', 1, V_C4, S_C4,
    'Vrai ou faux : impair + impair, pair × entier, n(n + 1), 2k + 1, 3n'))


# =============================================================================================
# D. Propositions · Cours, 2-208
# =============================================================================================

ajouter('C5-cours-carte-proposition-mathematique', modele(
    'Cours : ce qu\'est une proposition mathématique', N_PROP, '2-208', 1,
    [carte_v(r'Qu\'est-ce qu\'une proposition mathématique ? Comment écrit-on « $n$ est pair » avec'
             r' une variable ?',
             [r'Une **proposition** est une phrase dont on peut dire si elle est **vraie** ou'
              r' **fausse** : « $7$ est pair » (fausse), « $2+3=5$ » (vraie).',
              r'« $3x+1$ » (une expression) ou « résoudre $2x=4$ » (une consigne) ne sont pas des'
              r' propositions.',
              r'Une lettre peut désigner une **variable** : « soit $n$ un entier ». La proposition'
              r' « $n$ est pair » est alors vraie ou fausse selon $n$.',
              r'« $n$ est pair » s\'écrit : « il existe un entier $k$ tel que $n=2k$ ».'],
             'Une proposition se juge : vraie ou fausse.')],
    [], 'Carte de cours : phrase vraie ou fausse, expression et consigne n\'en sont pas, variable,'
    ' « n est pair » écrit avec « il existe »', carte=True))


# =============================================================================================
# E. Pour tout, il existe, négation · Cours
# =============================================================================================

ajouter('C6-cours-carte-pour-tout-il-existe-negation', modele(
    'Cours : pour tout, il existe, et leur négation', N_QUANT, '2-215', 1,
    [carte_v(r'Quand une proposition « pour tout $x$, … » est-elle vraie ? Et « il existe $x$ tel'
             r' que … » ? Comment les nier ?',
             [r'« **Pour tout** $x$, … » est vraie si elle l\'est pour **chaque** $x$ ; elle est'
              r' fausse dès qu\'**un** $x$ la met en défaut : c\'est un **contre-exemple**.',
              r'« **Il existe** $x$ tel que … » est vraie dès qu\'**un** $x$ convient.',
              r'Négation de $x>a$ : $x\leqslant a$. Négation de « $n$ est pair » : « $n$ est'
              r' impair ».',
              r'La négation de « pour tout $x$, P » est « il existe $x$ tel que non P ».'],
             'Combien d\'exemples faut-il pour chacune ?')],
    [], 'Carte de cours : pour tout, il existe, contre-exemple, négation de x > a, de « pair »,'
    ' de « pour tout »', carte=True))

V_C7, S_C7 = serie_vf([
    (r'Pour montrer qu\'une proposition « pour tout $x$, … » est fausse, un contre-exemple suffit.',
     True,
     [r'Elle affirme quelque chose pour **chaque** $x$ : un seul $x$ qui la met en défaut suffit.',
      r'« Pour tout réel $x$, $x^2>0$ » est fausse : $x=0$ donne $0^2=0$.']),
    (r'Pour montrer qu\'une proposition « pour tout entier $n$, … » est vraie, il suffit de la'
     r' vérifier pour cinq entiers.', False,
     [r'Cinq exemples ne disent rien des autres entiers : il faut une démonstration générale.',
      r'$n^2+n+41$ est premier pour $n=0$, $1$, …, $39$, mais pas pour $n=40$.']),
    (r'Pour montrer qu\'une proposition « il existe $x$ tel que … » est vraie, un exemple suffit.',
     True,
     [r'Elle affirme qu\'**au moins un** $x$ convient : il suffit d\'en donner un.',
      r'« Il existe un entier $n$ tel que $n^2=2n$ » : $n=2$ convient.']),
    (r'La négation de $x<3$ est $x>3$.', False,
     [r'Le contraire de $x<3$ est $x\geqslant3$ : il ne faut pas oublier $x=3$.',
      r'Pour $x=3$, ni $x<3$ ni $x>3$ ne sont vraies.'])],
    'Une proposition « pour tout » parle de tous les $x$, une « il existe » d\'au moins un.')
ajouter('C7-cours-vrai-faux-pour-tout-il-existe', modele(
    'Cours : vrai ou faux sur pour tout, il existe et la négation', N_QUANT, '2-412', 1, V_C7,
    S_C7, 'Vrai ou faux : un contre-exemple suffit, cinq exemples ne suffisent pas, un exemple'
    ' pour « il existe », négation de x < 3'))


# =============================================================================================
# F. Réciproque et contraposée · Cours
# =============================================================================================

ajouter('C8-cours-carte-reciproque-et-contraposee', modele(
    'Cours : réciproque et contraposée d\'une implication', N_IMPL, '2-214', 1,
    [carte_v(r'Quelle est la réciproque de « si P, alors Q » ? Sa contraposée ? Sont-elles vraies'
             r' quand l\'implication l\'est ?',
             [r'Implication : « **si** P, **alors** Q ».',
              r'**Réciproque** : « si Q, alors P ». **Contraposée** : « si non Q, alors non P ».',
              r'Une implication et sa **contraposée** sont vraies ensemble ou fausses ensemble.',
              r'La **réciproque** d\'une implication vraie peut être fausse : « si $n$ est un'
              r' multiple de $4$, alors $n$ est pair » est vraie, mais $6$ est pair sans être un'
              r' multiple de $4$.'],
             'L\'une échange P et Q, l\'autre les échange et les nie.')],
    [], 'Carte de cours : réciproque, contraposée, implication et contraposée ensemble,'
    ' réciproque parfois fausse', carte=True))

V_C9, S_C9 = serie_vf([
    (r'La réciproque d\'une implication vraie est toujours vraie.', False,
     [r'« Si $n$ est un multiple de $4$, alors $n$ est pair » est vraie.',
      r'Sa réciproque « si $n$ est pair, alors $n$ est un multiple de $4$ » est fausse : $6$.']),
    (r'Une implication et sa contraposée sont toujours vraies ensemble ou fausses ensemble.', True,
     [r'« Si P, alors Q » et « si non Q, alors non P » disent la même chose.',
      r'C\'est pourquoi on peut démontrer l\'une à la place de l\'autre.']),
    (r'La contraposée de « si P, alors Q » est « si Q, alors P ».', False,
     [r'« Si Q, alors P » est la **réciproque**.',
      r'La contraposée est « si non Q, alors non P ».']),
    (r'La réciproque de « si $n$ est un multiple de $4$, alors $n$ est pair » est vraie.', False,
     [r'La réciproque est « si $n$ est pair, alors $n$ est un multiple de $4$ ».',
      r'Contre-exemple : $6$ est pair, mais n\'est pas un multiple de $4$.'])],
    'Réciproque : on échange P et Q. Contraposée : on les échange et on les nie.')
ajouter('C9-cours-vrai-faux-reciproque-et-contraposee', modele(
    'Cours : vrai ou faux sur la réciproque et la contraposée', N_IMPL, '2-411', 1, V_C9, S_C9,
    'Vrai ou faux : réciproque d\'une vraie, implication et contraposée ensemble, contraposée ≠'
    ' réciproque, multiple de 4 et pair'))


# =============================================================================================
# G. Contre-exemple, disjonction des cas · Méthodes, 2-212
# =============================================================================================

DEMARCHES = [r'un contre-exemple', r'une disjonction des cas', r'un exemple',
             r'une démonstration générale']
PIEGE = r'la vérifier sur quelques valeurs'


def m2(prop, bonne, steps, juste, erreurs):
    autres = [d for d in DEMARCHES if d != bonne][:2] + [PIEGE]
    return (r'On veut démontrer ou réfuter : « ' + prop + r' ». Quelle démarche choisir ?',
            bonne, autres, steps, (juste, erreurs))


V_M2, S_M2 = serie_choix([
    m2(r'pour tout réel $x$, $x^2\geqslant x$', DEMARCHES[0],
       [r'Elle est fausse : $x=\dfrac12$ donne $x^2=\dfrac14<\dfrac12$.',
        r'Pour réfuter un « pour tout », ' + PRIM.join(['$', '{\\text{un contre-exemple}}$'])
        + r' suffit.'],
       'contre-exemple', ['disjonction', 'exemple', 'quelques valeurs']),
    m2(r'pour tout entier $n$, $n^2+n$ est pair', DEMARCHES[1],
       [r'On distingue $n$ pair ($n=2k$) et $n$ impair ($n=2k+1$).',
        r'Dans chaque cas $n^2+n=n(n+1)$ s\'écrit $2\times(\text{entier})$ :'
        r' ' + PRIM.join(['$', '{\\text{disjonction des cas}}$']) + '.'],
       'disjonction', ['contre-exemple', 'exemple', 'quelques valeurs']),
    m2(r'il existe un entier $n$ tel que $n^2=2n$', DEMARCHES[2],
       [r'Une proposition « il existe » se prouve par ' + PRIM.join(['$', '{\\text{un exemple}}$'])
        + r'.', r'$n=2$ : $2^2=4=2\times2$.'],
       'exemple', ['contre-exemple', 'disjonction', 'quelques valeurs']),
    m2(r'pour tout entier $n$, $2n+1$ est impair', DEMARCHES[3],
       [r'Elle est vraie pour tout $n$ : quelques valeurs ne suffisent pas, et il n\'y a pas de'
        r' contre-exemple.',
        r'$2n+1$ est de la forme $2k+1$ avec $k=n$ entier : '
        + PRIM.join(['$', '{\\text{démonstration générale}}$']) + '.'],
       'démonstration générale', ['contre-exemple', 'disjonction', 'quelques valeurs'])],
    'Est-ce un « pour tout » ou un « il existe » ? La proposition te semble-t-elle vraie ?')
ajouter('M2-methode-choisir-un-raisonnement', modele(
    'Méthode : contre-exemple, exemple, disjonction des cas ou démonstration générale', N_RAIS,
    '2-212', 2, V_M2, S_M2,
    'Choisir la démarche : contre-exemple, disjonction des cas, exemple, démonstration générale'
    ' (pièges : quelques valeurs, contre-exemple d\'une vraie)', delay=45))


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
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
