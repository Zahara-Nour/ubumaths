"""Écrit les 21 modèles neufs du chantier series-3e-calcul-litteral (3e, « Choisir la bonne
écriture : développer et factoriser ») dans scripts/questions/3-series-calcul-litteral/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-3e-calcul-litteral-progress.md,
section « Lot des modèles : phase 0 », groupes A à F.

Formes (comme les lots series-3e-thales et series-3e-puissances) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Cases d'expression : forme stricte par défaut (ADR 0013), la consigne dit ce qu'elle refuse
  (« forme réduite », « fraction simplifiée », « factorise le plus possible ») ; trois erreurs
  prévues par case quand de vraies erreurs d'élèves existent (le juge compare la VALEUR : une
  écriture non simplifiée de même valeur n'est pas une erreur prévue, elle est refusée en forme).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-13) : 3-011 → « opposé d'une expression » ;
3-012 → « écriture simplifiée » ; 3-013 → « développement » ; 3-054 → « factorisation » ;
3-016, 3-058 → « identités remarquables » ; 3-047 → « variables et affectation ».

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs` ; `\\'` des chaînes brutes retiré à l'écriture (`sans_barre`).

Usage : python3 docs/wip/questions/series-3e-calcul-litteral.py scripts/questions/3-series-calcul-litteral
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


# Le message est réécrit à la résolution (couvrir-un-niveau.md § 5) : la spec le nomme sous sa
# forme réécrite ; le modèle garde l'écriture lisible. Les plus longues d'abord.
REECRITURES = [
    ('$a^2-b^2=(a-b)(a+b)$', '$a^2 - b^2 = \\left( a - b \\right) \\left( a + b \\right)$'),
    ('$(x-2)(x+2)$', '$\\left( x - 2 \\right) \\left( x + 2 \\right)$'),
    ('$(x+3)^2$', '$\\left( x + 3 \\right)^2$'),
    ('$(x-2)^2$', '$\\left( x - 2 \\right)^2$'),
    ('$(a-b)^2$', '$\\left( a - b \\right)^2$'),
    ('$a=x^2+2$', '$a = x^2 + 2$'), ('$a=x^2+8$', '$a = x^2 + 8$'),
    ('$b=2x$', '$b = 2 x$'), ('$b=4x$', '$b = 4 x$'),
    ('$a^2-b^2$', '$a^2 - b^2$'), ('$x^2+9$', '$x^2 + 9$'), ('$x^2-4$', '$x^2 - 4$'),
    ('$16x^2$', '$16 x^2$'), ('$4x^2$', '$4 x^2$'),
    ('$x-2$', '$x - 2$'), ('$x+2$', '$x + 2$'), ('$a-b$', '$a - b$'), ('$a+b$', '$a + b$'),
    ('$2ab$', '$2 a b$'), ('$2x$', '$2 x$'), ('$4x$', '$4 x$'),
]


def rw(texte):
    for avant, apres in REECRITURES:
        texte = texte.replace(avant, apres)
    return texte


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = rw(message)
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['3'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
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


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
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


def specs_erreurs(vi, variables, autres, i, erreurs):
    """Une spec `incorrect` par erreur prévue de la case i ; `autres` = réponses justes des
    autres cases ; erreurs = [(réponse, message résolu, nom)]."""
    out = []
    for rep, msg, nom in erreurs:
        reponses = list(autres)
        reponses[i] = rep
        out.append(spec('Erreur : ' + nom, vi, reponses, 'incorrect', variables, msg))
    return out


def figure(description, lignes):
    return ('\n\n```figure\nfenetre: 0 ; 10 ; 0 ; 6.6\ndescription: ' + description + '\n---\n'
            + '\n'.join(lignes) + '\n```')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M3': ['3', '0', '1', '2'],
    'M5': ['3', '0', '1', '2'],
}

N_OPP = 'Algèbre > Calcul littéral > opposé d\'une expression'
N_SIMP = 'Algèbre > Calcul littéral > écriture simplifiée'
N_DEV = 'Algèbre > Calcul littéral > développement'
N_FACT = 'Algèbre > Calcul littéral > factorisation'
N_ID = 'Algèbre > Calcul littéral > identités remarquables'
N_VAR = 'Algorithmique > Variables et instructions > variables et affectation'


def c(contenu):
    return PRIM + '{' + contenu + '}'


# =============================================================================================
# A. Réduire une expression · Cours (3-012, 3-011) et Application (3-012)
# =============================================================================================

H_C1 = ('Dans un produit, on multiplie les nombres entre eux et les lettres entre elles ; dans une'
        ' somme, on ne regroupe que des termes de même nature.')
ajouter('C1-cours-vrai-faux-ecriture-simplifiee', modele(
    'Cours : vrai ou faux sur l\'écriture simplifiée d\'un produit ou d\'une somme', N_SIMP,
    '3-012', 1,
    [vrai_faux(r'$3x\times 2x=6x$', False,
               [r'$3x\times 2x=3\times 2\times x\times x=6x^2$.',
                r'Dans un produit, les lettres se multiplient aussi : $x\times x=x^2$.'], H_C1),
     vrai_faux(r'$2x+3x=5x^2$', False,
               [r'$2x+3x=(2+3)x=5x$.',
                r'Dans une somme, on ajoute les nombres devant $x$ ; la lettre ne se multiplie'
                r' pas.'], H_C1),
     vrai_faux(r'$x\times x\times x=x^3$', True,
               [r'Le produit de trois facteurs égaux à $x$ s\'écrit $x^3$.',
                r'Ne pas confondre avec $x+x+x=3x$.'], H_C1),
     vrai_faux(r'$4x\times(-2)=-8x$', True,
               [r'$4x\times(-2)=4\times(-2)\times x=-8x$.',
                r'On multiplie les nombres entre eux, en suivant la règle des signes.'], H_C1)],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : 3x × 2x = 6x², 2x + 3x = 5x, x × x × x = x³, 4x × (−2) = −8x', cours=True))

H_C2 = 'Prendre l\'opposé d\'une somme, c\'est changer le signe de chacun de ses termes.'
ajouter('C2-cours-vrai-faux-oppose-d-une-expression', modele(
    'Cours : vrai ou faux sur l\'opposé d\'une expression', N_OPP, '3-011', 1,
    [vrai_faux(r'$-(5-4x)=-5+4x$', True,
               [r'Le signe « $-$ » devant la parenthèse change le signe de **chacun** de ses'
                r' termes.',
                r'$-(5-4x)=-5+4x$.'], H_C2),
     vrai_faux(r'$-(x+3)=-x+3$', False,
               [r'Le signe « $-$ » change le signe de **tous** les termes de la parenthèse, pas'
                r' seulement du premier.',
                r'$-(x+3)=-x-3$.'], H_C2),
     vrai_faux(r'L\'opposé de $2x-7$ est $-2x+7$.', True,
               [r'L\'opposé de $2x-7$ est $-(2x-7)=-2x+7$.',
                r'Vérification : $(2x-7)+(-2x+7)=0$.'], H_C2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : −(5 − 4x) = −5 + 4x, −(x + 3) = −x − 3, opposé de 2x − 7', cours=True))

# A1 — simplifier un quotient
CONSIGNE_A1 = ('Simplifie l\'écriture (les lettres ne valent pas $0$). Écris le résultat sous la'
               ' forme la plus simple : une fraction qu\'on peut encore simplifier est refusée.')
H_A1 = ('Écris le numérateur et le dénominateur comme des produits de facteurs, puis simplifie les'
        ' facteurs communs : les nombres d\'un côté, les lettres de l\'autre.')
M_A1_X = r'Tu n\'as simplifié que les nombres : il faut aussi simplifier $x^2$ par $x$.'
M_A1_SOUS = 'Tu as soustrait les nombres : dans un quotient, on divise.'
M_A1_TOUT = (r'$x^2=x\times x$ : en simplifiant par $x$, il reste un facteur $x$ au'
             r' numérateur.')
M_A1_A = r'Tu as oublié de simplifier par $a$ : il est au numérateur et au dénominateur.'
M_A1_INV = 'Tu as inversé le quotient : le dénominateur reste en bas.'
M_A1_SOUS_B = 'Tu as soustrait les nombres : dans un quotient, on divise.'
M_A1_HAUT = (r'$x^2=x\times x$ est au dénominateur : après simplification, le $x$ qui reste'
             r' est en bas.')
M_A1_TOUT2 = (r'$x^2=x\times x$ : en simplifiant par $x$, il reste un facteur $x$ au'
              r' dénominateur.')
ajouter('A1-simplifier-un-quotient', modele(
    'Simplifier un quotient d\'expressions littérales', N_SIMP, '3-012', 2,
    [variation(CONSIGNE_A1 + '\n\n$$\\dfrac{12x^2}{4x}$$\n\n$?$',
               [case('3x', [erreur('3x^2', M_A1_X, 'x non simplifié'),
                            erreur('8x', M_A1_SOUS, 'Nombres soustraits'),
                            erreur('3', M_A1_TOUT, 'Tous les x simplifiés')])],
               [r'$\dfrac{12x^2}{4x}=\dfrac{3\times 4\times x\times x}{4\times x}$.',
                r'On simplifie par $4$ et par $x$ : $' + c('3x') + r'$.'], H_A1),
     variation(CONSIGNE_A1 + '\n\n$$\\dfrac{6ab}{9a}$$\n\n$?$',
               [case('\\frac{2b}{3}', [erreur('\\frac{2ab}{3}', M_A1_A, 'a non simplifié'),
                                       erreur('\\frac{3b}{2}', M_A1_INV, 'Quotient inversé'),
                                       erreur('-3b', M_A1_SOUS_B, 'Nombres soustraits')])],
               [r'$\dfrac{6ab}{9a}=\dfrac{2\times 3\times a\times b}{3\times 3\times a}$.',
                r'On simplifie par $3$ et par $a$ : $' + c(r'\dfrac{2b}{3}') + r'$.'], H_A1),
     variation(CONSIGNE_A1 + '\n\n$$\\dfrac{15x}{10x^2}$$\n\n$?$',
               [case('\\frac{3}{2x}', [erreur('\\frac{2x}{3}', M_A1_INV, 'Quotient inversé'),
                                       erreur('\\frac{3x}{2}', M_A1_HAUT, 'x au numérateur'),
                                       erreur('\\frac{3}{2}', M_A1_TOUT2,
                                              'Tous les x simplifiés')])],
               [r'$\dfrac{15x}{10x^2}=\dfrac{3\times 5\times x}{2\times 5\times x\times x}$.',
                r'On simplifie par $5$ et par $x$ : $' + c(r'\dfrac{3}{2x}') + r'$.'], H_A1)],
    [spec('v0 : 3x', 0, '3x', 'correct'),
     spec('v0 : non simplifié', 0, '\\frac{3x^2}{x}', 'bad_form', violations=['form']),
     spec('Erreur : x non simplifié', 0, '3x^2', 'incorrect', message=M_A1_X),
     spec('Erreur : nombres soustraits', 0, '8x', 'incorrect', message=M_A1_SOUS),
     spec('Erreur : tous les x simplifiés', 0, '3', 'incorrect', message=M_A1_TOUT),
     spec('v1 : 2b/3', 1, '\\frac{2b}{3}', 'correct'),
     spec('v1 : 2/3 b', 1, '\\frac{2}{3}b', 'correct'),
     spec('v1 : non simplifié', 1, '\\frac{2ab}{3a}', 'bad_form', violations=['form']),
     spec('Erreur : a non simplifié', 1, '\\frac{2ab}{3}', 'incorrect', message=M_A1_A),
     spec('Erreur : quotient inversé', 1, '\\frac{3b}{2}', 'incorrect', message=M_A1_INV),
     spec('Erreur : nombres soustraits', 1, '-3b', 'incorrect', message=M_A1_SOUS_B),
     spec('v2 : 3/(2x)', 2, '\\frac{3}{2x}', 'correct'),
     spec('v2 : fraction non irréductible', 2, '\\frac{6}{4x}', 'unoptimal_form',
          violations=['reducedFractions']),
     spec('Erreur : quotient inversé', 2, '\\frac{2x}{3}', 'incorrect', message=M_A1_INV),
     spec('Erreur : x au numérateur', 2, '\\frac{3x}{2}', 'incorrect', message=M_A1_HAUT),
     spec('Erreur : tous les x simplifiés', 2, '\\frac{3}{2}', 'incorrect', message=M_A1_TOUT2)],
    'Simplifier 12x²/(4x), 6ab/(9a), 15x/(10x²) (erreurs : lettre non simplifiée, nombres'
    ' soustraits, quotient inversé)', delay=60))


# =============================================================================================
# B. Double distributivité · Cours et Méthodes, 3-013
# =============================================================================================

ajouter('C3-cours-carte-developper', modele(
    'Cours : développer une expression', N_DEV, '3-013', 1,
    [carte_v('Que veut dire **développer** une expression ? Comment développe-t-on $k(a+b)$ et'
             ' $(a+b)(c+d)$ ?',
             [r'**Développer**, c\'est transformer un **produit** en **somme**.',
              r'Simple distributivité : $k(a+b)=ka+kb$.',
              r'Double distributivité : $(a+b)(c+d)=ac+ad+bc+bd$. Chaque terme de la première'
              r' parenthèse multiplie chaque terme de la seconde : **quatre produits**.',
              r'Un signe « $-$ » devant un produit : on développe le produit **entre'
              r' parenthèses**, puis on enlève les parenthèses en changeant tous les signes.'
              r' Exemple : $5-(x+1)(x+2)=5-(x^2+3x+2)=-x^2-3x+3$.'],
             'Pense aux flèches qui relient chaque terme de la première parenthèse à chaque terme'
             ' de la seconde.')],
    [], 'Carte de cours : développer = produit → somme, k(a + b), (a + b)(c + d) et ses quatre'
    ' produits, signe − devant un produit', cours=True, carte=True))

H_C4 = ('Chaque terme de la première parenthèse multiplie chaque terme de la seconde ; un « $-$ »'
        ' devant un produit change le signe de tout le produit développé.')
ajouter('C4-cours-vrai-faux-double-distributivite', modele(
    'Cours : vrai ou faux sur la double distributivité', N_DEV, '3-013', 1,
    [vrai_faux(r'$(x+2)(x+3)=x^2+6$', False,
               [r'Il manque les produits croisés $x\times 3$ et $2\times x$.',
                r'$(x+2)(x+3)=x^2+3x+2x+6=x^2+5x+6$.'], H_C4),
     vrai_faux(r'$(x+2)(x+3)=x^2+5x+6$', True,
               [r'$(x+2)(x+3)=x\times x+x\times 3+2\times x+2\times 3$.',
                r'$=x^2+3x+2x+6=x^2+5x+6$.'], H_C4),
     vrai_faux(r'Développer $(a+b)(c+d)$ donne une somme de quatre produits.', True,
               [r'$(a+b)(c+d)=ac+ad+bc+bd$ : deux termes multipliés par deux termes, cela fait'
                r' quatre produits.',
                r'Ensuite, on réduit si c\'est possible.'], H_C4),
     vrai_faux(r'$5-(x+1)(x+2)=5-x^2+3x+2$', False,
               [r'$(x+1)(x+2)=x^2+3x+2$, et le « $-$ » change le signe de **tous** ses termes.',
                r'$5-(x+1)(x+2)=5-(x^2+3x+2)=5-x^2-3x-2=-x^2-3x+3$.'], H_C4)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : produits croisés oubliés, (x + 2)(x + 3), quatre produits, signe − devant un'
    ' produit', cours=True))

H_M1 = 'Chaque terme de la première parenthèse multiplie chaque terme de la seconde.'
ajouter('M1-methode-quels-produits-calculer', modele(
    'Méthode : les produits à calculer pour développer (a + b)(c + d)', N_DEV, '3-013', 2,
    [choix(r'Pour développer $(2x+1)(x-3)$, quels produits faut-il calculer ?',
           r'$2x\times x$, $2x\times(-3)$, $1\times x$ et $1\times(-3)$',
           [r'$2x\times x$ et $1\times(-3)$ seulement',
            r'$2x\times 1$ et $x\times(-3)$',
            r'$2x\times(-3)$ et $1\times x$ seulement'],
           [r'Chacun des deux termes $2x$ et $1$ multiplie chacun des deux termes $x$ et $-3$ :'
            r' quatre produits.',
            r'$(2x+1)(x-3)=' + c(r'2x\times x+2x\times(-3)+1\times x+1\times(-3)') + r'$.'],
           H_M1),
     choix(r'Pour développer $(x+4)(3x-2)$, quels produits faut-il calculer ?',
           r'$x\times 3x$, $x\times(-2)$, $4\times 3x$ et $4\times(-2)$',
           [r'$x\times 3x$ et $4\times(-2)$ seulement',
            r'$x\times 4$ et $3x\times(-2)$',
            r'$x\times(-2)$ et $4\times 3x$ seulement'],
           [r'Chacun des deux termes $x$ et $4$ multiplie chacun des deux termes $3x$ et $-2$ :'
            r' quatre produits.',
            r'$(x+4)(3x-2)=' + c(r'x\times 3x+x\times(-2)+4\times 3x+4\times(-2)') + r'$.'],
           H_M1)],
    specs_choix(0, 'quatre produits', ['produits croisés oubliés', 'termes d\'une même'
                                       ' parenthèse', 'seulement les croisés'])
    + specs_choix(1, 'quatre produits', ['produits croisés oubliés', 'termes d\'une même'
                                         ' parenthèse', 'seulement les croisés']),
    'Choisir les quatre produits de (a + b)(c + d) (pièges : croisés oubliés, termes d\'une même'
    ' parenthèse, croisés seuls)', cours=True, delay=45))

ajouter('M2-methode-signe-moins-devant-un-produit', modele(
    'Méthode : un signe moins devant un produit, par quoi commencer', N_DEV, '3-013', 2,
    [choix(r'Pour développer et réduire $5-(x+2)(x-1)$, par quoi commencer ?',
           r'développer $(x+2)(x-1)$ en gardant le résultat entre parenthèses',
           [r'calculer $5-x-2$', r'enlever les parenthèses de $(x+2)$ : $5-x+2(x-1)$',
            r'multiplier $5$ par $(x+2)$'],
           [r'La multiplication passe avant la soustraction : on développe d\'abord le produit.',
            r'On garde des parenthèses, car le « $-$ » porte sur tout le produit :'
            r' $5-' + c(r'(x^2+x-2)') + r'$, puis on enlève les parenthèses en changeant les'
            r' signes.'],
           'Quelle opération passe avant la soustraction ?')],
    specs_choix(0, 'développer en gardant des parenthèses',
                ['soustraction d\'abord', 'parenthèse enlevée', '5 multiplié']),
    'Signe − devant un produit : développer d\'abord le produit, entre parenthèses (pièges :'
    ' soustraire d\'abord, enlever une parenthèse, multiplier par 5)', cours=True, delay=45))

ETAPES_M3 = [r'On développe le produit : $2x-(x^2-x+3x-3)$.',
             r'On réduit dans les parenthèses : $2x-(x^2+2x-3)$.',
             r'On enlève les parenthèses en changeant tous les signes : $2x-x^2-2x+3$.',
             r'On réduit : $-x^2+3$.']
ajouter('M3-methode-ranger-developper-et-reduire', modele(
    'Méthode : développer et réduire, étape par étape', N_DEV, '3-013', 2,
    [ranger(r'On veut développer et réduire $2x-(x+3)(x-1)$. Remets les étapes dans l\'ordre.',
            ETAPES_M3,
            [r'On développe d\'abord le produit, entre parenthèses, et on le réduit.',
             r'Puis on enlève les parenthèses en changeant les signes et on réduit :'
             r' $2x-(x+3)(x-1)=' + c('-x^2+3') + r'$.'],
            'La multiplication passe avant la soustraction.')],
    specs_ranger(0, ORDRES['M3']) if ORDRES['M3'] else [],
    'Étapes à ranger : développer le produit, réduire dans les parenthèses, enlever les'
    ' parenthèses, réduire', cours=True, delay=60))


# =============================================================================================
# C. Factoriser · Cours et Méthodes, 3-054
# =============================================================================================

ajouter('C5-cours-carte-factoriser', modele(
    'Cours : factoriser une expression', N_FACT, '3-054', 1,
    [carte_v('Que veut dire **factoriser** une expression ? Comment factorise-t-on $ka+kb$ ?',
             [r'**Factoriser**, c\'est transformer une **somme** en **produit**.',
              r'On repère un **facteur commun** $k$ : $ka+kb=k(a+b)$.',
              r'Le facteur commun peut être une parenthèse :'
              r' $(x+3)(2x-1)+(x+3)(x+5)=(x+3)\left[(2x-1)+(x+5)\right]=(x+3)(3x+4)$.',
              r'Pour le voir, on peut écrire $(x+3)^2=(x+3)(x+3)$ et $(x+3)=(x+3)\times 1$.'],
             'Cherche ce qui multiplie chacun des termes de la somme.')],
    [], 'Carte de cours : factoriser = somme → produit, ka + kb = k(a + b), facteur commun entre'
    ' parenthèses, (x + 3)² = (x + 3)(x + 3), (x + 3) = (x + 3) × 1', cours=True, carte=True))

H_C6 = 'Un facteur commun doit multiplier **chacun** des termes de la somme.'
ajouter('C6-cours-vrai-faux-factoriser', modele(
    'Cours : vrai ou faux sur la factorisation', N_FACT, '3-054', 1,
    [vrai_faux(r'Factoriser une expression, c\'est la transformer en produit.', True,
               [r'Factoriser transforme une somme en **produit** ; développer fait l\'inverse.',
                r'Exemple : $3x+6=3(x+2)$.'], H_C6),
     vrai_faux(r'$3(x+1)+x(x+1)=(x+1)(3+x)$', True,
               [r'$(x+1)$ multiplie chacun des deux termes : c\'est un facteur commun.',
                r'$3(x+1)+x(x+1)=(x+1)(3+x)$.'], H_C6),
     vrai_faux(r'$(x+2)(x-1)+4$ se factorise par $(x+2)$.', False,
               [r'$(x+2)$ multiplie le premier terme, mais pas le second, $4$.',
                r'Ce n\'est pas un facteur commun : on ne peut pas factoriser par $(x+2)$.'],
               H_C6)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : factoriser = transformer en produit, facteur commun (x + 1), (x + 2) n\'est'
    ' pas commun', cours=True))

H_M4 = 'Le facteur commun multiplie chacun des deux termes de la somme.'
ajouter('M4-methode-quel-facteur-commun', modele(
    'Méthode : repérer le facteur commun', N_FACT, '3-054', 2,
    [choix(r'Quel est le facteur commun de $(x+3)(2x-1)+(x+3)(x+5)$ ?', r'$x+3$',
           [r'$x$', r'$2x-1$', r'$x+5$'],
           [r'$(x+3)$ multiplie chacun des deux termes.',
            r'Le facteur commun est $' + c('x+3') + r'$.'], H_M4),
     choix(r'Quel est le facteur commun de $(2x-1)^2-(2x-1)(x+4)$ ?', r'$2x-1$',
           [r'$(2x-1)^2$', r'$x+4$', r'$x$'],
           [r'$(2x-1)^2=(2x-1)(2x-1)$ : $(2x-1)$ multiplie chacun des deux termes.',
            r'Le facteur commun est $' + c('2x-1') + r'$, pas son carré.'], H_M4),
     choix(r'Quel est le facteur commun de $5(x-2)+x(x-2)$ ?', r'$x-2$',
           [r'$5$', r'$x$', r'$5x$'],
           [r'$(x-2)$ multiplie chacun des deux termes ; $5$ et $x$ n\'en multiplient qu\'un.',
            r'Le facteur commun est $' + c('x-2') + r'$.'], H_M4)],
    specs_choix(0, 'x + 3', ['x', 'facteur non commun 2x − 1', 'facteur non commun x + 5'])
    + specs_choix(1, '2x − 1', ['le carré', 'facteur non commun', 'x'])
    + specs_choix(2, 'x − 2', ['5', 'x', '5x']),
    'Repérer le facteur commun (pièges : x, le facteur non commun, le carré entier)', cours=True,
    delay=45))

ETAPES_M5 = [r'On repère le facteur commun : $(x+3)$.',
             r'On l\'écrit devant des crochets : $(x+3)\left[(2x-1)-(x+5)\right]$.',
             r'On enlève les parenthèses dans les crochets, en changeant les signes après le'
             r' « $-$ » : $(x+3)(2x-1-x-5)$.',
             r'On réduit : $(x+3)(x-6)$.']
ajouter('M5-methode-ranger-factoriser', modele(
    'Méthode : factoriser par un facteur commun, étape par étape', N_FACT, '3-054', 2,
    [ranger(r'On veut factoriser $(x+3)(2x-1)-(x+3)(x+5)$. Remets les étapes dans l\'ordre.',
            ETAPES_M5,
            [r'On repère le facteur commun et on recopie ce qui reste entre crochets.',
             r'Le « $-$ » change le signe des deux termes de $(x+5)$ :'
             r' $(x+3)(2x-1)-(x+3)(x+5)=' + c('(x+3)(x-6)') + r'$.'],
            'Commence par chercher ce qui multiplie les deux termes.')],
    specs_ranger(0, ORDRES['M5']) if ORDRES['M5'] else [],
    'Étapes à ranger : facteur commun, crochets, enlever les parenthèses, réduire', cours=True,
    delay=60))


# =============================================================================================
# D. Identités remarquables, développer · 3-016
# =============================================================================================

FIG_C7 = figure(
    'Carré de côté a + b découpé en un carré de côté a, un carré de côté b et deux rectangles'
    ' de côtés a et b.',
    ['P0 = point(2, 0.6, visible=faux)', 'P1 = point(8, 0.6, visible=faux)',
     'P2 = point(8, 6.6, visible=faux)', 'P3 = point(2, 6.6, visible=faux)',
     'Q0 = point(5.6, 0.6, visible=faux)', 'Q1 = point(5.6, 6.6, visible=faux)',
     'R0 = point(2, 4.2, visible=faux)', 'R1 = point(8, 4.2, visible=faux)',
     'segment(P0, P1)', 'segment(P1, P2)', 'segment(P2, P3)', 'segment(P3, P0)',
     'segment(Q0, Q1)', 'segment(R0, R1)',
     'texte(3.8, 2.4, "a²")', 'texte(6.8, 2.4, "ab")', 'texte(3.8, 5.4, "ab")',
     'texte(6.8, 5.4, "b²")', 'texte(3.8, 0.25, "a")', 'texte(6.8, 0.25, "b")',
     'texte(1.6, 2.4, "a")', 'texte(1.6, 5.4, "b")'])
ajouter('C7-cours-carte-identites-remarquables', modele(
    'Cours : les trois identités remarquables', N_ID, '3-016', 1,
    [carte_v('Énonce les trois identités remarquables.' + FIG_C7,
             [r'$(a+b)^2=a^2+2ab+b^2$ : la figure le montre, l\'aire du grand carré est'
              r' $a^2+ab+ab+b^2$.',
              r'$(a-b)^2=a^2-2ab+b^2$.',
              r'$(a+b)(a-b)=a^2-b^2$.',
              r'De gauche à droite, on **développe** ; de droite à gauche, on **factorise**.'],
             'Regarde les quatre morceaux du grand carré.')],
    [], 'Carte de cours : (a + b)², (a − b)², (a + b)(a − b), lues dans les deux sens, figure du'
    ' carré de côté a + b', cours=True, carte=True))

H_C8 = 'Le carré d\'une somme n\'est pas la somme des carrés : pense au double produit.'
ajouter('C8-cours-vrai-faux-identites-remarquables', modele(
    'Cours : vrai ou faux sur les identités remarquables', N_ID, '3-016', 1,
    [vrai_faux(r'$(a+b)^2=a^2+b^2$', False,
               [r'Il manque le double produit : $(a+b)^2=a^2+2ab+b^2$.',
                r'Exemple : $(1+2)^2=9$, mais $1^2+2^2=5$.'], H_C8),
     vrai_faux(r'$(x-3)^2=x^2-6x+9$', True,
               [r'$(a-b)^2=a^2-2ab+b^2$ avec $a=x$ et $b=3$.',
                r'$(x-3)^2=x^2-2\times x\times 3+3^2=x^2-6x+9$.'], H_C8),
     vrai_faux(r'$(x+5)(x-5)=x^2-25$', True,
               [r'$(a+b)(a-b)=a^2-b^2$ avec $a=x$ et $b=5$.',
                r'$(x+5)(x-5)=x^2-5^2=x^2-25$.'], H_C8),
     vrai_faux(r'$(2x)^2=2x^2$', False,
               [r'Le carré porte sur $2$ et sur $x$ : $(2x)^2=2x\times 2x$.',
                r'$(2x)^2=4x^2$.'], H_C8)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : (a + b)² ≠ a² + b², (x − 3)², (x + 5)(x − 5), (2x)² = 4x²', cours=True))

I_PLUS = r'$(a+b)^2=a^2+2ab+b^2$'
I_MOINS = r'$(a-b)^2=a^2-2ab+b^2$'
I_DIFF = r'$(a+b)(a-b)=a^2-b^2$'
H_M6 = 'Regarde la forme de l\'expression : un carré d\'une somme, d\'une différence, ou un produit d\'une somme par une différence ?'
ajouter('M6-methode-quelle-identite-pour-developper', modele(
    'Méthode : quelle identité remarquable pour développer', N_ID, '3-016', 2,
    [choix(r'Pour développer $(3x-2)^2$, quelle identité utiliser ?',
           I_MOINS + r' avec $a=3x$ et $b=2$',
           [I_PLUS + r' avec $a=3x$ et $b=2$', I_MOINS + r' avec $a=3$ et $b=2$',
            I_DIFF + r' avec $a=3x$ et $b=2$'],
           [r'C\'est le carré d\'une **différence** : ' + I_MOINS + r'.',
            r'Le premier terme est $a=' + c('3x') + r'$ en entier, pas seulement $3$ ;'
            r' $b=2$.'], H_M6),
     choix(r'Pour développer $(x+7)(x-7)$, quelle identité utiliser ?',
           I_DIFF + r' avec $a=x$ et $b=7$',
           [I_MOINS + r' avec $a=x$ et $b=7$', I_PLUS + r' avec $a=x$ et $b=7$',
            I_DIFF + r' avec $a=7$ et $b=x$'],
           [r'C\'est le produit d\'une **somme** par une **différence** des mêmes termes : '
            + I_DIFF + r'.',
            r'$a=x$ est le terme qui ne change pas de signe, $b=7$ celui qui change : le résultat'
            r' est $' + c('x^2-49') + r'$.'], H_M6),
     choix(r'Pour développer $(2x+5)^2$, quelle identité utiliser ?',
           I_PLUS + r' avec $a=2x$ et $b=5$',
           [I_DIFF + r' avec $a=2x$ et $b=5$', I_PLUS + r' avec $a=2$ et $b=5$',
            I_MOINS + r' avec $a=2x$ et $b=5$'],
           [r'C\'est le carré d\'une **somme** : ' + I_PLUS + r'.',
            r'Le premier terme est $a=' + c('2x') + r'$ en entier ; $b=5$.'], H_M6)],
    specs_choix(0, '(a − b)², a = 3x', ['identité voisine (a + b)²', 'a = 3', '(a + b)(a − b)'])
    + specs_choix(1, '(a + b)(a − b), a = x', ['(a − b)²', '(a + b)²', 'a et b échangés'])
    + specs_choix(2, '(a + b)², a = 2x', ['(a + b)(a − b)', 'a = 2', '(a − b)²']),
    'Reconnaître l\'identité et ses termes a et b (pièges : identité voisine, a = 3 au lieu de'
    ' 3x, a et b échangés)', cours=True, delay=45))

# P1 — aire d'un carré agrandi ou réduit
M_P1_DP = ('Tu as oublié le double produit : le carré d\'une somme ou d\'une différence n\'est pas'
           ' la somme ou la différence des carrés.')
M_P1_K2 = ('Le dernier terme est le carré du nombre ajouté ou retiré : il faut l\'élever au'
           ' carré.')
M_P1_2 = 'Dans le double produit $2ab$, n\'oublie pas le facteur $2$.'
M_P1_SIGNE = ('Le « $-$ » devant $(x-{{k}})^2$ change le signe de tous ses termes, $+{{eval:k^2}}$'
              ' compris.')
ENONCE_P1_0 = (r'Un carré a des côtés de $x$ cm. On allonge chacun de ses côtés de ${{k}}$ cm.'
               '\n\nDe combien son aire augmente-t-elle ? Exprime cette augmentation en'
               ' fonction de $x$, sous forme développée et réduite (une expression qu\'on peut'
               ' encore réduire est refusée).\n\n$?~\\unit{cm^2}$')
ENONCE_P1_1 = (r'Un carré a des côtés de $x$ cm, avec $x>{{k}}$. On raccourcit chacun de ses côtés'
               r' de ${{k}}$ cm.'
               '\n\nDe combien son aire diminue-t-elle ? Exprime cette diminution en fonction de'
               ' $x$, sous forme développée et réduite (une expression qu\'on peut encore réduire'
               ' est refusée).\n\n$?~\\unit{cm^2}$')
ajouter('P1-probleme-aire-d-un-carre-agrandi', modele(
    'Problème : de combien l\'aire d\'un carré change-t-elle ?', N_ID, '3-016', 3,
    [variation(ENONCE_P1_0,
               [case('{{eval:2*k}}x+{{eval:k^2}}',
                     [erreur('{{eval:k^2}}', M_P1_DP, 'Double produit oublié'),
                      erreur('{{eval:2*k}}x+{{k}}', M_P1_K2, 'Dernier terme non élevé au carré'),
                      erreur('{{k}}x+{{eval:k^2}}', M_P1_2, 'Facteur 2 oublié')])],
               [r'Nouvelle aire : $(x+{{k}})^2=x^2+{{eval:2*k}}x+{{eval:k^2}}$.',
                r'Augmentation : $(x+{{k}})^2-x^2=x^2+{{eval:2*k}}x+{{eval:k^2}}-x^2='
                + c('{{eval:2*k}}x+{{eval:k^2}}') + r'$ cm².'],
               'Écris la nouvelle aire, puis retranche l\'ancienne.',
               [var('k', '2..6')]),
     variation(ENONCE_P1_1,
               [case('{{eval:2*k}}x-{{eval:k^2}}',
                     [erreur('{{eval:k^2}}', M_P1_DP, 'Double produit oublié'),
                      erreur('{{eval:2*k}}x+{{eval:k^2}}', M_P1_SIGNE, 'Signe du dernier terme'),
                      erreur('{{k}}x-{{eval:k^2}}', M_P1_2, 'Facteur 2 oublié')])],
               [r'Nouvelle aire : $(x-{{k}})^2=x^2-{{eval:2*k}}x+{{eval:k^2}}$.',
                r'Diminution : $x^2-(x-{{k}})^2=x^2-x^2+{{eval:2*k}}x-{{eval:k^2}}='
                + c('{{eval:2*k}}x-{{eval:k^2}}') + r'$ cm².'],
               'Écris la nouvelle aire, puis retranche-la de l\'ancienne.',
               [var('k', '2..5')])],
    [spec('v0 : k = 3', 0, '6x+9', 'correct', {'k': 3}),
     spec('v0 : ordre libre', 0, '9+6x', 'correct', {'k': 3}),
     spec('v0 : non réduit', 0, '(x+3)^2-x^2', 'bad_form', {'k': 3}, violations=['form']),
     spec('Erreur : double produit oublié', 0, '9', 'incorrect', {'k': 3}, M_P1_DP),
     spec('Erreur : 3 non élevé au carré', 0, '6x+3', 'incorrect', {'k': 3}, M_P1_K2),
     spec('Erreur : facteur 2 oublié', 0, '3x+9', 'incorrect', {'k': 3}, M_P1_2),
     spec('v1 : k = 2', 1, '4x-4', 'correct', {'k': 2}),
     spec('Erreur : double produit oublié', 1, '4', 'incorrect', {'k': 2}, M_P1_DP),
     spec('Erreur : signe du dernier terme', 1, '4x+4', 'incorrect', {'k': 2},
          'Le « $-$ » devant $(x-2)^2$ change le signe de tous ses termes, $+4$ compris.'),
     spec('Erreur : facteur 2 oublié', 1, '2x-4', 'incorrect', {'k': 2}, M_P1_2)],
    'Augmentation (x + k)² − x² ou diminution x² − (x − k)² de l\'aire d\'un carré (erreurs :'
    ' double produit oublié, k non élevé au carré, signe, facteur 2)', delay=120))


# =============================================================================================
# E. Identités remarquables, factoriser · 3-058
# =============================================================================================

H_M7 = 'Compte les termes et cherche des carrés : $a^2-b^2$ a deux termes, $a^2\\pm 2ab+b^2$ en a trois.'
ajouter('M7-methode-quelle-identite-pour-factoriser', modele(
    'Méthode : quelle identité remarquable pour factoriser', N_ID, '3-058', 2,
    [choix(r'Pour factoriser $x^2-49$, quelle forme reconnaître ?',
           r'$a^2-b^2$ avec $a=x$ et $b=7$',
           [r'$a^2-2ab+b^2$ avec $a=x$ et $b=7$', r'$a^2+2ab+b^2$ avec $a=x$ et $b=7$',
            r'aucune : on met $x$ en facteur'],
           [r'Deux carrés séparés par un « $-$ » : $x^2-7^2$.',
            r'$x^2-49=' + c('(x+7)(x-7)') + r'$.'], H_M7),
     choix(r'Pour factoriser $x^2+10x+25$, quelle forme reconnaître ?',
           r'$a^2+2ab+b^2$ avec $a=x$ et $b=5$',
           [r'$a^2-b^2$ avec $a=x$ et $b=5$', r'$a^2-2ab+b^2$ avec $a=x$ et $b=5$',
            r'aucune : on met $x$ en facteur'],
           [r'$x^2$ et $25=5^2$ sont des carrés, et $10x=2\times x\times 5$ est le double'
            r' produit.',
            r'$x^2+10x+25=' + c('(x+5)^2') + r'$.'], H_M7),
     choix(r'Pour factoriser $9x^2-12x+4$, quelle forme reconnaître ?',
           r'$a^2-2ab+b^2$ avec $a=3x$ et $b=2$',
           [r'$a^2+2ab+b^2$ avec $a=3x$ et $b=2$', r'$a^2-b^2$ avec $a=3x$ et $b=2$',
            r'aucune : on met $x$ en facteur'],
           [r'$9x^2=(3x)^2$ et $4=2^2$ sont des carrés, et $12x=2\times 3x\times 2$ est le double'
            r' produit, précédé d\'un « $-$ ».',
            r'$9x^2-12x+4=' + c('(3x-2)^2') + r'$.'], H_M7)],
    specs_choix(0, 'a² − b²', ['a² − 2ab + b²', 'a² + 2ab + b²', 'x en facteur'])
    + specs_choix(1, 'a² + 2ab + b²', ['a² − b²', 'a² − 2ab + b²', 'x en facteur'])
    + specs_choix(2, 'a² − 2ab + b²', ['a² + 2ab + b²', 'a² − b²', 'x en facteur']),
    'Reconnaître a² − b², a² + 2ab + b², a² − 2ab + b² (pièges : identité voisine, « aucune »,'
    ' facteur commun x)', cours=True, delay=45))

H_M8 = 'Avant de conclure, vérifie le double produit $2ab$.'
ajouter('M8-methode-verifier-le-double-produit', modele(
    'Méthode : vérifier le double produit avant de factoriser', N_ID, '3-058', 2,
    [choix(r'$x^2+6x+4$ se factorise-t-il avec une identité remarquable ?',
           r'non : $4=2^2$, mais $2\times x\times 2=4x$, pas $6x$',
           [r'oui : $(x+2)^2$', r'oui : $(x+3)^2$', r'oui : $(x+2)(x-2)$'],
           [r'Si c\'était $(x+2)^2$, le double produit serait $2\times x\times 2=4x$ ; si c\'était'
            r' $(x+3)^2$, le dernier terme serait $9$.',
            r'Ni l\'un ni l\'autre : $' + c(r'\text{pas d\'identité remarquable}') + r'$.'], H_M8),
     choix(r'$x^2-6x+4$ se factorise-t-il avec une identité remarquable ?',
           r'non : $4=2^2$, mais $2\times x\times 2=4x$, pas $6x$',
           [r'oui : $(x-2)^2$', r'oui : $(x-3)^2$', r'oui : $(x+2)(x-2)$'],
           [r'Si c\'était $(x-2)^2$, le double produit serait $2\times x\times 2=4x$ ; si c\'était'
            r' $(x-3)^2$, le dernier terme serait $9$.',
            r'Ni l\'un ni l\'autre : $' + c(r'\text{pas d\'identité remarquable}') + r'$.'], H_M8)],
    specs_choix(0, 'non', ['(x + 2)²', '(x + 3)²', '(x + 2)(x − 2)'])
    + specs_choix(1, 'non', ['(x − 2)²', '(x − 3)²', '(x + 2)(x − 2)']),
    'x² ± 6x + 4 : les carrés sont là, mais le double produit ne convient pas (pièges : (x ± 2)²,'
    ' (x ± 3)², (x + 2)(x − 2))', cours=True, delay=45))

# P2 — allée autour d'une pelouse
FIG_P2_0 = figure(
    'Pelouse carrée de côté x au centre, entourée d\'une allée de largeur constante.',
    ['P0 = point(2, 0.3, visible=faux)', 'P1 = point(8, 0.3, visible=faux)',
     'P2 = point(8, 6.3, visible=faux)', 'P3 = point(2, 6.3, visible=faux)',
     'Q0 = point(3.2, 1.5, visible=faux)', 'Q1 = point(6.8, 1.5, visible=faux)',
     'Q2 = point(6.8, 5.1, visible=faux)', 'Q3 = point(3.2, 5.1, visible=faux)',
     'polygone(P0, P1, P2, P3, couleur="noir", remplissage="gris", opacite_fond=0.25)',
     'polygone(Q0, Q1, Q2, Q3, couleur="noir", remplissage="vert", opacite_fond=0.35)',
     'texte(5, 3.3, "pelouse")', 'texte(5, 1.85, "x")', 'texte(5, 5.7, "allée")'])
M_P2_SOM = ('Le carré d\'une somme n\'est pas la somme des carrés : il manque le double'
            ' produit.')
M_P2_UNE = ('L\'allée est des deux côtés de la pelouse : le côté du grand carré est'
            ' $x+{{eval:2*w}}$, pas $x+{{w}}$.')
M_P2_COINS = ('Tu as oublié les quatre coins de l\'allée, des carrés de côté ${{w}}$ m.')
M_P2_FACT = 'Tu n\'as pas divisé le second terme par ${{eval:4*w}}$ : développe ta réponse pour vérifier.'
ENONCE_P2_0 = (r'Une pelouse carrée a des côtés de $x$ m. Elle est entourée d\'une allée de ${{w}}$ m'
               r' de large. La figure n\'est pas à l\'échelle.' + FIG_P2_0
               + '\n\nExprime l\'aire de l\'allée en fonction de $x$, sous forme développée et'
               ' réduite.\n\n$?~\\unit{m^2}$\n\nÉcris ensuite cette aire sous forme factorisée,'
               ' en factorisant le plus possible.\n\n$?~\\unit{m^2}$')
FIG_P2_1 = figure(
    'Terrain carré de côté x ; une allée de largeur constante longe ses bords, à l\'intérieur ;'
    ' pelouse carrée au centre.',
    ['P0 = point(2, 0.3, visible=faux)', 'P1 = point(8, 0.3, visible=faux)',
     'P2 = point(8, 6.3, visible=faux)', 'P3 = point(2, 6.3, visible=faux)',
     'Q0 = point(3.2, 1.5, visible=faux)', 'Q1 = point(6.8, 1.5, visible=faux)',
     'Q2 = point(6.8, 5.1, visible=faux)', 'Q3 = point(3.2, 5.1, visible=faux)',
     'polygone(P0, P1, P2, P3, couleur="noir", remplissage="gris", opacite_fond=0.25)',
     'polygone(Q0, Q1, Q2, Q3, couleur="noir", remplissage="vert", opacite_fond=0.35)',
     'texte(5, 3.3, "pelouse")', 'texte(5, 0.05, "x")', 'texte(5, 5.7, "allée")'])
M_P2_DIFF = ('$(a-b)^2$ n\'est pas $a^2-b^2$ : il manque le double produit.')
M_P2_UNE_1 = ('L\'allée est des deux côtés de la pelouse : le côté de la pelouse est'
              ' $x-{{eval:2*w}}$, pas $x-{{w}}$.')
M_P2_COINS_1 = ('Tu as compté deux fois les quatre coins de l\'allée, des carrés de côté ${{w}}$ m.')
ENONCE_P2_1 = (r'Un terrain carré a des côtés de $x$ m, avec $x>{{eval:2*w}}$. Une allée de ${{w}}$ m'
               r' de large longe ses quatre bords, à l\'intérieur ; le reste est une pelouse. La'
               r' figure n\'est pas à l\'échelle.' + FIG_P2_1
               + '\n\nExprime l\'aire de l\'allée en fonction de $x$, sous forme développée et'
               ' réduite.\n\n$?~\\unit{m^2}$\n\nÉcris ensuite cette aire sous forme factorisée,'
               ' en factorisant le plus possible.\n\n$?~\\unit{m^2}$')


def p2_specs():
    v0 = {'w': 2}
    j0 = ['8x+16', '8(x+2)']
    v1 = {'w': 1}
    j1 = ['4x-4', '4(x-1)']
    return ([spec('v0 : w = 2', 0, j0, 'correct', v0),
             spec('v0 : forme factorisée incomplète', 0, ['8x+16', '4(2x+4)'], 'bad_form', v0,
                  violations=['form'])]
            + specs_erreurs(0, v0, j0, 0, [
                ('16', M_P2_SOM, 'carré d\'une somme'),
                ('4x+4', 'L\'allée est des deux côtés de la pelouse : le côté du grand carré est'
                 ' $x + 4$, pas $x + 2$.', 'largeur comptée une fois'),
                ('8x', 'Tu as oublié les quatre coins de l\'allée, des carrés de côté $2$ m.',
                 'coins oubliés')])
            + specs_erreurs(0, v0, j0, 1, [
                ('8(x+16)', 'Tu n\'as pas divisé le second terme par $8$ : développe ta réponse'
                 ' pour vérifier.', 'second terme non divisé')])
            + [spec('v1 : w = 1', 1, j1, 'correct', v1)]
            + specs_erreurs(1, v1, j1, 0, [
                ('4', M_P2_DIFF, 'carré d\'une différence'),
                ('2x-1', 'L\'allée est des deux côtés de la pelouse : le côté de la pelouse est'
                 ' $x - 2$, pas $x - 1$.', 'largeur comptée une fois'),
                ('4x', 'Tu as compté deux fois les quatre coins de l\'allée, des carrés de côté'
                 ' $1$ m.', 'coins comptés deux fois')])
            + specs_erreurs(1, v1, j1, 1, [
                ('4(x-4)', 'Tu n\'as pas divisé le second terme par $4$ : développe ta réponse'
                 ' pour vérifier.', 'second terme non divisé')]))


ajouter('P2-probleme-allee-autour-d-une-pelouse', modele(
    'Problème : l\'aire d\'une allée autour d\'une pelouse', N_ID, '3-058', 3,
    [variation(ENONCE_P2_0,
               [case('{{eval:4*w}}x+{{eval:4*w^2}}',
                     [erreur('{{eval:4*w^2}}', M_P2_SOM, 'Carré d\'une somme pris pour la somme'
                             ' des carrés'),
                      erreur('{{eval:2*w}}x+{{eval:w^2}}', M_P2_UNE, 'Largeur comptée une fois'),
                      erreur('{{eval:4*w}}x', M_P2_COINS, 'Coins oubliés')]),
                case('{{eval:4*w}}(x+{{w}})',
                     [erreur('{{eval:4*w}}(x+{{eval:4*w^2}})', M_P2_FACT,
                             'Second terme non divisé')])],
               [r'Le grand carré a des côtés de $x+{{eval:2*w}}$ m : l\'aire de l\'allée est'
                r' $(x+{{eval:2*w}})^2-x^2=x^2+{{eval:4*w}}x+{{eval:4*w^2}}-x^2='
                + c('{{eval:4*w}}x+{{eval:4*w^2}}') + r'$ m².',
                r'Facteur commun ${{eval:4*w}}$ : ${{eval:4*w}}x+{{eval:4*w^2}}='
                + c('{{eval:4*w}}(x+{{w}})') + r'$ m².',
                r'On peut aussi factoriser $a^2-b^2$ : $(x+{{eval:2*w}}-x)(x+{{eval:2*w}}+x)='
                r'{{eval:2*w}}(2x+{{eval:2*w}})={{eval:4*w}}(x+{{w}})$.'],
               'Aire de l\'allée = aire du grand carré − aire de la pelouse. Quel est le côté du'
               ' grand carré ?',
               [var('w', '1..4')]),
     variation(ENONCE_P2_1,
               [case('{{eval:4*w}}x-{{eval:4*w^2}}',
                     [erreur('{{eval:4*w^2}}', M_P2_DIFF, 'Carré d\'une différence pris pour la'
                             ' différence des carrés'),
                      erreur('{{eval:2*w}}x-{{eval:w^2}}', M_P2_UNE_1, 'Largeur comptée une fois'),
                      erreur('{{eval:4*w}}x', M_P2_COINS_1, 'Coins comptés deux fois')]),
                case('{{eval:4*w}}(x-{{w}})',
                     [erreur('{{eval:4*w}}(x-{{eval:4*w^2}})', M_P2_FACT,
                             'Second terme non divisé')])],
               [r'La pelouse a des côtés de $x-{{eval:2*w}}$ m : l\'aire de l\'allée est'
                r' $x^2-(x-{{eval:2*w}})^2=x^2-x^2+{{eval:4*w}}x-{{eval:4*w^2}}='
                + c('{{eval:4*w}}x-{{eval:4*w^2}}') + r'$ m².',
                r'Facteur commun ${{eval:4*w}}$ : ${{eval:4*w}}x-{{eval:4*w^2}}='
                + c('{{eval:4*w}}(x-{{w}})') + r'$ m².'],
               'Aire de l\'allée = aire du terrain − aire de la pelouse. Quel est le côté de la'
               ' pelouse ?',
               [var('w', '1..3')])],
    p2_specs(),
    'Aire d\'une allée autour d\'une pelouse (extérieure ou intérieure), développée puis'
    ' factorisée (erreurs : carré d\'une somme, largeur comptée une fois, coins)', delay=180))

# S1 — identité de Sophie Germain
M_S1_DP = 'Tu as oublié le double produit $2ab$.'
M_S1_2 = 'Dans le double produit $2ab$, n\'oublie pas le facteur $2$.'
M_S1_X = 'Le double produit est $2\\times x^2\\times {{b}}$ : il contient $x^2$, pas $x$.'
M_S1_CAR = ('On cherche le nombre dont le carré vaut ${{eval:4*c^2}}x^2$ : c\'est la quantité entre'
            ' parenthèses, avant le carré.')
M_S1_RAC = 'Le carré doit valoir ${{eval:4*c^2}}x^2$ : ta réponse au carré ne donne pas cela.'
M_S1_XO = 'Tu as oublié la lettre : le carré doit valoir ${{eval:4*c^2}}x^2$.'
M_S1_4X2 = ('Dans $a^2-b^2=(a-b)(a+b)$, $b$ est ${{eval:2*c}}x$, pas son carré'
            ' ${{eval:4*c^2}}x^2$.')
M_S1_MEME = 'Les deux facteurs de $a^2-b^2$ sont $a-b$ et $a+b$ : un « $-$ » et un « $+$ ».'
M_S1_B = ('Seul $b={{eval:2*c}}x$ change de signe d\'un facteur à l\'autre ; $a=x^2+{{b}}$ reste'
          ' le même.')


def s1(cc):
    b = 2 * cc * cc       # a = x² + b
    q = 2 * cc            # b de l'identité = q x
    n = 4 * cc ** 4       # A = x⁴ + n
    v = {'c': cc, 'b': b}
    enonce = ('L\'identité de Sophie Germain permet de factoriser certaines expressions qui ne'
              ' semblent pas factorisables. On veut factoriser $A=x^4+' + str(n) + '$.'
              '\n\n1. Développe $(x^2+' + str(b) + ')^2$ (forme réduite).\n\n$?$'
              '\n\n2. Complète : $A$ est une différence de deux carrés,'
              ' $A=(x^2+' + str(b) + ')^2-(?)^2$.'
              '\n\n3. Factorise $A$ avec l\'identité $a^2-b^2$, en factorisant le plus possible.'
              '\n\n$?$')
    j = ['x^4+{0}x^2+{1}'.format(4 * cc * cc, n), '{0}x'.format(q),
         '(x^2-{0}x+{1})(x^2+{0}x+{1})'.format(q, b)]
    blanks = [
        case(j[0], [erreur('x^4+{0}'.format(n), M_S1_DP, 'Double produit oublié'),
                    erreur('x^4+{0}x^2+{1}'.format(2 * cc * cc, n), M_S1_2, 'Facteur 2 oublié'),
                    erreur('x^4+{0}x+{1}'.format(4 * cc * cc, n), M_S1_X, 'x au lieu de x²')]),
        case(j[1], [erreur('{0}x^2'.format(4 * cc * cc), M_S1_CAR, 'Le carré au lieu du nombre'),
                    erreur('{0}x'.format(4 * cc * cc), M_S1_RAC, 'Racine du nombre oubliée'),
                    erreur(str(q), M_S1_XO, 'Lettre oubliée')]),
        case(j[2], [erreur('(x^2+{0}-{1}x^2)(x^2+{0}+{1}x^2)'.format(b, 4 * cc * cc), M_S1_4X2,
                           'b² au lieu de b'),
                    erreur('(x^2-{0}x+{1})^2'.format(q, b), M_S1_MEME, 'Deux fois le même signe'),
                    erreur('(x^2-{0}x+{1})(x^2+{0}x-{1})'.format(q, b), M_S1_B,
                           'Signe du nombre changé')])]
    steps = [r'$(x^2+' + str(b) + r')^2=(x^2)^2+2\times x^2\times ' + str(b) + r'+' + str(b)
             + r'^2=' + c(j[0]) + r'$.',
             r'Donc $A=x^4+' + str(n) + r'=(x^2+' + str(b) + r')^2-' + str(4 * cc * cc)
             + r'x^2$, et $' + str(4 * cc * cc) + r'x^2=(' + c(j[1]) + r')^2$.',
             r'Avec $a=x^2+' + str(b) + r'$ et $b=' + str(q) + r'x$ :'
             r' $A=(x^2+' + str(b) + r'-' + str(q) + r'x)(x^2+' + str(b) + r'+' + str(q)
             + r'x)=' + c(j[2]) + r'$.']
    hint = (r'Compare $(x^2+' + str(b) + r')^2$ et $A$ : que faut-il retrancher pour retrouver'
            r' $A$ ?')
    return variation(enonce, blanks, steps, hint), v, j, n


def s1_specs(vi, cc, j):
    b = 2 * cc * cc
    q = 2 * cc
    n = 4 * cc ** 4
    k2 = 4 * cc * cc
    out = [spec('v{0} : x⁴ + {1}'.format(vi, n), vi, j, 'correct'),
           spec('v{0} : facteurs dans l\'autre ordre'.format(vi), vi,
                [j[0], j[1], '(x^2+{0}x+{1})(x^2-{0}x+{1})'.format(q, b)], 'correct')]
    out += specs_erreurs(vi, {}, j, 0, [
        ('x^4+{0}'.format(n), M_S1_DP, 'double produit oublié'),
        ('x^4+{0}x^2+{1}'.format(2 * cc * cc, n), M_S1_2, 'facteur 2 oublié'),
        ('x^4+{0}x+{1}'.format(k2, n),
         'Le double produit est $2\\times x^2\\times {0}$ : il contient $x^2$, pas $x$.'.format(b),
         'x au lieu de x²')])
    out += specs_erreurs(vi, {}, j, 1, [
        ('{0}x^2'.format(k2), 'On cherche le nombre dont le carré vaut ${0}x^2$ : c\'est la'
         ' quantité entre parenthèses, avant le carré.'.format(k2), 'le carré'),
        ('{0}x'.format(k2), 'Le carré doit valoir ${0}x^2$ : ta réponse au carré ne donne pas'
         ' cela.'.format(k2), 'racine oubliée'),
        (str(q), 'Tu as oublié la lettre : le carré doit valoir ${0}x^2$.'.format(k2),
         'lettre oubliée')])
    out += specs_erreurs(vi, {}, j, 2, [
        ('(x^2+{0}-{1}x^2)(x^2+{0}+{1}x^2)'.format(b, k2),
         'Dans $a^2-b^2=(a-b)(a+b)$, $b$ est ${0}x$, pas son carré ${1}x^2$.'.format(q, k2),
         'b² au lieu de b'),
        ('(x^2-{0}x+{1})^2'.format(q, b), M_S1_MEME, 'même signe'),
        ('(x^2-{0}x+{1})(x^2+{0}x-{1})'.format(q, b),
         'Seul $b={0}x$ change de signe d\'un facteur à l\'autre ; $a=x^2+{1}$ reste le'
         ' même.'.format(q, b), 'signe du nombre')])
    return out


S1_V0, _, S1_J0, _ = s1(1)
S1_V1, _, S1_J1, _ = s1(2)
# Les messages portent {{b}} et {{c}} : variables fixes de chaque variation
S1_V0['variables'] = [var('c', '1'), var('b', '2')]
S1_V1['variables'] = [var('c', '2'), var('b', '8')]
ajouter('S1-probleme-identite-de-sophie-germain', modele(
    'Problème : factoriser avec l\'identité de Sophie Germain', N_ID, '3-058', 3,
    [S1_V0, S1_V1],
    s1_specs(0, 1, S1_J0) + s1_specs(1, 2, S1_J1),
    'Pour aller plus loin : x⁴ + 4 et x⁴ + 64 écrits comme différence de deux carrés, puis'
    ' factorisés (erreurs : double produit, carré au lieu du nombre, signes des facteurs)',
    delay=240))


# =============================================================================================
# F. Variables en programmation · 3-047
# =============================================================================================

H_G1 = 'Suis le programme ligne par ligne en écrivant, à chaque ligne, ce que contient chaque variable en fonction de $x$.'
M_G1_DP = 'Tu as oublié le double produit : $(x+3)^2$ n\'est pas égal à $x^2+9$.'
M_G1_2 = 'Dans le double produit $2\\times x\\times 3$, n\'oublie pas le facteur $2$.'
M_G1_PLUS = 'Le produit $(x-2)(x+2)$ vaut $x^2-4$ : le carré de $2$ se soustrait.'
M_G1_CARRE = '$y$ vaut $x-2$ et $z$ vaut $x+2$ : on multiplie deux nombres différents, ce n\'est pas un carré.'
ENONCE_G1_0 = ('La variable $x$ contient un nombre. On exécute ce programme.\n\n```scratch\n'
               'mettre [y v] à ((x) + (3))\nmettre [y v] à ((y) * (y))\n```\n\n'
               'Quelle expression donne la valeur de $y$ à la fin du programme ?')
ENONCE_G1_1 = ('La variable $x$ contient un nombre. On exécute ce programme.\n\n```scratch\n'
               'mettre [y v] à ((x) - (2))\nmettre [z v] à ((x) + (2))\n'
               'mettre [y v] à ((y) * (z))\n```\n\n'
               'Quelle expression donne la valeur de $y$ à la fin du programme ?')
SUITE_G1 = ('\n\nÉcris cette expression sous forme développée et réduite (une expression qu\'on'
            ' peut encore réduire est refusée).\n\n$y=?$')


def g1(enonce, bonne, autres, attendue, erreurs, steps):
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return variation(enonce + bloc + SUITE_G1, [{'expectedAnswer': '0'}, case(attendue, erreurs)],
                     steps, H_G1)


ajouter('G1-programme-scratch-et-expression', modele(
    'Programme Scratch : la valeur d\'une variable comme expression de x', N_VAR, '3-047', 2,
    [g1(ENONCE_G1_0, r'$(x+3)^2$', [r'$x^2+3$', r'$x+3^2$', r'$x^2+9$'], 'x^2+6x+9',
        [erreur('x^2+9', M_G1_DP, 'Double produit oublié'),
         erreur('x^2+3x+9', M_G1_2, 'Facteur 2 oublié')],
        [r'Après la première ligne, $y$ vaut $x+3$ ; la seconde multiplie $y$ par lui-même :'
         r' $y=(x+3)^2$.',
         r'$(x+3)^2=x^2+2\times x\times 3+3^2=' + c('x^2+6x+9') + r'$.']),
     g1(ENONCE_G1_1, r'$(x-2)(x+2)$', [r'$x-2\times x+2$', r'$(x-2)^2$', r'$x^2+4$'], 'x^2-4',
        [erreur('x^2+4', M_G1_PLUS, 'Carré ajouté'),
         erreur('x^2-4x+4', M_G1_CARRE, 'Pris pour un carré')],
        [r'$y$ vaut $x-2$ et $z$ vaut $x+2$ ; la dernière ligne range $y\times z$ dans $y$ :'
         r' $y=(x-2)(x+2)$.',
         r'$(x-2)(x+2)=x^2-2^2=' + c('x^2-4') + r'$.'])],
    [spec('v0 : juste', 0, ['0', 'x^2+6x+9'], 'correct'),
     spec('v0 : non réduit', 0, ['0', '(x+3)^2'], 'bad_form', violations=['form']),
     spec('Erreur : x² + 3', 0, ['1', 'x^2+6x+9'], 'incorrect'),
     spec('Erreur : x + 3²', 0, ['2', 'x^2+6x+9'], 'incorrect'),
     spec('Erreur : x² + 9 (choix)', 0, ['3', 'x^2+6x+9'], 'incorrect'),
     spec('Erreur : double produit oublié', 0, ['0', 'x^2+9'], 'incorrect', message=M_G1_DP),
     spec('Erreur : facteur 2 oublié', 0, ['0', 'x^2+3x+9'], 'incorrect', message=M_G1_2),
     spec('v1 : juste', 1, ['0', 'x^2-4'], 'correct'),
     spec('Erreur : parenthèses oubliées', 1, ['1', 'x^2-4'], 'incorrect'),
     spec('Erreur : carré (choix)', 1, ['2', 'x^2-4'], 'incorrect'),
     spec('Erreur : x² + 4 (choix)', 1, ['3', 'x^2-4'], 'incorrect'),
     spec('Erreur : carré ajouté', 1, ['0', 'x^2+4'], 'incorrect', message=M_G1_PLUS),
     spec('Erreur : pris pour un carré', 1, ['0', 'x^2-4x+4'], 'incorrect',
          message=M_G1_CARRE)],
    'Programme Scratch → expression de y en fonction de x, puis forme développée : (x + 3)²,'
    ' (x − 2)(x + 2) (pièges : x² + 3, x + 3², x² + 9)', delay=90))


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
