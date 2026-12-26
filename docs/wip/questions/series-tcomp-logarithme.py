"""Écrit les 15 modèles neufs du chantier series-tcomp-logarithme (Terminale maths complémentaires,
« Résoudre quand l'inconnue est en exposant : le logarithme ») dans scripts/questions/tcomp-series-logarithme/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-tcomp-logarithme-progress.md, section « Lot des
modèles : phase 0 », N1 à N15.

Formes : Cours = cartes (`courseCard`) et choix ; Méthodes = choix simple de la démarche, sans calcul, ou
étapes à ranger ; Problèmes = cases, trois erreurs prévues par case (deux quand une troisième ne se prévoit
pas). Un coup de pouce par variation. Ni croissance comparée, ni forme indéterminée (hors BO de Tle comp.).

Usage : python3 docs/wip/questions/series-tcomp-logarithme.py scripts/questions/tcomp-series-logarithme
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, shared=None, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out



N_DEF = "Fonctions > Logarithmes > réciproque de l'exponentielle"
N_COURBE = 'Fonctions > Logarithmes > courbe'
N_LIM = 'Fonctions > Limites de fonctions > limites usuelles'
N_PROP = 'Fonctions > Logarithmes > propriétés algébriques'
N_EQ = 'Fonctions > Logarithmes > équations et inéquations'
N_SEUIL = "Suites > Modèles d'évolution > seuil"
N_DER = 'Fonctions > Logarithmes > dérivée'
N_COMPO = 'Fonctions > Dérivation > fonctions composées'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'N7-0': ['3', '0', '1', '2'], 'N7-1': ['3', '0', '1', '2'],
          'N10-0': ['3', '0', '1', '2'], 'N10-1': ['3', '0', '1', '2'],
          'N14-0': ['3', '0', '1', '2'], 'N14-1': ['3', '0', '1', '2']}

# =============================================================================================
# Partie 1 · La fonction logarithme
# =============================================================================================

VERSO_N1 = [
    r'La fonction exponentielle est continue et strictement croissante sur $\mathbb{R}$, à valeurs'
    r' dans $\left]0\,;+\infty\right[$. Sa fonction réciproque est la fonction **logarithme'
    r' népérien**, notée $\ln$, définie sur $\left]0\,;+\infty\right[$ seulement.',
    r'Pour $x>0$ et $y$ réel : $\ln x=y\iff x=\mathrm{e}^{y}$.',
    r'Donc $\mathrm{e}^{\ln x}=x$ pour $x>0$, et $\ln\left(\mathrm{e}^{y}\right)=y$ pour tout réel'
    r' $y$.',
    r'Valeurs à connaître : $\ln 1=0$ (car $\mathrm{e}^{0}=1$) et $\ln\mathrm{e}=1$ (car'
    r' $\mathrm{e}^{1}=\mathrm{e}$).']
ajouter('N1-cours-carte-definition-de-ln', modele(
    "Cours : le logarithme népérien, réciproque de l'exponentielle", N_DEF, 'TCOMP-224', 1,
    [carte_v(r'Comment la fonction $\ln$ est-elle définie ? Sur quel ensemble ?', VERSO_N1,
             r'Pense à la fonction exponentielle : $\ln$ fait le chemin inverse.'),
     carte_v(r'Que valent $\mathrm{e}^{\ln x}$, $\ln\left(\mathrm{e}^{y}\right)$, $\ln 1$ et'
             r' $\ln\mathrm{e}$ ?', VERSO_N1,
             r'$\ln x=y$ veut dire $x=\mathrm{e}^{y}$.')],
    [], "Carte de cours : ln réciproque de exp, ln x = y ⟺ x = eʸ, e^(ln x) = x, ln(eʸ) = y,"
    ' ln 1 = 0, ln e = 1, ln définie sur ]0 ; +∞[', cours=True, carte=True))

H_N2 = r'$\ln x=y$ veut dire $x=\mathrm{e}^{y}$.'
ajouter('N2-cours-definition-de-ln', modele(
    'Cours : définition du logarithme népérien (choix)', N_DEF, 'TCOMP-224', 1,
    [choix(r'Soit $x>0$ et $a$ un réel. L\'égalité $\ln x=a$ équivaut à :',
           r'$x=\mathrm{e}^{a}$', [r'$a=\mathrm{e}^{x}$', r'$x=a\,\mathrm{e}$', r'$x=10^{a}$'],
           [r'$\ln$ est la réciproque de $\exp$ : $\ln x=a\iff x=\mathrm{e}^{a}$.'], H_N2),
     choix(r'Que vaut $\ln 1$ ?', r'$0$', [r'$1$', r'$\mathrm{e}$', r'$\ln 1$ n\'existe pas'],
           [r'$\mathrm{e}^{0}=1$, donc $\ln 1=0$.'], r'Quelle puissance de $\mathrm{e}$ vaut $1$ ?'),
     choix(r'Que vaut $\ln\mathrm{e}$ ?', r'$1$', [r'$0$', r'$\mathrm{e}$', r'$\mathrm{e}^{\mathrm{e}}$'],
           [r'$\mathrm{e}^{1}=\mathrm{e}$, donc $\ln\mathrm{e}=1$.'],
           r'Quelle puissance de $\mathrm{e}$ vaut $\mathrm{e}$ ?'),
     choix(r'Sur quel ensemble la fonction $\ln$ est-elle définie ?',
           r'$\left]0\,;+\infty\right[$',
           [r'$\left[0\,;+\infty\right[$', r'$\mathbb{R}$', r'$\left]1\,;+\infty\right[$'],
           [r'$\ln x=y\iff x=\mathrm{e}^{y}$, et une exponentielle est toujours strictement'
            r' positive : $\ln$ est définie sur $\left]0\,;+\infty\right[$, ni en $0$, ni pour'
            r' $x<0$.'], r'Une exponentielle peut-elle valoir $0$ ? Être négative ?')],
    specs_choix(0, 'x = e^a', ['a = e^x', 'x = ae', 'x = 10^a'])
    + specs_choix(1, '0', ['1', 'e', "n'existe pas"])
    + specs_choix(2, '1', ['0', 'e', 'e^e'])
    + specs_choix(3, ']0 ; +∞[', ['[0 ; +∞[', 'ℝ', ']1 ; +∞[']),
    'Choix : ln x = a ⟺ x = eᵃ, ln 1 = 0, ln e = 1, ln définie sur ]0 ; +∞[', cours=True))

COURBES = ('\n\n```courbe\nx: -3 ; 5\ny: -3 ; 5\ngrille: 1 ; 1\n'
           'f(x) = exp(x)   bleu   nom=C_{exp}\ng(x) = ln(x)   rouge   nom=C_{ln}\n'
           'h(x) = x   gris pointillé\ntaille: moyenne\n'
           'description: Courbes de l\'exponentielle (bleue) et du logarithme (rouge), symétriques'
           ' par rapport à la droite y = x tracée en pointillés.\n```')
VERSO_N3 = [
    r'La fonction $\ln$ est **strictement croissante** sur $\left]0\,;+\infty\right[$.',
    r'Sa courbe passe par les points $(1\,;0)$ et $(\mathrm{e}\,;1)$.',
    r'**Signe** : $\ln x<0$ pour $0<x<1$ ; $\ln x>0$ pour $x>1$.',
    r'Dans un repère orthonormé, les courbes de $\ln$ et de $\exp$ sont **symétriques par rapport'
    r' à la droite d\'équation $y=x$**.' + COURBES]
ajouter('N3-cours-carte-courbe-de-ln', modele(
    'Cours : la courbe de la fonction ln', N_COURBE, 'TCOMP-225', 1,
    [carte_v(r'Décris la courbe de la fonction $\ln$ : sens de variation, points remarquables, signe.',
             VERSO_N3, r'Pense à la courbe de $\exp$, et à la symétrie par rapport à $y=x$.'),
     carte_v(r'Quel est le signe de $\ln x$ selon les valeurs de $x>0$ ?', VERSO_N3,
             r'Que vaut $\ln 1$ ? Et $\ln$ est-elle croissante ?')],
    [], 'Carte de cours : ln strictement croissante, points (1 ; 0) et (e ; 1), signe de ln x,'
    ' courbe symétrique de celle de exp par rapport à y = x', cours=True, carte=True))

VERSO_N4 = [
    r'$\displaystyle\lim_{x\to+\infty}\ln x=+\infty$.',
    r'$\displaystyle\lim_{\substack{x\to0\\x>0}}\ln x=-\infty$ : la droite d\'équation $x=0$ (l\'axe'
    r' des ordonnées) est **asymptote verticale** à la courbe de $\ln$.',
    r'En $-\infty$, la question n\'a pas de sens : $\ln$ n\'est définie que pour $x>0$.']
ajouter('N4-cours-carte-limites-de-ln', modele(
    'Cours : les limites de la fonction ln', N_LIM, 'TCOMP-338', 1,
    [carte_v(r'Quelles sont les limites de $\ln$ aux bornes de son ensemble de définition ?',
             VERSO_N4, r'$\ln$ est définie sur $\left]0\,;+\infty\right[$ : il y a deux bornes.'),
     carte_v(r'La courbe de $\ln$ a-t-elle une asymptote ? Laquelle ?', VERSO_N4,
             r'Regarde ce que fait $\ln x$ quand $x$ s\'approche de $0$.')],
    [], 'Carte de cours : ln tend vers +∞ en +∞, vers −∞ en 0 (asymptote x = 0), pas de limite en'
    ' −∞', cours=True, carte=True))

# =============================================================================================
# Partie 2 · Calculer avec ln
# =============================================================================================

VERSO_N5 = [
    r'Pour tous réels $a>0$ et $b>0$ : $\ln(ab)=\ln a+\ln b$ (**équation fonctionnelle**).',
    r'Conséquences : $\ln\left(\dfrac{1}{a}\right)=-\ln a$ ; $\ln\left(\dfrac{a}{b}\right)=\ln a-\ln b$ ;'
    r' $\ln\left(a^{n}\right)=n\ln a$ ($n$ entier) ; $\ln\sqrt{a}=\dfrac{1}{2}\ln a$.',
    r'Attention : $\ln(a+b)$ n\'est **pas** $\ln a+\ln b$ (par exemple $\ln 2=\ln(1+1)$, mais'
    r' $\ln 1+\ln 1=0$).']
ajouter('N5-cours-carte-proprietes-de-ln', modele(
    'Cours : propriétés algébriques du logarithme (carte)', N_PROP, 'TCOMP-226', 1,
    [carte_v(r'Quelle est l\'équation fonctionnelle du logarithme ? Quelles en sont les'
             r' conséquences ?', VERSO_N5, r'Le logarithme transforme les produits en sommes.'),
     carte_v(r'Comment écrire $\ln\left(\dfrac{a}{b}\right)$, $\ln\left(a^{n}\right)$ et'
             r' $\ln\sqrt{a}$ ? Et $\ln(a+b)$ ?', VERSO_N5,
             r'Produit → somme, quotient → différence, puissance → multiplication.')],
    [], 'Carte de cours : ln(ab) = ln a + ln b, ln(1/a), ln(a/b), ln(aⁿ), ln √a ; ln(a + b) ≠'
    ' ln a + ln b', cours=True, carte=True))

P_PROD = r'$\ln(ab)=\ln a+\ln b$, puis $\ln\left(a^{n}\right)=n\ln a$'
P_QUOT = r'$\ln(ab)=\ln a+\ln b$, puis $\ln\left(\dfrac{a}{b}\right)=\ln a-\ln b$'
P_INV = r'$\ln\left(\dfrac{1}{a}\right)=-\ln a$, puis $\ln\left(a^{n}\right)=n\ln a$'
P_RAC = r'$\ln\sqrt{a}=\dfrac{1}{2}\ln a$'
H_N6 = 'Repère les opérations dans l\'écriture : produit, quotient, inverse, puissance, racine ?'
Q_N6 = 'Sans faire le calcul, quelles propriétés utiliser pour '
ajouter('N6-methode-quelle-propriete-de-ln', modele(
    'Méthode : quelle propriété du logarithme utiliser ?', N_PROP, 'TCOMP-236', 2,
    [choix(Q_N6 + r'écrire $\ln 12$ en fonction de $\ln 2$ et $\ln 3$ ?', P_PROD,
           [P_QUOT, P_INV, P_RAC],
           [r'$12=2^{2}\times3$ : $\ln 12=\ln\left(2^{2}\right)+\ln 3=2\ln 2+\ln 3$.'], H_N6),
     choix(Q_N6 + r'écrire $\ln 6+\ln 10-\ln 15$ sous la forme $\ln n$ ?', P_QUOT,
           [P_PROD, P_INV, P_RAC],
           [r'$\ln 6+\ln 10=\ln 60$, puis $\ln 60-\ln 15=\ln\dfrac{60}{15}=\ln 4$.'], H_N6),
     choix(Q_N6 + r'écrire $\ln\left(\dfrac{1}{5^{2}}\right)$ en fonction de $\ln 5$ ?', P_INV,
           [P_PROD, P_QUOT, P_RAC],
           [r'$\ln\left(\dfrac{1}{5^{2}}\right)=-\ln\left(5^{2}\right)=-2\ln 5$.'], H_N6),
     choix(Q_N6 + r'écrire $\ln\sqrt{7}$ en fonction de $\ln 7$ ?', P_RAC,
           [P_PROD, P_QUOT, P_INV],
           [r'$\ln\sqrt{7}=\dfrac{1}{2}\ln 7$.'], H_N6)],
    specs_choix(0, 'produit puis puissance', ['produit puis quotient', 'inverse puis puissance',
                                               'racine'])
    + specs_choix(1, 'produit puis quotient', ['produit puis puissance', 'inverse puis puissance',
                                                'racine'])
    + specs_choix(2, 'inverse puis puissance', ['produit puis puissance', 'produit puis quotient',
                                                 'racine'])
    + specs_choix(3, 'racine', ['produit puis puissance', 'produit puis quotient',
                                'inverse puis puissance']),
    'Choisir les propriétés de ln sans calculer : produit et puissance, produit et quotient, inverse'
    ' et puissance, racine', delay=45))

H_N7 = 'On vérifie d\'abord que l\'équation a un sens, puis on se débarrasse de ln ou de exp.'
ajouter('N7-methode-resoudre-une-equation-avec-ln', modele(
    'Méthode : résoudre une équation avec ln ou exp (étapes)', N_EQ, 'TCOMP-238', 2,
    [ranger(r'On veut résoudre l\'équation $\ln(2x-1)=\ln(x+3)$. Remets les étapes dans l\'ordre.',
            [r'Écrire les conditions d\'existence : $2x-1>0$ et $x+3>0$, soit $x>\dfrac{1}{2}$.',
             r'$\ln$ est strictement croissante, donc $\ln A=\ln B\iff A=B$ : $2x-1=x+3$.',
             r'Résoudre l\'équation du premier degré : $x=4$.',
             r'Vérifier la condition : $4>\dfrac{1}{2}$, donc $S=\left\{4\right\}$.'],
            [r'Pour $x>\dfrac{1}{2}$ : $\ln(2x-1)=\ln(x+3)\iff 2x-1=x+3\iff x=4$, qui convient.'],
            H_N7),
     ranger(r'On veut résoudre l\'équation $\mathrm{e}^{3x-1}=5$. Remets les étapes dans l\'ordre.',
            [r'Constater que $5>0$ : l\'équation a une solution, car une exponentielle prend toutes'
             r' les valeurs strictement positives.',
             r'Appliquer $\ln$ aux deux membres : $3x-1=\ln 5$.',
             r'Isoler le terme en $x$ : $3x=\ln 5+1$.',
             r'Conclure : $x=\dfrac{\ln 5+1}{3}$.'],
            [r'$\mathrm{e}^{3x-1}=5\iff 3x-1=\ln 5\iff x=\dfrac{\ln 5+1}{3}$.'], H_N7)],
    specs_ranger(0, ORDRES['N7-0']) + specs_ranger(1, ORDRES['N7-1']),
    'Ranger les étapes : conditions d\'existence, ln A = ln B ⟺ A = B (ou appliquer ln),'
    ' résoudre, vérifier', delay=60))

H_N8 = r'$\ln$ et $\exp$ sont strictement croissantes : les appliquer garde le sens. Seule une' \
       r' division par un nombre négatif le change.'
Q_N8 = 'Sans faire le calcul, comment résoudre l\'inéquation '
ajouter('N8-methode-inequation-ln-ou-exp', modele(
    'Méthode : inéquation avec ln ou exp, le sens change-t-il ?', N_EQ, 'TCOMP-345', 2,
    [choix(Q_N8 + r'$\ln x<3$ sur $\left]0\,;+\infty\right[$ ?',
           r'Appliquer $\exp$ : le sens ne change pas, et on garde $x>0$.',
           [r'Appliquer $\exp$ : le sens change.',
            r'Appliquer $\ln$ : le sens ne change pas.',
            r'Diviser par $\ln$ : le sens change.'],
           [r'$\exp$ est strictement croissante : $\ln x<3\iff x<\mathrm{e}^{3}$, d\'où'
            r' $S=\left]0\,;\mathrm{e}^{3}\right[$.'], H_N8),
     choix(Q_N8 + r'$\mathrm{e}^{-2x}\geqslant 5$ ?',
           r'Appliquer $\ln$ (le sens ne change pas), puis diviser par $-2$ : le sens change.',
           [r'Appliquer $\ln$, puis diviser par $-2$ : le sens ne change pas.',
            r'Appliquer $\exp$ : le sens ne change pas.',
            r'Appliquer $\ln$ : le sens change, car l\'exposant est négatif.'],
           [r'$\mathrm{e}^{-2x}\geqslant5\iff -2x\geqslant\ln 5\iff x\leqslant-\dfrac{\ln 5}{2}$ :'
            r' c\'est la division par $-2<0$ qui change le sens.'], H_N8),
     choix(Q_N8 + r'$\ln(2x-1)\leqslant 0$ ?',
           r'Garder $2x-1>0$, puis appliquer $\exp$ : le sens ne change pas.',
           [r'Appliquer $\exp$ : le sens ne change pas ; aucune condition.',
            r'Appliquer $\exp$ : le sens change.',
            r'Appliquer $\ln$ : le sens ne change pas.'],
           [r'Il faut $2x-1>0$ ; puis $\ln(2x-1)\leqslant0\iff 2x-1\leqslant\mathrm{e}^{0}=1$ :'
            r' $S=\left]\dfrac{1}{2}\,;1\right]$.'], H_N8),
     choix(Q_N8 + r'$0{,}7^{n}<0{,}1$, d\'inconnue l\'entier $n$ ?',
           r'Appliquer $\ln$ (le sens ne change pas), puis diviser par $\ln 0{,}7<0$ : le sens'
           r' change.',
           [r'Appliquer $\ln$, puis diviser par $\ln 0{,}7$ : le sens ne change pas.',
            r'Appliquer $\exp$ : le sens ne change pas.',
            r'Appliquer $\ln$ : le sens change, car $0{,}7<1$.'],
           [r'$n\ln 0{,}7<\ln 0{,}1$ ; $\ln 0{,}7<0$ car $0{,}7<1$, donc'
            r' $n>\dfrac{\ln 0{,}1}{\ln 0{,}7}$.'], H_N8)],
    specs_choix(0, 'exp, sens gardé', ['exp, sens change', 'ln', 'diviser par ln'])
    + specs_choix(1, 'ln puis ÷(−2) change', ['÷(−2) garde', 'exp', 'ln change'])
    + specs_choix(2, '2x − 1 > 0 puis exp', ['sans condition', 'exp change', 'ln'])
    + specs_choix(3, 'ln puis ÷ ln 0,7 change', ['÷ ln 0,7 garde', 'exp', 'ln change']),
    'Choisir la démarche d\'une inéquation : appliquer ln ou exp (le sens reste), diviser par un'
    ' négatif (le sens change), condition d\'existence', delay=45))

# --- N9 : durée avant un seuil --------------------------------------------------------------

PRECIS = {'type': 'decimal', 'digits': 1}
ARRONDI = '{{eval:round(10*m*ln(r))/10;a1}}'
TRONQUE = '{{eval:floor(10*m*ln(r))/10;a1}}'
C_TRONQ = 'round(10*m*ln(r)) != floor(10*m*ln(r))'
E_TRONQ = erreur(TRONQUE, r'Arrondir au dixième, ce n\'est pas couper : regarde le chiffre des'
                          r' centièmes.', 'Troncature')
H_N9 = r'Isole l\'exponentielle, puis applique $\ln$ : $\mathrm{e}^{X}<c\iff X<\ln c$.'


def k_n9():
    return '{{eval:1/m;d}}'


def cases_n9(exactes, arrondies):
    return [case('{{m}}\\ln {{r}}', exactes), dict(case(ARRONDI, arrondies), precision=PRECIS)]


Q_N9 = '\n\nOn cherche l\'instant $t_0$ à partir duquel {quoi}. Donne sa valeur exacte, puis' \
       ' son arrondi au dixième.\n\n$t_0=?$\n\n$t_0\\approx ?$'
ajouter('N9-probleme-duree-avant-un-seuil', modele(
    'Problème : durée avant de passer un seuil (exp et ln)', N_EQ, 'TCOMP-345', 3,
    [variation(r'Après une injection, la concentration d\'un médicament dans le sang est'
               r' $C(t)={{eval:s*r}}\,\mathrm{e}^{-' + k_n9() + r't}$ (en mg/L), où $t$ est le'
               r' temps en heures.' + Q_N9.format(quoi=r'la concentration est inférieure à'
                                                     r' ${{s}}$ mg/L'),
               cases_n9(
                   [erreur('-{{m}}\\ln {{s}}', r'Divise d\'abord les deux membres par ${{eval:s*r}}$, puis'
                                               r' applique $\ln$.', 'Seuil non divisé'),
                    erreur('-{{m}}\\ln {{r}}', r'Un temps est positif : en divisant par un nombre'
                                               r' négatif, vérifie le signe de chaque membre.',
                           'Signe'),
                    erreur('{{eval:1/m;d}}\\ln {{r}}', r'Pour isoler $t$, on **divise** par le'
                                                       r' coefficient de $t$, on ne multiplie pas.',
                           'Multiplié par k')],
                   [E_TRONQ,
                    erreur('{{eval:-round(10*m*ln(r))/10;a1}}', r'Un temps est positif : vérifie'
                                                                r' le signe.', 'Signe'),
                    erreur('{{eval:round(10*ln(r)/m)/10;a1}}', r'Pour isoler $t$, on **divise**'
                                                               r' par le coefficient de $t$.',
                           'Multiplié par k')]),
               [r'$C(t)<{{s}}\iff\mathrm{e}^{-' + k_n9() + r't}<\dfrac{ {{s}} }{ {{eval:s*r}} }'
                r'=\dfrac{1}{ {{r}} }\iff -' + k_n9() + r't<-\ln {{r}}$.',
                r'On divise par $-' + k_n9() + r'<0$ : le sens change, $t>{{m}}\ln {{r}}$.',
                r'$t_0=\textcolor{{{color:primary.0}}}{ {{m}}\ln {{r}} }\approx'
                r'\textcolor{{{color:primary.0}}}{' + ARRONDI + r'}$ heures.'],
               H_N9, [var('m', '5|10|20'), var('r', '2|3|5'), var('s', '5|10')], [C_TRONQ]),
     variation(r'Un café est servi chaud ; sa température, en °C, au bout de $t$ minutes est'
               r' $T(t)=20+{{eval:r*d}}\,\mathrm{e}^{-' + k_n9() + r't}$.'
               + Q_N9.format(quoi=r'sa température est inférieure à ${{eval:20+d}}$ °C'),
               cases_n9(
                   [erreur('{{m}}\\ln\\dfrac{ {{eval:r*d}} }{ {{eval:20+d}} }',
                           r'Retire d\'abord $20$ des deux membres, puis divise par'
                           r' ${{eval:r*d}}$.',
                           '20 non retiré'),
                    erreur('-{{m}}\\ln {{r}}', r'Un temps est positif : en divisant par un nombre'
                                               r' négatif, vérifie le signe de chaque membre.',
                           'Signe'),
                    erreur('{{eval:1/m;d}}\\ln {{r}}', r'Pour isoler $t$, on **divise** par le'
                                                       r' coefficient de $t$, on ne multiplie pas.',
                           'Multiplié par k')],
                   [E_TRONQ,
                    erreur('{{eval:-round(10*m*ln(r))/10;a1}}', r'Un temps est positif : vérifie'
                                                                r' le signe.', 'Signe'),
                    erreur('{{eval:round(10*ln(r)/m)/10;a1}}', r'Pour isoler $t$, on **divise**'
                                                               r' par le coefficient de $t$.',
                           'Multiplié par k')]),
               [r'$T(t)<{{eval:20+d}}\iff{{eval:r*d}}\,\mathrm{e}^{-' + k_n9() + r't}<{{d}}\iff'
                r'\mathrm{e}^{-' + k_n9() + r't}<\dfrac{1}{ {{r}} }\iff -' + k_n9()
                + r't<-\ln {{r}}$.',
                r'On divise par $-' + k_n9() + r'<0$ : le sens change, $t>{{m}}\ln {{r}}$.',
                r'$t_0=\textcolor{{{color:primary.0}}}{ {{m}}\ln {{r}} }\approx'
                r'\textcolor{{{color:primary.0}}}{' + ARRONDI + r'}$ minutes.'],
               r'Retire d\'abord $20$, puis isole l\'exponentielle et applique $\ln$.',
               [var('m', '5|10|20'), var('r', '2|3|5'), var('d', '10|15')],
               [C_TRONQ, 'r*d != 20+d']),
     variation(r'Le nombre de bactéries d\'une culture au bout de $t$ heures est'
               r' $N(t)={{n0}}\,\mathrm{e}^{' + k_n9() + r't}$.'
               + Q_N9.format(quoi=r'le nombre de bactéries dépasse ${{eval:r*n0}}$'),
               cases_n9(
                   [erreur('{{m}}\\ln {{eval:r*n0}}', r'Divise d\'abord les deux membres par'
                                                      r' ${{n0}}$, puis applique $\ln$.',
                           'Seuil non divisé'),
                    erreur('{{eval:1/m;d}}\\ln {{r}}', r'Pour isoler $t$, on **divise** par le'
                                                       r' coefficient de $t$, on ne multiplie pas.',
                           'Multiplié par k'),
                    erreur('{{eval:m*r}}', r'$\mathrm{e}^{X}>{{r}}$ ne donne pas $X>{{r}}$ : applique'
                                           r' $\ln$.', 'ln oublié')],
                   [E_TRONQ,
                    erreur('{{eval:round(10*ln(r)/m)/10;a1}}', r'Pour isoler $t$, on **divise**'
                                                               r' par le coefficient de $t$.',
                           'Multiplié par k'),
                    erreur('{{eval:m*r}}', r'$\mathrm{e}^{X}>{{r}}$ ne donne pas $X>{{r}}$ : applique'
                                           r' $\ln$.', 'ln oublié')]),
               [r'$N(t)>{{eval:r*n0}}\iff\mathrm{e}^{' + k_n9() + r't}>{{r}}\iff ' + k_n9()
                + r't>\ln {{r}}\iff t>{{m}}\ln {{r}}$.',
                r'$t_0=\textcolor{{{color:primary.0}}}{ {{m}}\ln {{r}} }\approx'
                r'\textcolor{{{color:primary.0}}}{' + ARRONDI + r'}$ heures.'],
               H_N9, [var('m', '5|10|20'), var('r', '2|3|5'), var('n0', '100|200|500')],
               [C_TRONQ])],
    [spec('C = 15e^{−0,2t} < 5 : 5 ln 3 ≈ 5,5', 0, ['5\\ln 3', '5{,}5'], 'correct',
          {'m': 5, 'r': 3, 's': 5}),
     spec('Seuil non divisé', 0, ['-5\\ln 5', '5{,}5'], 'incorrect', {'m': 5, 'r': 3, 's': 5}),
     spec('Troncature', 0, ['5\\ln 3', '5{,}4'], 'incorrect', {'m': 5, 'r': 3, 's': 5}),
     spec('Café 20 + 45e^{−0,1t} < 35 : 10 ln 3 ≈ 11,0', 1, ['10\\ln 3', '11{,}0'], 'correct',
          {'m': 10, 'r': 3, 'd': 15}),
     spec('Multiplié par k', 1, ['0{,}1\\ln 3', '11{,}0'], 'incorrect', {'m': 10, 'r': 3, 'd': 15}),
     spec('Bactéries 200e^{0,05t} > 400 : 20 ln 2 ≈ 13,9', 2, ['20\\ln 2', '13{,}9'], 'correct',
          {'m': 20, 'r': 2, 'n0': 200}),
     spec('ln oublié', 2, ['40', '13{,}9'], 'incorrect', {'m': 20, 'r': 2, 'n0': 200})],
    'Instant où C₀e^(−kt), 20 + a e^(−kt) passent sous un seuil, ou N₀e^(kt) le dépasse : valeur'
    ' exacte m ln r, puis arrondie au dixième', delay=150))

H_N10 = r'$\ln$ est croissante, et $\ln q<0$ quand $0<q<1$.'
ajouter('N10-methode-seuil-avec-ln', modele(
    'Méthode : plus petit n tel que qⁿ passe un seuil (étapes)', N_SEUIL, 'TCOMP-239', 2,
    [ranger(r'On cherche le plus petit entier $n$ tel que $0{,}8^{n}<0{,}01$. Remets les étapes dans'
            r' l\'ordre.',
            [r'Appliquer $\ln$, strictement croissante : $\ln\left(0{,}8^{n}\right)<\ln 0{,}01$.',
             r'Utiliser $\ln\left(q^{n}\right)=n\ln q$ : $n\ln 0{,}8<\ln 0{,}01$.',
             r'Diviser par $\ln 0{,}8$, qui est négatif : le sens change,'
             r' $n>\dfrac{\ln 0{,}01}{\ln 0{,}8}\approx 20{,}6$.',
             r'Prendre le plus petit entier qui convient : $n=21$.'],
            [r'$0{,}8^{n}<0{,}01\iff n\ln 0{,}8<\ln 0{,}01\iff n>\dfrac{\ln 0{,}01}{\ln 0{,}8}$,'
             r' car $\ln 0{,}8<0$ ; donc $n=21$.'], H_N10),
     ranger(r'On cherche le plus petit entier $n$ tel que $1{,}05^{n}>2$. Remets les étapes dans'
            r' l\'ordre.',
            [r'Appliquer $\ln$, strictement croissante : $\ln\left(1{,}05^{n}\right)>\ln 2$.',
             r'Utiliser $\ln\left(q^{n}\right)=n\ln q$ : $n\ln 1{,}05>\ln 2$.',
             r'Diviser par $\ln 1{,}05$, qui est positif : le sens ne change pas,'
             r' $n>\dfrac{\ln 2}{\ln 1{,}05}\approx 14{,}2$.',
             r'Prendre le plus petit entier qui convient : $n=15$.'],
            [r'$1{,}05^{n}>2\iff n\ln 1{,}05>\ln 2\iff n>\dfrac{\ln 2}{\ln 1{,}05}$, car'
             r' $\ln 1{,}05>0$ ; donc $n=15$.'], H_N10)],
    specs_ranger(0, ORDRES['N10-0']) + specs_ranger(1, ORDRES['N10-1']),
    'Ranger les étapes : appliquer ln, ln qⁿ = n ln q, diviser par ln q (sens selon son signe),'
    ' plus petit entier', delay=60))

# --- N11 : seuil d'une évolution à taux fixe --------------------------------------------------

H_N11 = r'Baisser de $t\,\%$, c\'est multiplier par $1-\dfrac{t}{100}$ ; applique ensuite $\ln$.'
C_N11 = ['abs(x-round(x)) > 0.001', 'abs(x3-round(x3)) > 0.001', 'floor(x3) != floor(x)',
         'floor(x2) != floor(x)', 'floor(x)+1 != floor(x2)+1']


def erreurs_n11(q_mot):
    return [erreur('{{eval:floor(x)}}', r'Au rang ${{eval:floor(x)}}$, le seuil n\'est pas encore'
                                        r' franchi : il faut l\'entier **suivant**.', 'Sans + 1'),
            erreur('{{eval:floor(x2)+1}}', r'Baisser de ${{t}}\,\%$, c\'est multiplier par ' + q_mot
                   + r', pas par $\dfrac{ {{t}} }{100}$.', 'Taux au lieu du coefficient'),
            erreur('{{eval:floor(x3)+1}}', r'Les baisses successives se **multiplient** : la valeur'
                                           r' n\'est pas « départ $-$ $n$ fois la baisse ».',
                   'Évolution additive')]


ajouter('N11-probleme-seuil-evolution-a-taux-fixe', modele(
    "Problème : seuil d'une évolution à taux fixe (ln)", N_SEUIL, 'TCOMP-239', 3,
    [variation(r'Une voiture achetée ${{V}}$ € perd ${{t}}\,\%$ de sa valeur chaque année. Au bout'
               r' de $n$ années, elle vaut $V_n={{V}}\times\left(1-\dfrac{ {{t}} }{100}\right)^{n}$.'
               '\n\nAu bout de combien d\'années sa valeur passe-t-elle sous ${{S}}$ € ?\n\n$n=?$',
               [case('{{eval:floor(x)+1}}', erreurs_n11(r'$1-\dfrac{ {{t}} }{100}$'))],
               [r'$V_n<{{S}}\iff\left(1-\dfrac{ {{t}} }{100}\right)^{n}<\dfrac{ {{S}} }{ {{V}} }'
                r'\iff n\ln\left(1-\dfrac{ {{t}} }{100}\right)<\ln\dfrac{ {{S}} }{ {{V}} }$.',
                r'$\ln\left(1-\dfrac{ {{t}} }{100}\right)<0$ : le sens change,'
                r' $n>\dfrac{\ln\frac{ {{S}} }{ {{V}} }}{\ln\left(1-\frac{ {{t}} }{100}\right)}\approx'
                r'{{eval:round(100*x)/100;a2}}$.',
                r'$n=\textcolor{{{color:primary.0}}}{ {{eval:floor(x)+1}} }$ années.'],
               H_N11,
               [var('V', '15000|20000|25000'), var('t', '10|15|20'), var('S', '5000|8000'),
                var('x', 'eval:ln(S/V)/ln(1-t/100)'), var('x2', 'eval:ln(S/V)/ln(t/100)'),
                var('x3', 'eval:(1-S/V)*100/t')], C_N11),
     variation(r'Une ville de ${{P}}$ habitants perd ${{t}}\,\%$ de sa population chaque année.'
               '\n\nAu bout de combien d\'années sa population passe-t-elle sous la moitié de sa'
               ' population de départ ?\n\n$n=?$',
               [case('{{eval:floor(x)+1}}', erreurs_n11(r'$1-\dfrac{ {{t}} }{100}$'))],
               [r'Au bout de $n$ années, la population est ${{P}}\times\left(1-\dfrac{ {{t}} }{100}'
                r'\right)^{n}$ ; elle passe sous la moitié quand $\left(1-\dfrac{ {{t}} }{100}'
                r'\right)^{n}<0{,}5$.',
                r'$n\ln\left(1-\dfrac{ {{t}} }{100}\right)<\ln 0{,}5$, et le logarithme est négatif :'
                r' $n>\dfrac{\ln 0{,}5}{\ln\left(1-\frac{ {{t}} }{100}\right)}\approx'
                r'{{eval:round(100*x)/100;a2}}$.',
                r'$n=\textcolor{{{color:primary.0}}}{ {{eval:floor(x)+1}} }$ années.'],
               H_N11,
               [var('P', '12000|30000|50000'), var('t', '2..6'),
                var('x', 'eval:ln(0.5)/ln(1-t/100)'), var('x2', 'eval:ln(0.5)/ln(t/100)'),
                var('x3', 'eval:50/t')], C_N11),
     variation(r'Chaque jour, l\'organisme élimine ${{t}}\,\%$ de la quantité d\'un produit présente'
               r' dans le sang.'
               '\n\nAu bout de combien de jours reste-t-il moins de ${{s}}\\,\\%$ de la quantité de'
               ' départ ?\n\n$n=?$',
               [case('{{eval:floor(x)+1}}', erreurs_n11(r'$1-\dfrac{ {{t}} }{100}$'))],
               [r'Au bout de $n$ jours, il reste la fraction $\left(1-\dfrac{ {{t}} }{100}\right)^{n}$'
                r' de la quantité de départ : on veut $\left(1-\dfrac{ {{t}} }{100}\right)^{n}<'
                r'\dfrac{ {{s}} }{100}$.',
                r'$n\ln\left(1-\dfrac{ {{t}} }{100}\right)<\ln\dfrac{ {{s}} }{100}$, et le logarithme'
                r' de gauche est négatif : $n>{{eval:round(100*x)/100;a2}}$ environ.',
                r'$n=\textcolor{{{color:primary.0}}}{ {{eval:floor(x)+1}} }$ jours.'],
               H_N11,
               [var('t', '15|20|25|30'), var('s', '1|5|10'),
                var('x', 'eval:ln(s/100)/ln(1-t/100)'), var('x2', 'eval:ln(s/100)/ln(t/100)'),
                var('x3', 'eval:(1-s/100)*100/t')], C_N11)],
    [spec('Voiture 15 000 €, −10 %, sous 5 000 € : 11', 0, ['11'], 'correct',
          {'V': 15000, 't': 10, 'S': 5000}),
     spec('Sans + 1', 0, ['10'], 'incorrect', {'V': 15000, 't': 10, 'S': 5000}),
     spec('Évolution additive', 0, ['7'], 'incorrect', {'V': 15000, 't': 10, 'S': 5000}),
     spec('Population −4 % : 17', 1, ['17'], 'correct', {'P': 30000, 't': 4}),
     spec('Taux au lieu du coefficient', 1, ['1'], 'incorrect', {'P': 30000, 't': 4}),
     spec('Médicament −20 %, moins de 5 % : 14', 2, ['14'], 'correct', {'t': 20, 's': 5}),
     spec('Évolution additive', 2, ['5'], 'incorrect', {'t': 20, 's': 5})],
    'Plus petit n : voiture qui perd t % par an sous un montant, population sous la moitié,'
    ' produit éliminé à t % par jour sous s % ; coefficient 1 − t/100, ln, sens qui change', delay=150))

# =============================================================================================
# Partie 3 · Dériver et étudier
# =============================================================================================

VERSO_N12 = [
    r'La fonction $\ln$ est dérivable sur $\left]0\,;+\infty\right[$ et $\ln\'(x)=\dfrac{1}{x}$.',
    r'Comme $\dfrac{1}{x}>0$ pour $x>0$, la fonction $\ln$ est **strictement croissante** sur'
    r' $\left]0\,;+\infty\right[$.',
    r'Si $u$ est dérivable et **strictement positive** sur un intervalle $I$, alors $\ln u$ est'
    r' dérivable sur $I$ et $\left(\ln u\right)\'=\dfrac{u\'}{u}$.',
    r'Exemple : $\left(\ln\left(x^{2}+1\right)\right)\'=\dfrac{2x}{x^{2}+1}$.']
ajouter('N12-cours-carte-derivee-de-ln', modele(
    'Cours : dérivée de ln et de ln u (carte)', N_DER, 'TCOMP-227', 1,
    [carte_v(r'Quelle est la dérivée de $\ln$ ? Qu\'en déduit-on sur son sens de variation ?',
             VERSO_N12, r'Pense au signe de $\dfrac{1}{x}$ quand $x>0$.'),
     carte_v(r'Comment dériver $x\mapsto\ln\left(u(x)\right)$ ? Dérive $\ln\left(x^{2}+1\right)$.',
             VERSO_N12, r'La dérivée de la fonction « intérieure » passe au numérateur.')],
    [], 'Carte de cours : ln′(x) = 1/x, ln strictement croissante, (ln u)′ = u′/u (u > 0), exemple'
    ' ln(x² + 1)', cours=True, carte=True))

F_LNU = r'$\left(\ln u\right)\'=\dfrac{u\'}{u}$'
F_PRO = r'$(uv)\'=u\'v+uv\'$'
F_QUO = r'$\left(\dfrac{u}{v}\right)\'=\dfrac{u\'v-uv\'}{v^2}$'
F_CAR = r'$\left(u^2\right)\'=2u\'u$'
H_N13 = 'Regarde l\'opération faite en dernier quand on calcule f(x) : un logarithme, un produit,' \
        ' un quotient, un carré ?'
Q_N13 = 'Sans faire le calcul, quelle formule faut-il utiliser en premier pour dériver '


def n13(expr, bonne, autres, steps):
    return choix(Q_N13 + expr + ' ?', bonne, autres, steps, H_N13)


ajouter('N13-methode-quelle-formule-de-derivation-ln', modele(
    'Méthode : quelle formule pour dériver cette fonction avec ln ?', N_COMPO, 'TCOMP-342', 2,
    [n13(r'$f(x)=\ln\left(x^{2}+3\right)$', F_LNU, [F_PRO, F_QUO, F_CAR],
         [r'$f=\ln u$ avec $u(x)=x^{2}+3>0$ : $f\'(x)=\dfrac{2x}{x^{2}+3}$.']),
     n13(r'$f(x)=x\ln x$', F_PRO, [F_LNU, F_QUO, F_CAR],
         [r'$f=uv$ avec $u(x)=x$ et $v(x)=\ln x$ : $f\'(x)=\ln x+x\times\dfrac{1}{x}=\ln x+1$.']),
     n13(r'$f(x)=\dfrac{\ln x}{x}$', F_QUO, [F_LNU, F_PRO, F_CAR],
         [r'$f=\dfrac{u}{v}$ avec $u(x)=\ln x$ et $v(x)=x$ :'
          r' $f\'(x)=\dfrac{\frac{1}{x}\times x-\ln x}{x^{2}}=\dfrac{1-\ln x}{x^{2}}$.']),
     n13(r'$f(x)=\left(\ln x\right)^{2}$', F_CAR, [F_LNU, F_PRO, F_QUO],
         [r'$f=u^{2}$ avec $u(x)=\ln x$ : $f\'(x)=2\times\dfrac{1}{x}\times\ln x='
          r'\dfrac{2\ln x}{x}$.'])],
    specs_choix(0, 'ln u', ['produit', 'quotient', 'u²'])
    + specs_choix(1, 'produit', ['ln u', 'quotient', 'u²'])
    + specs_choix(2, 'quotient', ['ln u', 'produit', 'u²'])
    + specs_choix(3, 'u²', ['ln u', 'produit', 'quotient']),
    'Choisir la formule de dérivation sans calculer : ln u, produit, quotient, u²', delay=45))

H_N14 = r'Sur $\left]0\,;+\infty\right[$, $x>0$ : le signe de $f\'(x)$ est celui de son numérateur.'
ajouter('N14-methode-variations-avec-ln', modele(
    'Méthode : étudier les variations d\'une fonction avec ln (étapes)', N_DER, 'TCOMP-227', 2,
    [ranger(r'On veut étudier les variations de $f(x)=x-4\ln x$ sur $\left]0\,;+\infty\right[$.'
            r' Remets les étapes dans l\'ordre.',
            [r'Dériver : $f\'(x)=1-\dfrac{4}{x}$.',
             r'Réduire au même dénominateur : $f\'(x)=\dfrac{x-4}{x}$.',
             r'Comme $x>0$, $f\'(x)$ a le signe de $x-4$ : négatif sur $\left]0\,;4\right[$, positif'
             r' sur $\left]4\,;+\infty\right[$.',
             r'Dresser le tableau : $f$ décroît sur $\left]0\,;4\right]$, croît sur'
             r' $\left[4\,;+\infty\right[$, minimum $f(4)=4-4\ln 4$.'],
            [r'$f\'(x)=\dfrac{x-4}{x}$ a le signe de $x-4$ : minimum en $4$.'], H_N14),
     ranger(r'On veut étudier les variations de $f(x)=6\ln x-2x$ sur $\left]0\,;+\infty\right[$.'
            r' Remets les étapes dans l\'ordre.',
            [r'Dériver : $f\'(x)=\dfrac{6}{x}-2$.',
             r'Réduire au même dénominateur : $f\'(x)=\dfrac{6-2x}{x}$.',
             r'Comme $x>0$, $f\'(x)$ a le signe de $6-2x$ : positif sur $\left]0\,;3\right[$, négatif'
             r' sur $\left]3\,;+\infty\right[$.',
             r'Dresser le tableau : $f$ croît sur $\left]0\,;3\right]$, décroît sur'
             r' $\left[3\,;+\infty\right[$, maximum $f(3)=6\ln 3-6$.'],
            [r'$f\'(x)=\dfrac{6-2x}{x}$ a le signe de $6-2x$ : maximum en $3$.'], H_N14)],
    specs_ranger(0, ORDRES['N14-0']) + specs_ranger(1, ORDRES['N14-1']),
    'Ranger les étapes : dériver, même dénominateur x, signe du numérateur (x > 0), tableau de'
    ' variations ; x − a ln x et a ln x − bx', delay=60))

# --- N15 : optimiser avec ln ------------------------------------------------------------------

H_N15 = r'Cherche où la dérivée s\'annule et change de signe, puis calcule la valeur de la fonction' \
        r' en ce point.'
E_N15_DERIVEE = erreur('0', r'$0$ est la valeur de la **dérivée** à l\'optimum ; on demande la valeur'
                            r' de la fonction.', 'Valeur de la dérivée')
ajouter('N15-probleme-optimiser-avec-ln', modele(
    'Problème : optimiser une fonction avec ln', N_DER, 'TCOMP-227', 3,
    [variation(r'Une entreprise fabrique $x$ centaines d\'objets par jour, avec'
               r' $x\in\left[1\,;20\right]$. Son bénéfice, en milliers d\'euros, est'
               r' $B(x)={{c}}\ln x-{{a}}x{{b;+}}$.'
               '\n\nPour quelle production $x_0$ le bénéfice est-il maximal ? Donne la valeur exacte'
               ' de ce bénéfice maximal.\n\n$x_0=?$\n\n$B(x_0)=?$',
               [case('{{x0}}', [erreur('\\dfrac{ {{a}} }{ {{c}} }', r'$B\'(x)=\dfrac{ {{c}} }{x}-{{a}}$'
                                       r' s\'annule quand ${{a}}x={{c}}$ : vérifie le quotient.',
                                       'Quotient inversé'),
                                erreur('{{eval:-x0}}', r'La dérivée de $-{{a}}x$ est $-{{a}}$ :'
                                                       r' vérifie les signes de $B\'(x)$.', 'Signe'),
                                erreur('{{c}}', r'$\dfrac{ {{c}} }{x}={{a}}$ donne'
                                                r' $x=\dfrac{ {{c}} }{ {{a}} }$ : n\'oublie pas de'
                                                r' diviser par ${{a}}$.', 'a oublié')]),
                case('{{c}}\\ln {{x0}}{{eval:b-c;+}}',
                     [erreur('{{c}}\\ln {{x0}}-{{c}}', r'N\'oublie pas la constante ${{b}}$ dans'
                                                       r' $B(x_0)$.', 'Constante oubliée'),
                      E_N15_DERIVEE,
                      erreur('{{c}}\\ln {{x0}}{{b;+}}', r'$B(x_0)$ contient aussi'
                                                        r' $-{{a}}\times{{x0}}$.', 'Terme en x oublié')])],
               [r'$B\'(x)=\dfrac{ {{c}} }{x}-{{a}}=\dfrac{ {{c}}-{{a}}x}{x}$, du signe de'
                r' ${{c}}-{{a}}x$ car $x>0$ : positive avant ${{x0}}$, négative après.',
                r'Le bénéfice est maximal pour $x_0=\textcolor{{{color:primary.0}}}{ {{x0}} }$, soit'
                r' ${{x0}}00$ objets.',
                r'$B({{x0}})={{c}}\ln {{x0}}-{{eval:a*x0}}{{b;+}}=\textcolor{{{color:primary.0}}}{'
                r'{{c}}\ln {{x0}}{{eval:b-c;+}} }$ milliers d\'euros.'],
               H_N15, [var('a', '2..4'), var('x0', '3..8'), var('c', 'eval:a*x0'),
                       var('b', '10..40')], ['b != c']),
     variation(r'Le coût moyen de fabrication d\'un objet, en euros, quand on en fabrique $x$'
               r' centaines, est $C(x)=x-{{a}}\ln x{{b;+}}$, avec $x\in\left[1\,;20\right]$.'
               '\n\nPour quelle production $x_0$ le coût moyen est-il minimal ? Donne la valeur exacte'
               ' de ce coût minimal.\n\n$x_0=?$\n\n$C(x_0)=?$',
               [case('{{a}}', [erreur('\\dfrac{1}{ {{a}} }', r'$C\'(x)=1-\dfrac{ {{a}} }{x}$ s\'annule'
                                      r' quand $x={{a}}$ : vérifie le quotient.', 'Quotient inversé'),
                               erreur('{{eval:-a}}', r'La dérivée de $-{{a}}\ln x$ est'
                                                     r' $-\dfrac{ {{a}} }{x}$ : vérifie les signes.',
                                      'Signe')]),
                case('{{eval:a+b}}-{{a}}\\ln {{a}}',
                     [erreur('{{a}}-{{a}}\\ln {{a}}', r'N\'oublie pas la constante ${{b}}$ dans'
                                                      r' $C(x_0)$.', 'Constante oubliée'),
                      E_N15_DERIVEE,
                      erreur('{{eval:a+b}}+{{a}}\\ln {{a}}', r'$C(x)$ contient $-{{a}}\ln x$ : vérifie'
                                                             r' le signe.', 'Signe')])],
               [r'$C\'(x)=1-\dfrac{ {{a}} }{x}=\dfrac{x-{{a}}}{x}$, du signe de $x-{{a}}$ car $x>0$ :'
                r' négative avant ${{a}}$, positive après.',
                r'Le coût moyen est minimal pour $x_0=\textcolor{{{color:primary.0}}}{ {{a}} }$.',
                r'$C({{a}})={{a}}-{{a}}\ln {{a}}{{b;+}}=\textcolor{{{color:primary.0}}}{'
                r'{{eval:a+b}}-{{a}}\ln {{a}} }$ euros.'],
               H_N15, [var('a', '3..9'), var('b', '20..30')], []),
     variation(r'Le rendement d\'une parcelle, en quintaux, quand on épand $t$ kilogrammes d\'engrais'
               r' (avec $t\in\left[0\,;20\right]$), est modélisé par'
               r' $R(t)={{c}}\ln(t+1)-{{a}}t$.'
               '\n\nPour quelle quantité $t_0$ le rendement est-il maximal ? Donne la valeur exacte de'
               ' ce rendement maximal.\n\n$t_0=?$\n\n$R(t_0)=?$',
               [case('{{eval:x0-1}}', [erreur('{{x0}}', r'$\dfrac{ {{c}} }{t+1}={{a}}$ donne'
                                                        r' $t+1={{x0}}$ : il reste à retirer $1$.',
                                              '1 non retiré'),
                                       erreur('{{eval:x0+1}}', r'$t+1={{x0}}$ donne $t={{x0}}-1$ :'
                                                               r' vérifie le signe.', 'Signe'),
                                       erreur('\\dfrac{ {{a}} }{ {{c}} }-1', r'$R\'(t)=0$ quand'
                                              r' ${{a}}(t+1)={{c}}$ : vérifie le quotient.',
                                              'Quotient inversé')]),
                case('{{c}}\\ln {{x0}}{{eval:-a*(x0-1);+}}',
                     [erreur('{{c}}\\ln {{eval:x0+1}}{{eval:-a*x0;+}}', r'Calcule $R$ en $t_0$, pas'
                             r' en $t_0+1$.', 'Mauvais point'),
                      E_N15_DERIVEE,
                      erreur('{{c}}\\ln {{x0}}', r'$R(t_0)$ contient aussi $-{{a}}t_0$.',
                             'Terme en t oublié')])],
               [r'$R\'(t)=\dfrac{ {{c}} }{t+1}-{{a}}=\dfrac{ {{c}}-{{a}}(t+1)}{t+1}$, du signe de'
                r' ${{c}}-{{a}}(t+1)$ car $t+1>0$ : positive avant ${{eval:x0-1}}$, négative après.',
                r'Le rendement est maximal pour $t_0=\textcolor{{{color:primary.0}}}{ {{eval:x0-1}} }$ kg.',
                r'$R({{eval:x0-1}})={{c}}\ln {{x0}}-{{eval:a*(x0-1)}}=\textcolor{{{color:primary.0}}}{'
                r'{{c}}\ln {{x0}}{{eval:-a*(x0-1);+}} }$ quintaux.'],
               r'Dérive $\ln(t+1)$ avec $(\ln u)\'=\dfrac{u\'}{u}$, puis cherche où $R\'$ change de'
               r' signe.', [var('a', '2..4'), var('x0', '3..8'), var('c', 'eval:a*x0')], [])],
    [spec('B = 12 ln x − 3x + 20 : x₀ = 4, 12 ln 4 + 8', 0, ['4', '12\\ln 4+8'], 'correct',
          {'a': 3, 'x0': 4, 'c': 12, 'b': 20}),
     spec('Quotient inversé', 0, ['\\frac{3}{12}', '12\\ln 4+8'], 'incorrect',
          {'a': 3, 'x0': 4, 'c': 12, 'b': 20}),
     spec('Constante oubliée', 0, ['4', '12\\ln 4-12'], 'incorrect',
          {'a': 3, 'x0': 4, 'c': 12, 'b': 20}),
     spec('C = x − 5 ln x + 25 : x₀ = 5, 30 − 5 ln 5', 1, ['5', '30-5\\ln 5'], 'correct',
          {'a': 5, 'b': 25}),
     spec('Signe', 1, ['5', '30+5\\ln 5'], 'incorrect', {'a': 5, 'b': 25}),
     spec('R = 10 ln(t+1) − 2t : t₀ = 4, 10 ln 5 − 8', 2, ['4', '10\\ln 5-8'], 'correct',
          {'a': 2, 'x0': 5, 'c': 10}),
     spec('1 non retiré', 2, ['5', '10\\ln 5-8'], 'incorrect', {'a': 2, 'x0': 5, 'c': 10})],
    'Optimiser : bénéfice c ln x − ax + b (max en c/a), coût moyen x − a ln x + b (min en a),'
    ' rendement c ln(t + 1) − at (max en c/a − 1) ; abscisse et valeur exacte', delay=180))


def sans_echappement(x):
    """Les chaînes brutes r'…\\'…' gardent la barre oblique devant l'apostrophe : on la retire."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_echappement(v) for v in x]
    if isinstance(x, dict):
        return {k: sans_echappement(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_echappement(m)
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
