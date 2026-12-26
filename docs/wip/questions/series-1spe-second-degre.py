"""Écrit les modèles neufs du chantier series-1spe-second-degre dans scripts/questions/1spe-series-second-degre/.

Phase 0 : docs/archive/wip/series-1spe-second-degre-progress.md, section « Lot des modèles : phase 0 (validation 3) »,
validée par David le 2026-12-12 (« je valide ») : 27 modèles (A à J).

- Marqueur « question de cours » (`options.courseQuestion`) sur les Cours et les Méthodes ; les cartes
  portent en plus `options.courseCard` (non évaluables, modèles à part).
- Case choix mélangée : la bonne proposition écrite en premier (index 0). Vrai/faux en
  `melanger: non` (Vrai = 0, Faux = 1). Étapes à ranger : ```ranger, `signe: aucun`, étapes écrites
  dans le bon ordre ; réponses des specs = places dans l'ordre AFFICHÉ (ranger-attendus.ts).
- Cases des Problèmes : erreurs prévues, chacune avec sa spec `incorrect`.
- Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune variable `e` (Euler).

Usage : python3 docs/wip/questions/series-1spe-second-degre.py scripts/questions/1spe-series-second-degre
"""
import json
import os
import sys

DOSSIER = sys.argv[1]


def R(noeud, code):
    return {'noeud': noeud, 'point': code}


SD = 'Fonctions > Second degré'
R_246 = R(SD + ' > formes', '1SPE-246')
R_254 = R(SD + ' > formes', '1SPE-254')
R_244 = R(SD, '1SPE-244')
R_253 = R(SD, '1SPE-253')
R_245 = R(SD + ' > somme et produit des racines', '1SPE-245')
R_383 = R(SD + ' > somme et produit des racines', '1SPE-383')
R_247 = R(SD + ' > parabole', '1SPE-247')
R_384 = R(SD + ' > parabole', '1SPE-384')
R_249 = R(SD + ' > signe', '1SPE-249')
DISC = 'Algèbre > Équations : second degré > discriminant'
R_248 = R(DISC, '1SPE-248')
R_386 = R(DISC, '1SPE-386')
R_250 = R('Algèbre > Inéquations : second degré', '1SPE-250')
R_205 = R('Logique > Raisonnements > par contraposée', '1SPE-205')

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (reprises du générateur de series-1spe-exponentielle)
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if status == 'bad_form':
        expected['constraintViolations'] = ['form']
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, description, variations, specs, rangement, level=1, delay=60, cours=True,
           carte=False, shared=None):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['1_SPE'], 'level': level, 'delay': delay, 'status': 'draft',
         'shared': shared or {}, 'variations': variations, 'testSpecs': specs}
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    if options:
        m['options'] = options
    return m


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, n, variables=None, juste='Bonne réponse'):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché sous ces variables (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def sauts(x):
    """Les chaînes brutes r"…" gardent « \\n\\n » littéral : on le change en saut de ligne
    (jamais un « \\n » seul, qui commence \\neq)."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sauts(m)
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


# Places des étapes à ranger dans l'ordre AFFICHÉ, sous le tirage fixe des specs, relevées par
# scripts/questions/ranger-attendus.ts.
ORDRES = json.loads('{"B2-0":["3","0","1","2"],"B2-1":["3","0","1","2"],"D2-0":["3","0","1","2"],"D2-1":["3","0","1","2"],"G2-0":["3","0","1","2"],"G2-1":["3","0","1","2"],"G3-0":["3","0","1","2"],"G3-1":["3","0","1","2"],"I1-0":["3","0","1","2"],"I1-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


FORMES3 = 'développée $ax^2+bx+c$, canonique $a(x-\\alpha)^2+\\beta$, factorisée $a(x-x_1)(x-x_2)$'

# =============================================================================================
# A. Formes d'un trinôme · Cours
# =============================================================================================

a1 = [
    choix(r"L'écriture $f(x)=a(x-\alpha)^2+\beta$ d'une fonction polynôme du second degré est sa "
          r"forme :",
          'canonique', ['développée', 'factorisée'],
          [r"$f(x)=a(x-\alpha)^2+\beta$ est la forme canonique ; $ax^2+bx+c$ est la forme "
           r"développée, $a(x-x_1)(x-x_2)$ la forme factorisée."],
          r"Un carré, puis une constante ajoutée : quelle forme s'écrit ainsi ?"),
    choix(r"Dans la forme canonique $f(x)=a(x-\alpha)^2+\beta$ de $f(x)=ax^2+bx+c$, on a :",
          r'$\alpha=-\dfrac{b}{2a}$',
          [r'$\alpha=\dfrac{b}{2a}$', r'$\alpha=-\dfrac{b}{a}$', r'$\alpha=-\dfrac{c}{2a}$'],
          [r"$\alpha=-\dfrac{b}{2a}$, et $\beta=f(\alpha)$."],
          r"Développe $a(x-\alpha)^2$ : le coefficient de $x$ doit être égal à $b$."),
    choix(r"Pour $f(x)=ax^2+bx+c$ (forme développée), $f(0)=$",
          '$c$', ['$a$', '$b$', '$a+b+c$'],
          [r"$f(0)=a\times0^2+b\times0+c=c$ : la forme développée donne directement $f(0)$."],
          r"Remplace $x$ par $0$."),
]
a1s = specs_choix(0, 3) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('A1-cours-les-trois-formes-d-un-trinome', modele(
    'Cours : les trois formes d\'une fonction du second degré',
    'Choix : reconnaître la forme canonique ; α = −b/(2a) ; f(0) = c sur la forme développée.',
    a1, a1s, R_246))

a2 = [
    carte(r"Les trois formes d'une fonction polynôme du second degré ? Ce qu'on lit sur chacune ?",
          [r"Développée : $f(x)=ax^2+bx+c$ ; on y lit $a$ et $f(0)=c$.",
           r"Canonique : $f(x)=a(x-\alpha)^2+\beta$, avec $\alpha=-\dfrac{b}{2a}$ et "
           r"$\beta=f(\alpha)$ ; on y lit le sommet $S(\alpha\,;\beta)$ de la parabole.",
           r"Factorisée (quand $f$ a des racines) : $f(x)=a(x-x_1)(x-x_2)$ ; on y lit les "
           r"racines $x_1$ et $x_2$, et le signe de $f(x)$."],
          r"Trois formes, trois lectures : $f(0)$, le sommet, les racines."),
]
ecrire('A2-carte-trois-formes-d-un-trinome', modele(
    'Carte : les trois formes d\'une fonction du second degré',
    'Carte : formes développée, canonique, factorisée et ce qu\'on lit sur chacune.',
    a2, [], R_254, carte=True))

# =============================================================================================
# B. Formes d'un trinôme · Méthodes
# =============================================================================================

B_INTRO = (r"On connaît les trois formes d'une fonction $f$ du second degré : " + FORMES3 + '.\n\n')
B_DEV = 'la forme développée'
B_CAN = 'la forme canonique'
B_FAC = 'la forme factorisée'
b1 = [
    choix(B_INTRO + r"Pour résoudre l'équation $f(x)=0$, quelle forme est la plus adaptée ?",
          B_FAC, [B_DEV, B_CAN],
          [r"Avec la forme factorisée, $f(x)=0$ est une équation produit nul : "
           r"$x=x_1$ ou $x=x_2$."],
          r"Quelle forme donne une équation produit nul ?"),
    choix(B_INTRO + r"Pour trouver les coordonnées du sommet de la parabole, quelle forme est la "
          r"plus adaptée ?",
          B_CAN, [B_DEV, B_FAC],
          [r"La forme canonique $a(x-\alpha)^2+\beta$ donne directement le sommet "
           r"$S(\alpha\,;\beta)$."],
          r"Dans quelle forme $\alpha$ et $\beta$ apparaissent-ils ?"),
    choix(B_INTRO + r"Pour calculer $f(0)$, quelle forme est la plus adaptée ?",
          B_DEV, [B_CAN, B_FAC],
          [r"Avec la forme développée, $f(0)=c$ : aucun calcul."],
          r"Dans quelle forme le terme constant se lit-il directement ?"),
    choix(B_INTRO + r"Pour trouver l'extremum de $f$ sur $\mathbb{R}$ (maximum ou minimum), quelle "
          r"forme est la plus adaptée ?",
          B_CAN, [B_DEV, B_FAC],
          [r"Avec la forme canonique, $a(x-\alpha)^2$ est du signe de $a$ et nul en $\alpha$ : "
           r"l'extremum est $\beta$, atteint en $x=\alpha$."],
          r"L'extremum est atteint au sommet de la parabole."),
    choix(B_INTRO + r"Pour dresser le tableau de signes de $f(x)$, quelle forme est la plus "
          r"adaptée ?",
          B_FAC, [B_DEV, B_CAN],
          [r"Avec la forme factorisée, on étudie le signe de chaque facteur, comme pour un "
           r"produit."],
          r"Le signe d'un produit se lit sur le signe de ses facteurs."),
]
b1s = []
for k in range(5):
    b1s += specs_choix(k, 3)
ecrire('B1-methode-quelle-forme-utiliser', modele(
    'Méthode : quelle forme d\'un trinôme utiliser ?',
    'Choix : racines et signe → factorisée ; sommet et extremum → canonique ; f(0) → développée.',
    b1, b1s, R_254))

b2 = [
    ranger(r"On veut écrire $f(x)=x^2+6x+5$ sous forme canonique. Remets les étapes dans l'ordre.",
           [r"On reconnaît dans $x^2+6x$ le début du carré $(x+3)^2=x^2+6x+9$.",
            r"On en déduit $x^2+6x=(x+3)^2-9$.",
            r"On remplace dans $f(x)$ : $f(x)=(x+3)^2-9+5$.",
            r"On réduit : $f(x)=(x+3)^2-4$."],
           [r"Complétion du carré : $x^2+2ax=(x+a)^2-a^2$, ici avec $a=3$, puis on réduit.",
            r"$f(x)=(x+3)^2-4$."],
           r"Commence par le carré dont le développement commence par $x^2+6x$."),
    ranger(r"On veut écrire $f(x)=x^2-{{eval:2*k}}x+{{c}}$ sous forme canonique. Remets les étapes "
           r"dans l'ordre.",
           [r"On reconnaît dans $x^2-{{eval:2*k}}x$ le début du carré $(x-{{k}})^2=x^2-{{eval:2*k}}x"
            r"+{{eval:k^2}}$.",
            r"On en déduit $x^2-{{eval:2*k}}x=(x-{{k}})^2-{{eval:k^2}}$.",
            r"On remplace dans $f(x)$ : $f(x)=(x-{{k}})^2-{{eval:k^2}}+{{c}}$.",
            r"On réduit : $f(x)=(x-{{k}})^2{{eval:c-k^2;+}}$."],
           [r"Complétion du carré : $x^2-2ax=(x-a)^2-a^2$, ici avec $a={{k}}$, puis on réduit."],
           r"Commence par le carré dont le développement commence par $x^2-{{eval:2*k}}x$.",
           [var('k', '2..5'), var('c', '1..3')]),
]
b2s = specs_ranger(0, ordre('B2-0')) + specs_ranger(1, ordre('B2-1'), {'k': 3, 'c': 2})
ecrire('B2-methode-forme-canonique-par-completion-du-carre', modele(
    'Méthode : forme canonique par complétion du carré, étapes',
    'Ranger : début du carré, x² + 2ax = (x + a)² − a², remplacer, réduire.',
    b2, b2s, R_246))

# =============================================================================================
# C. Racines et factorisation · Cours
# =============================================================================================

c1 = [
    choix(r"Le réel $r$ est une racine de la fonction polynôme $f$ lorsque :",
          '$f(r)=0$', ['$f(0)=r$', '$f(r)=r$', '$f(r)>0$'],
          [r"Une racine de $f$ est un réel $r$ tel que $f(r)=0$ : c'est une solution de "
           r"l'équation $f(x)=0$."],
          r"Une racine annule la fonction."),
    choix(r"Si $f(x)=ax^2+bx+c$ a deux racines $x_1$ et $x_2$, alors pour tout réel $x$ :",
          '$f(x)=a(x-x_1)(x-x_2)$',
          ['$f(x)=(x-x_1)(x-x_2)$', '$f(x)=a(x+x_1)(x+x_2)$', '$f(x)=a\\,x_1x_2$'],
          [r"$f(x)=a(x-x_1)(x-x_2)$ : on n'oublie pas le coefficient $a$, et chaque facteur "
           r"$x-x_i$ s'annule en $x_i$."],
          r"Chaque facteur doit s'annuler en une racine ; et le coefficient de $x^2$ doit rester $a$."),
    choix(r"Les racines de $f(x)=a(x-x_1)(x-x_2)$ sont :",
          '$x_1$ et $x_2$', ['$-x_1$ et $-x_2$', '$a$, $x_1$ et $x_2$', '$0$ et $a$'],
          [r"$f(x)=0\iff x-x_1=0$ ou $x-x_2=0$ (produit nul, $a\neq0$) : les racines sont $x_1$ "
           r"et $x_2$."],
          r"Pour quelles valeurs de $x$ un facteur $x-x_1$ est-il nul ?"),
]
c1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('C1-cours-racines-et-forme-factorisee', modele(
    'Cours : racines et forme factorisée',
    'Choix : r racine ⟺ f(r) = 0 ; f(x) = a(x − x1)(x − x2) ; racines lues sur la forme factorisée.',
    c1, c1s, R_244))

c2 = [
    choix(r"Si $ax^2+bx+c$ a deux racines $x_1$ et $x_2$, leur somme $x_1+x_2$ vaut :",
          r'$-\dfrac{b}{a}$', [r'$\dfrac{b}{a}$', r'$\dfrac{c}{a}$', '$-b$'],
          [r"En développant $a(x-x_1)(x-x_2)=ax^2-a(x_1+x_2)x+ax_1x_2$ et en identifiant avec "
           r"$ax^2+bx+c$ : $x_1+x_2=-\dfrac{b}{a}$."],
          r"Développe $a(x-x_1)(x-x_2)$ et compare le coefficient de $x$ avec $b$."),
    choix(r"Si $ax^2+bx+c$ a deux racines $x_1$ et $x_2$, leur produit $x_1x_2$ vaut :",
          r'$\dfrac{c}{a}$', [r'$-\dfrac{c}{a}$', r'$-\dfrac{b}{a}$', '$c$'],
          [r"En développant $a(x-x_1)(x-x_2)=ax^2-a(x_1+x_2)x+ax_1x_2$ et en identifiant avec "
           r"$ax^2+bx+c$ : $x_1x_2=\dfrac{c}{a}$."],
          r"Développe $a(x-x_1)(x-x_2)$ et compare le terme constant avec $c$."),
]
c2s = specs_choix(0, 4) + specs_choix(1, 4)
ecrire('C2-cours-somme-et-produit-des-racines', modele(
    'Cours : somme et produit des racines',
    'Choix : x1 + x2 = −b/a ; x1·x2 = c/a.',
    c2, c2s, R_245))

c3 = [
    carte(r"Racines d'une fonction du second degré ? Forme factorisée ? Somme et produit ?",
          [r"$r$ est une racine de $f$ si $f(r)=0$.",
           r"Si $f(x)=ax^2+bx+c$ a deux racines $x_1$ et $x_2$ : $f(x)=a(x-x_1)(x-x_2)$.",
           r"Somme et produit : $x_1+x_2=-\dfrac{b}{a}$ et $x_1x_2=\dfrac{c}{a}$."],
          r"Une définition, une factorisation, deux formules."),
]
ecrire('C3-carte-racines-factorisation-somme-produit', modele(
    'Carte : racines, forme factorisée, somme et produit',
    'Carte : r racine ⟺ f(r) = 0 ; a(x − x1)(x − x2) ; x1 + x2 = −b/a, x1·x2 = c/a.',
    c3, [], R_244, carte=True))

# =============================================================================================
# D. Racines et factorisation · Méthodes
# =============================================================================================

D_IR = 'une identité remarquable'
D_FX = 'mettre $x$ en facteur'
D_SP = 'chercher deux racines entières à partir de leur somme et de leur produit'
D_RE = 'repérer une racine évidente, puis trouver l\'autre par le produit des racines'
D_DI = 'calculer le discriminant'
D_ENONCE = r"Quelle est la méthode la plus rapide pour factoriser $P(x)={}$ ?"


def d1v(expr, bonne, autres, steps, hint, variables=None, conditions=None):
    return choix(D_ENONCE.format(expr), bonne, autres, steps, hint, variables, conditions)


d1 = [
    d1v('x^2-{{eval:k^2}}', D_IR, [D_FX, D_SP, D_DI],
        [r"$x^2-{{eval:k^2}}=x^2-{{k}}^2=(x-{{k}})(x+{{k}})$ : identité $a^2-b^2=(a-b)(a+b)$, "
         r"sans calcul."],
        r"Le terme en $x$ est absent, et ${{eval:k^2}}$ est un carré.", [var('k', '2..9')]),
    d1v('{{a}}x^2-{{b}}x', D_FX, [D_IR, D_SP, D_DI],
        [r"Le terme constant est nul : $P(x)=x({{a}}x-{{b}})$."],
        r"Le terme constant est nul : quel facteur est commun aux deux termes ?",
        [var('a', '2..5'), var('b', '2..9')]),
    d1v('x^2-{{eval:r+s}}x+{{eval:r*s}}', D_SP, [D_IR, D_FX, D_DI],
        [r"On cherche deux entiers de somme ${{eval:r+s}}$ et de produit ${{eval:r*s}}$ : "
         r"${{r}}$ et ${{s}}$. Donc $P(x)=(x-{{r}})(x-{{s}})$."],
        r"Le coefficient de $x^2$ vaut $1$ : la somme et le produit des racines se lisent "
        r"directement.",
        [var('r', '1..4'), var('s', '5..8')]),
    d1v('{{a}}x^2+{{b}}x-{{eval:a+b}}', D_RE, [D_IR, D_FX, D_SP],
        [r"$P(1)={{a}}+{{b}}-{{eval:a+b}}=0$ : $1$ est une racine évidente. Le produit des racines "
         r"vaut $\dfrac{c}{a}=-\dfrac{ {{eval:a+b}} }{ {{a}} }$, donc l'autre racine est "
         r"$-\dfrac{ {{eval:a+b}} }{ {{a}} }$."],
        r"Calcule $P(1)$.", [var('a', '2|4'), var('b', '3|5|7')]),
    d1v('3x^2+2x-4', D_DI, [D_IR, D_FX, D_SP],
        [r"Pas de terme manquant, pas d'identité, pas de racine évidente ($P(1)=1$, "
         r"$P(-1)=-3$) : on calcule $\Delta=4+48=52$, puis les racines."],
        r"Essaie les autres méthodes : marchent-elles ici ?"),
]
d1s = (specs_choix(0, 4, {'k': 5}) + specs_choix(1, 4, {'a': 3, 'b': 7})
       + specs_choix(2, 4, {'r': 2, 's': 6}) + specs_choix(3, 4, {'a': 2, 'b': 3})
       + specs_choix(4, 4))
ecrire('D1-methode-quelle-strategie-pour-factoriser', modele(
    'Méthode : quelle stratégie pour factoriser un trinôme ?',
    'Choix : identité remarquable, x en facteur, somme et produit, racine évidente, discriminant.',
    d1, d1s, R_253))

d2 = [
    ranger(r"On veut factoriser $f(x)=2x^2-7x+5$. Remets les étapes dans l'ordre.",
           [r"On vérifie que $1$ est racine : $f(1)=2-7+5=0$.",
            r"On écrit le produit des racines : $1\times x_2=\dfrac{c}{a}=\dfrac{5}{2}$.",
            r"On en déduit l'autre racine : $x_2=\dfrac{5}{2}$.",
            r"On factorise : $f(x)=2(x-1)\left(x-\dfrac{5}{2}\right)$."],
           [r"Racine évidente, produit des racines $\dfrac{c}{a}$, autre racine, puis "
            r"$f(x)=a(x-x_1)(x-x_2)$."],
           r"Commence par la racine qu'on voit sans calcul."),
    ranger(r"On veut factoriser $f(x)=2x^2-{{eval:c+2}}x+{{c}}$. Remets les étapes dans l'ordre.",
           [r"On vérifie que $1$ est racine : $f(1)=2-{{eval:c+2}}+{{c}}=0$.",
            r"On écrit le produit des racines : $1\times x_2=\dfrac{c}{a}=\dfrac{ {{c}} }{2}$.",
            r"On en déduit l'autre racine : $x_2=\dfrac{ {{c}} }{2}$.",
            r"On factorise : $f(x)=2(x-1)\left(x-\dfrac{ {{c}} }{2}\right)$."],
           [r"Racine évidente, produit des racines $\dfrac{c}{a}$, autre racine, puis "
            r"$f(x)=a(x-x_1)(x-x_2)$."],
           r"Commence par la racine qu'on voit sans calcul.",
           [var('c', '3|5|7|9')]),
]
d2s = specs_ranger(0, ordre('D2-0')) + specs_ranger(1, ordre('D2-1'), {'c': 5})
ecrire('D2-methode-autre-racine-par-le-produit', modele(
    'Méthode : trouver l\'autre racine par le produit, étapes',
    'Ranger : racine évidente 1, produit c/a, autre racine, forme factorisée.',
    d2, d2s, R_383))

# =============================================================================================
# E. Parabole · Cours
# =============================================================================================

e1 = [
    choix(r"La parabole qui représente $f(x)=a(x-\alpha)^2+\beta$ a pour sommet :",
          r'$S(\alpha\,;\beta)$',
          [r'$S(-\alpha\,;\beta)$', r'$S(\beta\,;\alpha)$', r'$S(\alpha\,;-\beta)$'],
          [r"$f(\alpha)=\beta$, et $f(x)-\beta=a(x-\alpha)^2$ garde le signe de $a$ : le sommet est "
           r"$S(\alpha\,;\beta)$."],
          r"Pour quelle valeur de $x$ le carré $(x-\alpha)^2$ est-il nul ?"),
    choix(r"La parabole qui représente $f(x)=a(x-\alpha)^2+\beta$ a pour axe de symétrie la droite "
          r"d'équation :",
          r'$x=\alpha$', [r'$x=-\alpha$', r'$y=\beta$', r'$y=\alpha$'],
          [r"L'axe de symétrie est la droite verticale qui passe par le sommet "
           r"$S(\alpha\,;\beta)$ : $x=\alpha$."],
          r"L'axe passe par le sommet, et il est vertical."),
    choix(r"Le sommet de la parabole qui représente $f(x)=ax^2+bx+c$ a pour abscisse :",
          r'$-\dfrac{b}{2a}$', [r'$\dfrac{b}{2a}$', r'$-\dfrac{b}{a}$', r'$-\dfrac{c}{2a}$'],
          [r"L'abscisse du sommet est $\alpha=-\dfrac{b}{2a}$, et son ordonnée est $f(\alpha)$."],
          r"C'est le $\alpha$ de la forme canonique."),
]
e1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('E1-cours-sommet-et-axe-de-la-parabole', modele(
    'Cours : sommet et axe de symétrie de la parabole',
    'Choix : sommet S(α ; β), axe x = α, α = −b/(2a).',
    e1, e1s, R_247))

e2 = [
    vrai_faux(r"Si $a>0$, la parabole qui représente $x\mapsto ax^2+bx+c$ est tournée vers le haut.",
              True, [r"Vrai : si $a>0$, la parabole est tournée vers le haut ; si $a<0$, vers le "
                     r"bas."],
              r"Pense à la parabole de $x\mapsto x^2$, pour laquelle $a=1$."),
    vrai_faux(r"Si $a<0$, la fonction $x\mapsto ax^2+bx+c$ admet un minimum, atteint au sommet de "
              r"la parabole.",
              False, [r"Faux : si $a<0$, la parabole est tournée vers le bas ; la fonction admet un "
                      r"maximum, atteint au sommet."],
              r"Si $a<0$, la parabole est-elle tournée vers le haut ou vers le bas ?"),
    vrai_faux(r"Si $a>0$, la fonction $f(x)=a(x-\alpha)^2+\beta$ admet pour minimum $\beta$, atteint "
              r"en $x=\alpha$.",
              True, [r"Vrai : $a(x-\alpha)^2\geqslant0$ si $a>0$, donc $f(x)\geqslant\beta$, avec "
                     r"égalité en $x=\alpha$."],
              r"Quel est le signe de $a(x-\alpha)^2$ quand $a>0$ ?"),
]
e2s = specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True)
ecrire('E2-vrai-faux-orientation-et-extremum', modele(
    'Vrai ou faux : orientation de la parabole et extremum',
    'Vrai ou faux : a > 0 tournée vers le haut ; a < 0 maximum ; minimum β en α.',
    e2, e2s, R_247))

e3 = [
    carte(r"Parabole qui représente $f(x)=ax^2+bx+c$ : sommet, axe, orientation ?",
          [r"Sommet $S(\alpha\,;\beta)$, avec $\alpha=-\dfrac{b}{2a}$ et $\beta=f(\alpha)$ : "
           r"c'est la forme canonique $f(x)=a(x-\alpha)^2+\beta$.",
           r"Axe de symétrie : la droite d'équation $x=\alpha$.",
           r"Si $a>0$ : tournée vers le haut, minimum $\beta$ en $\alpha$. Si $a<0$ : tournée vers "
           r"le bas, maximum $\beta$ en $\alpha$."],
          r"Le sommet se lit sur la forme canonique."),
]
ecrire('E3-carte-parabole-sommet-axe-orientation', modele(
    'Carte : parabole, sommet, axe, orientation',
    'Carte : sommet (α ; β), axe x = α, orientation et extremum selon le signe de a.',
    e3, [], R_384, carte=True))

# =============================================================================================
# F. Équations du second degré · Cours
# =============================================================================================

f1 = [
    choix(r"Le discriminant de $ax^2+bx+c$ est :",
          r'$\Delta=b^2-4ac$', [r'$\Delta=b^2+4ac$', r'$\Delta=b-4ac$', r'$\Delta=4ac-b^2$'],
          [r"$\Delta=b^2-4ac$."],
          r"Il fait intervenir le carré de $b$."),
    choix(r"Si $\Delta>0$, les solutions de l'équation $ax^2+bx+c=0$ sont :",
          r'$x=\dfrac{-b\pm\sqrt{\Delta}}{2a}$',
          [r'$x=\dfrac{b\pm\sqrt{\Delta}}{2a}$', r'$x=\dfrac{-b\pm\Delta}{2a}$',
           r'$x=\dfrac{-b\pm\sqrt{\Delta}}{a}$'],
          [r"Si $\Delta>0$ : $x_1=\dfrac{-b-\sqrt{\Delta}}{2a}$ et "
           r"$x_2=\dfrac{-b+\sqrt{\Delta}}{2a}$."],
          r"Trois pièges : le signe devant $b$, la racine carrée, le $2$ du dénominateur."),
    choix(r"Si $\Delta=0$, l'équation $ax^2+bx+c=0$ a :",
          r'une seule solution, $x_0=-\dfrac{b}{2a}$',
          ['aucune solution réelle', r'une seule solution, $x_0=\dfrac{b}{2a}$',
           'deux solutions opposées'],
          [r"Si $\Delta=0$ : une seule solution, $x_0=-\dfrac{b}{2a}$ (l'abscisse du sommet)."],
          r"Que donne la formule $\dfrac{-b\pm\sqrt{\Delta}}{2a}$ quand $\Delta=0$ ?"),
]
f1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('F1-cours-discriminant-et-solutions', modele(
    'Cours : discriminant et solutions de l\'équation',
    'Choix : Δ = b² − 4ac ; Δ > 0 : (−b ± √Δ)/(2a) ; Δ = 0 : x0 = −b/(2a).',
    f1, f1s, R_386))

f2 = [
    vrai_faux(r"Si $\Delta<0$, l'équation $ax^2+bx+c=0$ n'a aucune solution réelle.",
              True, [r"Vrai : si $\Delta<0$, la fonction ne s'annule pas ; la parabole ne coupe pas "
                     r"l'axe des abscisses."],
              r"Que vaut $\sqrt{\Delta}$ si $\Delta<0$ ?"),
    vrai_faux(r"Si $a$ et $c$ sont de signes contraires, l'équation $ax^2+bx+c=0$ a deux solutions "
              r"distinctes.",
              True, [r"Vrai : $ac<0$, donc $-4ac>0$ et $\Delta=b^2-4ac>0$."],
              r"Quel est le signe de $-4ac$ ?"),
    vrai_faux(r"Si $\Delta=0$, l'équation $ax^2+bx+c=0$ n'a pas de solution.",
              False, [r"Faux : si $\Delta=0$, elle a une seule solution, $x_0=-\dfrac{b}{2a}$."],
              r"Que donne la formule des solutions quand $\Delta=0$ ?"),
]
f2s = specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False)
ecrire('F2-vrai-faux-discriminant', modele(
    'Vrai ou faux : signe du discriminant et solutions',
    'Vrai ou faux : Δ < 0 aucune solution ; a et c de signes contraires deux solutions ; Δ = 0.',
    f2, f2s, R_248))

f3 = [
    carte(r"Résoudre $ax^2+bx+c=0$ ($a\neq0$) : le discriminant et les trois cas ?",
          [r"$\Delta=b^2-4ac$.",
           r"Si $\Delta>0$ : deux solutions, $x_1=\dfrac{-b-\sqrt{\Delta}}{2a}$ et "
           r"$x_2=\dfrac{-b+\sqrt{\Delta}}{2a}$.",
           r"Si $\Delta=0$ : une solution, $x_0=-\dfrac{b}{2a}$.",
           r"Si $\Delta<0$ : aucune solution réelle."],
          r"Une formule, trois cas selon le signe de $\Delta$."),
]
ecrire('F3-carte-discriminant-les-trois-cas', modele(
    'Carte : discriminant et les trois cas',
    'Carte : Δ = b² − 4ac ; deux solutions, une, aucune, selon le signe de Δ.',
    f3, [], R_248, carte=True))

# =============================================================================================
# G. Équations du second degré · Méthodes
# =============================================================================================

G_ISO = r'isoler $x^2$'
G_FX = r'mettre $x$ en facteur, puis produit nul'
G_PN = 'utiliser directement la règle du produit nul'
G_IR = 'reconnaître une identité remarquable'
G_DI = 'calculer le discriminant'
G_ENONCE = r"Quelle est la méthode la plus rapide pour résoudre ${}=0$ ?"


def g1v(expr, bonne, autres, steps, hint, variables=None):
    return choix(G_ENONCE.format(expr), bonne, autres, steps, hint, variables)


g1 = [
    g1v('{{a}}x^2-{{eval:a*k^2}}', G_ISO, [G_FX, G_IR, G_DI],
        [r"Pas de terme en $x$ : ${{a}}x^2={{eval:a*k^2}}\iff x^2={{eval:k^2}}\iff x={{k}}$ ou "
         r"$x=-{{k}}$."],
        r"Il manque le terme en $x$.", [var('a', '2..5'), var('k', '2..5')]),
    g1v('{{a}}x^2+{{b}}x', G_FX, [G_ISO, G_PN, G_DI],
        [r"Pas de terme constant : $x({{a}}x+{{b}})=0\iff x=0$ ou $x=-\dfrac{ {{b}} }{ {{a}} }$."],
        r"Il manque le terme constant.", [var('a', '2|3|5'), var('b', '7|11|13')]),
    g1v('({{a}}x-{{b}})(x+{{c}})', G_PN, [G_ISO, G_FX, G_DI],
        [r"L'expression est déjà un produit : ${{a}}x-{{b}}=0$ ou $x+{{c}}=0$."],
        r"L'expression est-elle déjà factorisée ?",
        [var('a', '2..5'), var('b', '1..9'), var('c', '1..9')]),
    g1v('x^2+{{eval:2*k}}x+{{eval:k^2}}', G_IR, [G_ISO, G_FX, G_PN],
        [r"$x^2+{{eval:2*k}}x+{{eval:k^2}}=(x+{{k}})^2$ : une seule solution, $x=-{{k}}$."],
        r"Le terme constant ${{eval:k^2}}$ est un carré : et le terme en $x$ ?",
        [var('k', '2..6')]),
    g1v('2x^2-3x-4', G_DI, [G_ISO, G_FX, G_IR],
        [r"Aucun terme ne manque, aucune identité n'apparaît : $\Delta=9+32=41$, puis les "
         r"formules."],
        r"Les raccourcis marchent-ils ici ?"),
]
g1s = (specs_choix(0, 4, {'a': 3, 'k': 2}) + specs_choix(1, 4, {'a': 2, 'b': 7})
       + specs_choix(2, 4, {'a': 3, 'b': 4, 'c': 2}) + specs_choix(3, 4, {'k': 3})
       + specs_choix(4, 4))
ecrire('G1-methode-resoudre-sans-discriminant-ou-avec', modele(
    'Méthode : résoudre sans discriminant ou avec ?',
    'Choix : isoler x², x en facteur, produit nul, identité remarquable, sinon discriminant.',
    g1, g1s, R_386))

g2 = [
    ranger(r"On veut résoudre l'équation $x^2+3x=2x+6$. Remets les étapes dans l'ordre.",
           [r"On fait passer tous les termes dans le membre de gauche : $x^2+3x-2x-6=0$.",
            r"On réduit : $x^2+x-6=0$.",
            r"On calcule le discriminant : $\Delta=1+24=25$.",
            r"On conclut : $S=\{-3\,;2\}$."],
           [r"On se ramène à $ax^2+bx+c=0$ avant de calculer $\Delta$."],
           r"La formule du discriminant ne s'applique qu'à une équation de la forme "
           r"$ax^2+bx+c=0$."),
    ranger(r"On veut résoudre l'équation $2x^2-x=x^2+4x-6$. Remets les étapes dans l'ordre.",
           [r"On fait passer tous les termes dans le membre de gauche : $2x^2-x-x^2-4x+6=0$.",
            r"On réduit : $x^2-5x+6=0$.",
            r"On calcule le discriminant : $\Delta=25-24=1$.",
            r"On conclut : $S=\{2\,;3\}$."],
           [r"On se ramène à $ax^2+bx+c=0$ avant de calculer $\Delta$."],
           r"La formule du discriminant ne s'applique qu'à une équation de la forme "
           r"$ax^2+bx+c=0$."),
]
g2s = specs_ranger(0, ordre('G2-0')) + specs_ranger(1, ordre('G2-1'))
ecrire('G2-methode-se-ramener-a-un-membre-nul', modele(
    'Méthode : se ramener à un membre nul, étapes',
    'Ranger : tout dans un membre, réduire, discriminant, conclure.',
    g2, g2s, R_386))

g3 = [
    ranger(r"On veut résoudre $2x^2-5x-3=0$ avec le discriminant. Remets les étapes dans l'ordre.",
           [r"On identifie $a=2$, $b=-5$ et $c=-3$.",
            r"On calcule $\Delta=b^2-4ac=25+24=49$.",
            r"Comme $\Delta>0$, l'équation a deux solutions.",
            r"$x_1=\dfrac{5-7}{4}=-\dfrac{1}{2}$ et $x_2=\dfrac{5+7}{4}=3$."],
           [r"Coefficients, discriminant, nombre de solutions selon son signe, formules."],
           r"Avant tout calcul, il faut connaître $a$, $b$ et $c$."),
    ranger(r"On veut résoudre $x^2-6x+9=0$ avec le discriminant. Remets les étapes dans l'ordre.",
           [r"On identifie $a=1$, $b=-6$ et $c=9$.",
            r"On calcule $\Delta=b^2-4ac=36-36=0$.",
            r"Comme $\Delta=0$, l'équation a une seule solution.",
            r"$x_0=-\dfrac{b}{2a}=3$."],
           [r"Coefficients, discriminant, nombre de solutions selon son signe, formule."],
           r"Avant tout calcul, il faut connaître $a$, $b$ et $c$."),
]
g3s = specs_ranger(0, ordre('G3-0')) + specs_ranger(1, ordre('G3-1'))
ecrire('G3-methode-resoudre-avec-le-discriminant', modele(
    'Méthode : résoudre avec le discriminant, étapes',
    'Ranger : a, b, c ; Δ ; nombre de solutions ; formules.',
    g3, g3s, R_386))

G4_PROP = (r"« si $\Delta<0$, alors l'équation $ax^2+bx+c=0$ n'a pas de solution réelle »")
g4 = [
    choix(r"On sait que " + G4_PROP + r". Sa contraposée est :",
          r"si l'équation a au moins une solution réelle, alors $\Delta\geqslant0$",
          [r"si $\Delta\geqslant0$, alors l'équation a au moins une solution réelle",
           r"si l'équation n'a pas de solution réelle, alors $\Delta<0$",
           r"si $\Delta>0$, alors l'équation a deux solutions"],
          [r"La contraposée de « si $P$, alors $Q$ » est « si non $Q$, alors non $P$ ».",
           r"Ici : si l'équation a au moins une solution réelle, alors $\Delta\geqslant0$. Elle est "
           r"vraie, comme la proposition de départ."],
          r"La contraposée de « si $P$, alors $Q$ » est « si non $Q$, alors non $P$ »."),
    choix(r"On vérifie que ${{r}}$ est solution de $x^2-{{eval:r+s}}x+{{eval:r*s}}=0$. Sans calculer "
          r"le discriminant $\Delta$, que peut-on en déduire ?",
          r'$\Delta\geqslant0$', [r'$\Delta<0$', r'$\Delta=0$', 'rien sur $\\Delta$'],
          [r"On sait que " + G4_PROP + r" ; par contraposée, une équation qui a une solution a "
           r"$\Delta\geqslant0$."],
          r"Si $\Delta$ était strictement négatif, l'équation pourrait-elle avoir une solution ?",
          [var('r', '1..4'), var('s', '5..8')]),
    choix(r"Pour démontrer « si l'équation $ax^2+bx+c=0$ a une solution réelle, alors "
          r"$\Delta\geqslant0$ », il suffit de démontrer :",
          r"si $\Delta<0$, l'équation n'a pas de solution réelle",
          [r"si $\Delta\geqslant0$, l'équation a une solution réelle",
           r"si l'équation n'a pas de solution réelle, alors $\Delta<0$",
           r"si $\Delta>0$, l'équation a deux solutions"],
          [r"Une proposition et sa contraposée sont vraies ou fausses en même temps : on démontre "
           r"« si $\Delta<0$, pas de solution réelle », sa contraposée."],
          r"Écris la contraposée de la proposition à démontrer."),
]
g4s = specs_choix(0, 4) + specs_choix(1, 4, {'r': 2, 's': 6}) + specs_choix(2, 4)
ecrire('G4-methode-contraposee-et-discriminant', modele(
    'Méthode : contraposée de « si Δ < 0, pas de solution »',
    'Choix : contraposée, déduction sur Δ par contraposée, démontrer par la contraposée.',
    g4, g4s, R_205))

# =============================================================================================
# H. Signe d'un trinôme · Cours
# =============================================================================================

h1 = [
    choix(r"Si $ax^2+bx+c$ a deux racines $x_1<x_2$, alors $ax^2+bx+c$ est :",
          r"du signe de $a$ à l'extérieur des racines, du signe contraire entre elles",
          [r"du signe de $a$ entre les racines, du signe contraire à l'extérieur",
           r"toujours du signe de $a$",
           r"positif à l'extérieur des racines, négatif entre elles"],
          [r"$ax^2+bx+c=a(x-x_1)(x-x_2)$, et $(x-x_1)(x-x_2)$ est positif à l'extérieur des racines, "
           r"négatif entre elles : $ax^2+bx+c$ est du signe de $a$ à l'extérieur des racines."],
          r"Pense à la parabole : si $a>0$, où est-elle au-dessus de l'axe des abscisses ?"),
    choix(r"Si $\Delta<0$, alors pour tout réel $x$, $ax^2+bx+c$ est :",
          r"du signe de $a$", [r"du signe de $-a$", 'positif', r"du signe de $b$"],
          [r"Si $\Delta<0$, $ax^2+bx+c$ ne s'annule pas : il garde le signe de $a$ pour tout réel "
           r"$x$."],
          r"Pense à la parabole : coupe-t-elle l'axe des abscisses ?"),
    choix(r"Si $\Delta=0$, de racine $x_0$, alors $ax^2+bx+c$ est :",
          r"du signe de $a$, et nul seulement en $x_0$",
          [r"du signe de $-a$, et nul seulement en $x_0$", r"nul pour tout réel $x$",
           r"positif pour tout réel $x$"],
          [r"$ax^2+bx+c=a(x-x_0)^2$ : du signe de $a$, nul seulement en $x_0$."],
          r"Écris $ax^2+bx+c$ sous forme factorisée quand $\Delta=0$."),
]
h1s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('H1-cours-signe-d-un-trinome', modele(
    'Cours : signe d\'une fonction du second degré',
    'Choix : signe de a à l\'extérieur des racines ; Δ < 0 signe de a ; Δ = 0 nul en x0.',
    h1, h1s, R_249))

h2 = [
    carte(r"Signe de $ax^2+bx+c$ selon le discriminant ?",
          [r"Si $\Delta>0$, de racines $x_1<x_2$ : du signe de $a$ à l'extérieur des racines, du "
           r"signe contraire entre elles.",
           r"Si $\Delta=0$, de racine $x_0$ : du signe de $a$, nul en $x_0$.",
           r"Si $\Delta<0$ : du signe de $a$ pour tout réel $x$."],
          r"Toujours le signe de $a$, sauf entre les racines."),
]
ecrire('H2-carte-signe-d-un-trinome', modele(
    'Carte : signe d\'une fonction du second degré',
    'Carte : signe de ax² + bx + c selon Δ.',
    h2, [], R_249, carte=True))

# =============================================================================================
# I. Inéquations · Méthodes
# =============================================================================================

i1 = [
    ranger(r"On veut résoudre l'inéquation $x^2-x>6$. Remets les étapes dans l'ordre.",
           [r"On se ramène à un membre nul : $x^2-x-6>0$.",
            r"On cherche les racines : $\Delta=25$, $x_1=-2$ et $x_2=3$.",
            r"Comme $a=1>0$, $x^2-x-6$ est strictement positif à l'extérieur des racines.",
            r"$S=\left]-\infty\,;-2\right[\cup\left]3\,;+\infty\right[$."],
           [r"Un membre nul, les racines, le signe de $a$, puis on lit l'ensemble des solutions."],
           r"La règle du signe ne s'applique qu'à une inéquation de la forme $ax^2+bx+c>0$."),
    ranger(r"On veut résoudre l'inéquation $-x^2+4x\geqslant3$. Remets les étapes dans l'ordre.",
           [r"On se ramène à un membre nul : $-x^2+4x-3\geqslant0$.",
            r"On cherche les racines : $1$ est racine évidente, et le produit des racines vaut "
            r"$3$, donc $x_2=3$.",
            r"Comme $a=-1<0$, $-x^2+4x-3$ est positif entre les racines.",
            r"$S=\left[1\,;3\right]$."],
           [r"Un membre nul, les racines, le signe de $a$, puis on lit l'ensemble des solutions."],
           r"La règle du signe ne s'applique qu'à une inéquation de la forme $ax^2+bx+c\geqslant0$."),
]
i1s = specs_ranger(0, ordre('I1-0')) + specs_ranger(1, ordre('I1-1'))
ecrire('I1-methode-resoudre-une-inequation-du-second-degre', modele(
    'Méthode : résoudre une inéquation du second degré, étapes',
    'Ranger : un membre nul, racines, signe de a, ensemble des solutions.',
    i1, i1s, R_250))

I_ENTRE = r'$\left]x_1\,;x_2\right[$'
I_EXT = r'$\left]-\infty\,;x_1\right[\cup\left]x_2\,;+\infty\right[$'
I_ENTRE_F = r'$\left[x_1\,;x_2\right]$'
I_EXT_F = r'$\left]-\infty\,;x_1\right]\cup\left[x_2\,;+\infty\right[$'
I_ENONCE = (r"Le trinôme $ax^2+bx+c$ a deux racines $x_1<x_2$, et ${}$. L'ensemble des solutions "
            r"de l'inéquation $ax^2+bx+c{}0$ est :")


def i2v(signe_a, ineg, bonne, autres, steps, hint):
    return choix(I_ENONCE.format(signe_a, ineg), bonne, autres, steps, hint)


i2 = [
    i2v('a>0', '>', I_EXT, [I_ENTRE, I_ENTRE_F, I_EXT_F],
        [r"$a>0$ : le trinôme est strictement positif à l'extérieur des racines, bornes exclues."],
        r"Où le trinôme est-il du signe de $a$ ?"),
    i2v('a>0', '<', I_ENTRE, [I_EXT, I_ENTRE_F, I_EXT_F],
        [r"$a>0$ : le trinôme est strictement négatif entre les racines, bornes exclues."],
        r"Où le trinôme est-il du signe contraire de $a$ ?"),
    i2v('a<0', '>', I_ENTRE, [I_EXT, I_ENTRE_F, I_EXT_F],
        [r"$a<0$ : le trinôme est négatif à l'extérieur des racines, strictement positif entre "
         r"elles."],
        r"Où le trinôme est-il du signe contraire de $a$ ?"),
    i2v('a<0', r'\leqslant ', I_EXT_F, [I_ENTRE, I_EXT, I_ENTRE_F],
        [r"$a<0$ : le trinôme est négatif à l'extérieur des racines, et nul en $x_1$ et $x_2$ : "
         r"les racines sont des solutions."],
        r"Où le trinôme est-il du signe de $a$ ? Et les racines sont-elles solutions ?"),
]
i2s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4)
ecrire('I2-methode-entre-les-racines-ou-a-l-exterieur', modele(
    'Méthode : solutions entre les racines ou à l\'extérieur ?',
    'Choix : selon le signe de a et le sens de l\'inégalité, intervalle ouvert ou fermé.',
    i2, i2s, R_250))

# =============================================================================================
# J. Choisir une forme pour résoudre · Problèmes
# =============================================================================================

M_J1_X_NUL = (r"Pour cette valeur, l'aire est nulle : le maximum est atteint au sommet de la "
              r"parabole, à mi-chemin entre les racines.")
M_J1_A = r"Calcule l'aire pour la valeur de $x$ trouvée, avec l'expression de l'aire donnée dans l'énoncé."
j1 = [
    variation(r"Un jardinier dispose de ${{L}}$ m de grillage pour clôturer un enclos rectangulaire "
              r"le long d'un mur : le mur forme un côté, le grillage les trois autres. On note $x$ "
              r"la longueur, en mètres, des deux côtés perpendiculaires au mur ; l'aire de l'enclos "
              r"est alors $A(x)=x({{L}}-2x)$.\n\n1. Pour quelle valeur de $x$ l'aire est-elle "
              r"maximale ?\n\n$x=?$\n\n2. Quelle est l'aire maximale ?\n\n$?~\unit{m^2}$",
              [var('L', '20|24|40|60|100')],
              [case('{{eval:L/4}}', [erreur('{{eval:L/2}}', M_J1_X_NUL, 'Racine de A')]),
               case('{{eval:L^2/8}}', [erreur('{{eval:L^2/4}}', M_J1_A, 'Aire de x(L − x)')])],
              [r"$A(x)=-2x^2+{{L}}x$ : $a=-2<0$, l'aire est maximale au sommet, en "
               r"$x=-\dfrac{b}{2a}=\dfrac{ {{L}} }{4}=\mathbf{ {{eval:L/4}} }$.",
               r"$A\left({{eval:L/4}}\right)={{eval:L/4}}\times{{eval:L/2}}="
               r"\mathbf{ {{eval:L^2/8}} }~\unit{m^2}$."],
              r"Développe $A(x)$ : c'est une fonction du second degré ; où atteint-elle son "
              r"maximum ?"),
    variation(r"Avec ${{P}}$ cm de ficelle, on forme un rectangle. On note $x$ la longueur, en cm, "
              r"d'un de ses côtés ; son aire est alors $A(x)=x\left({{eval:P/2}}-x\right)$.\n\n1. "
              r"Pour quelle valeur de $x$ l'aire est-elle maximale ?\n\n$x=?$\n\n2. Quelle est "
              r"l'aire maximale ?\n\n$?~\unit{cm^2}$",
              [var('P', '20|24|40|48')],
              [case('{{eval:P/4}}', [erreur('{{eval:P/2}}', M_J1_X_NUL, 'Racine de A')]),
               case('{{eval:P^2/16}}', [erreur('{{eval:P^2/4}}', M_J1_A, 'Aire mal calculée')])],
              [r"Les racines de $A$ sont $0$ et ${{eval:P/2}}$ ; $a=-1<0$, le maximum est au "
               r"sommet, à mi-chemin : $x=\mathbf{ {{eval:P/4}} }$ (le rectangle est un carré).",
               r"$A\left({{eval:P/4}}\right)={{eval:P/4}}\times{{eval:P/4}}="
               r"\mathbf{ {{eval:P^2/16}} }~\unit{cm^2}$."],
              r"Quelles sont les racines de $A$ ? Le sommet est à mi-chemin."),
]
j1s = [
    spec('L 40 : x = 10, A = 200', 0, ['10', '200'], 'correct', {'L': 40}),
    spec('Racine de A', 0, ['20', '200'], 'incorrect', {'L': 40}, M_J1_X_NUL),
    spec('Aire de x(L − x)', 0, ['10', '400'], 'incorrect', {'L': 40}, M_J1_A),
    spec('P 24 : x = 6, A = 36', 1, ['6', '36'], 'correct', {'P': 24}),
    spec('Racine de A', 1, ['12', '36'], 'incorrect', {'P': 24}, M_J1_X_NUL),
    spec('Aire mal calculée', 1, ['6', '144'], 'incorrect', {'P': 24}, M_J1_A),
]
ecrire('J1-probleme-aire-maximale-d-un-enclos', modele(
    'Problème : aire maximale d\'un enclos',
    'Aire A(x) d\'un enclos ou d\'un rectangle de périmètre fixé : valeur de x et aire maximale.',
    j1, j1s, R_254, level=3, delay=240, cours=False))

M_J2_COMPL = (r"Ce sont les quantités pour lesquelles le bénéfice est négatif : le coefficient du "
              r"terme de degré 2 est négatif, donc le bénéfice est positif entre ses racines.")
M_J2_BORNES_F = (r"L'inégalité est stricte : aux racines, le bénéfice est nul, elles ne sont pas "
                 r"solutions.")
M_J2_BORNES_O = r"L'inégalité est large : aux racines, le bénéfice est nul, elles sont solutions."
j2 = [
    variation(r"Une entreprise fabrique chaque jour $x$ centaines d'objets, avec "
              r"$x\in\left[0\,;10\right]$. Son bénéfice, en milliers d'euros, est "
              r"$B(x)=-x^2+{{eval:r+s}}x-{{eval:r*s}}$.\n\nPour quelles quantités l'entreprise "
              r"est-elle bénéficiaire, c'est-à-dire $B(x)>0$ ? Écris l'ensemble des solutions sous "
              r"forme d'intervalle.\n\n$S=?$",
              [var('r', '1..4'), var('s', '6..9')],
              [case(']{{r}};{{s}}[', [
                  erreur('[0;{{r}}[\\cup]{{s}};10]', M_J2_COMPL, 'Complémentaire'),
                  erreur('[{{r}};{{s}}]', M_J2_BORNES_F, 'Bornes incluses')])],
              [r"$B(x)=0$ : $\Delta={{eval:(r+s)^2}}-{{eval:4*r*s}}={{eval:(s-r)^2}}$, racines "
               r"${{r}}$ et ${{s}}$.",
               r"$a=-1<0$ : $B(x)>0$ entre les racines, donc "
               r"$S=\mathbf{\left]{{r}}\,;{{s}}\right[}$."],
              r"Cherche les racines de $B$, puis utilise le signe de $a$."),
    variation(r"Une entreprise fabrique chaque jour $x$ centaines d'objets, avec "
              r"$x\in\left[0\,;10\right]$. La recette est $R(x)={{eval:q+r+s}}x$ et le coût "
              r"$C(x)=x^2+{{q}}x+{{eval:r*s}}$, en milliers d'euros.\n\nPour quelles quantités le "
              r"bénéfice $B(x)=R(x)-C(x)$ est-il positif ou nul ? Écris l'ensemble des solutions "
              r"sous forme d'intervalle.\n\n$S=?$",
              [var('q', '2..4'), var('r', '1..4'), var('s', '6..9')],
              [case('[{{r}};{{s}}]', [
                  erreur('[0;{{r}}]\\cup[{{s}};10]', M_J2_COMPL, 'Complémentaire'),
                  erreur(']{{r}};{{s}}[', M_J2_BORNES_O, 'Bornes exclues')])],
              [r"$B(x)={{eval:q+r+s}}x-x^2-{{q}}x-{{eval:r*s}}=-x^2+{{eval:r+s}}x-{{eval:r*s}}$.",
               r"Racines ${{r}}$ et ${{s}}$ (somme ${{eval:r+s}}$, produit ${{eval:r*s}}$) ; "
               r"$a=-1<0$ : $B(x)\geqslant0$ entre les racines, "
               r"$S=\mathbf{\left[{{r}}\,;{{s}}\right]}$."],
              r"Écris $B(x)$ sous forme développée, puis cherche ses racines."),
]
V20 = {'r': 2, 's': 7}
V21 = {'q': 2, 'r': 3, 's': 8}
j2s = [
    spec('r 2, s 7 : ]2 ; 7[', 0, [']2;7['], 'correct', V20),
    spec('Complémentaire', 0, ['[0;2[\\cup]7;10]'], 'incorrect', V20, M_J2_COMPL),
    spec('Bornes incluses', 0, ['[2;7]'], 'incorrect', V20, M_J2_BORNES_F),
    spec('q 2, r 3, s 8 : [3 ; 8]', 1, ['[3;8]'], 'correct', V21),
    spec('Complémentaire', 1, ['[0;3]\\cup[8;10]'], 'incorrect', V21, M_J2_COMPL),
    spec('Bornes exclues', 1, [']3;8['], 'incorrect', V21, M_J2_BORNES_O),
]
ecrire('J2-probleme-quand-le-benefice-est-il-positif', modele(
    'Problème : quand le bénéfice est-il positif ?',
    'Bénéfice du second degré, donné ou R(x) − C(x) : inéquation, solutions entre les racines.',
    j2, j2s, R_250, level=3, delay=240, cours=False,
    shared={'blankDefaults': {'answerKind': 'intervalles'}}))

M_J3_H0 = (r"C'est la hauteur au départ, à l'instant $0$ : la hauteur maximale est atteinte au "
           r"sommet de la parabole.")
M_J3_NEG = r"Une durée est positive : garde la solution positive."
M_J3_SOMMET = (r"C'est l'instant où la hauteur est maximale ; la balle touche le sol quand sa "
               r"hauteur est nulle.")
M_J3_SOL = r"C'est l'instant où la balle touche le sol ; la hauteur est maximale au sommet."
J3_H = r"h(t)=-5t^2+{{eval:5*(b-a)}}t+{{eval:5*a*b}}"
J3_CTX = (r"Une balle est lancée vers le haut depuis le toit d'un abri. Sa hauteur, en mètres, au "
          r"bout de $t$ secondes est $" + J3_H + r"$, tant qu'elle n'a pas touché le sol.\n\n")
j3 = [
    variation(J3_CTX + r"1. Quelle est la hauteur maximale atteinte par la balle ?\n\n"
              r"$?~\unit{m}$\n\n2. Au bout de combien de secondes touche-t-elle le sol ?\n\n"
              r"$t=?~\unit{s}$",
              [var('a', '1'), var('b', '3|5|7')],
              [case('{{eval:5*(a+b)^2/4}}', [erreur('{{eval:5*a*b}}', M_J3_H0, 'Hauteur de départ')]),
               case('{{b}}', [erreur('{{eval:-a}}', M_J3_NEG, 'Solution négative'),
                              erreur('{{eval:(b-a)/2}}', M_J3_SOMMET, 'Instant du maximum')])],
              [r"$a=-5<0$ : maximum au sommet, en $t=-\dfrac{ {{eval:5*(b-a)}} }{-10}="
               r"{{eval:(b-a)/2}}$ ; $h\left({{eval:(b-a)/2}}\right)="
               r"\mathbf{ {{eval:5*(a+b)^2/4}} }$ m.",
               r"$h(t)=-5(t+{{a}})(t-{{b}})$ : les solutions de $h(t)=0$ sont $-{{a}}$ et ${{b}}$ ; "
               r"une durée est positive, la balle touche le sol à $t=\mathbf{ {{b}} }$ s."],
              r"La hauteur maximale est au sommet de la parabole ; le sol, c'est $h(t)=0$."),
    variation(J3_CTX + r"1. À quel instant la balle est-elle au plus haut ?\n\n$t=?~\unit{s}$\n\n"
              r"2. Au bout de combien de secondes touche-t-elle le sol ?\n\n$t=?~\unit{s}$",
              [var('a', '2'), var('b', '4|6|8')],
              [case('{{eval:(b-a)/2}}', [erreur('{{b}}', M_J3_SOL, 'Instant du sol')]),
               case('{{b}}', [erreur('{{eval:-a}}', M_J3_NEG, 'Solution négative'),
                              erreur('{{eval:(b-a)/2}}', M_J3_SOMMET, 'Instant du maximum')])],
              [r"$a=-5<0$ : la balle est au plus haut au sommet, en $t=-\dfrac{ {{eval:5*(b-a)}} }"
               r"{-10}=\mathbf{ {{eval:(b-a)/2}} }$ s.",
               r"$\Delta={{eval:25*(b-a)^2}}+{{eval:100*a*b}}={{eval:25*(a+b)^2}}$ : les solutions "
               r"de $h(t)=0$ sont $-{{a}}$ et ${{b}}$ ; la balle touche le sol à "
               r"$t=\mathbf{ {{b}} }$ s."],
              r"L'instant du maximum est l'abscisse du sommet ; le sol, c'est $h(t)=0$."),
]
V30 = {'a': 1, 'b': 5}
V31 = {'a': 2, 'b': 6}
j3s = [
    spec('a 1, b 5 : 45 m, 5 s', 0, ['45', '5'], 'correct', V30),
    spec('Hauteur de départ', 0, ['25', '5'], 'incorrect', V30, M_J3_H0),
    spec('Solution négative', 0, ['45', '-1'], 'incorrect', V30, M_J3_NEG),
    spec('Instant du maximum', 0, ['45', '2'], 'incorrect', V30, M_J3_SOMMET),
    spec('a 2, b 6 : 2 s, 6 s', 1, ['2', '6'], 'correct', V31),
    spec('Instant du sol', 1, ['6', '6'], 'incorrect', V31, M_J3_SOL),
    spec('Solution négative', 1, ['2', '-2'], 'incorrect', V31, M_J3_NEG),
]
ecrire('J3-probleme-hauteur-d-une-balle', modele(
    'Problème : hauteur d\'une balle lancée',
    'Hauteur h(t) du second degré : hauteur maximale ou instant du maximum, instant où la balle '
    'touche le sol.',
    j3, j3s, R_254, level=3, delay=240, cours=False))

M_J4_NEG = r"Une longueur est positive : écarte la solution négative."
M_J4_LONG = r"C'est la longueur du rectangle ; on demande sa largeur $x$."
j4 = [
    variation(r"Un rectangle a pour largeur $x$ cm et pour longueur $x+{{d}}$ cm. Pour quelle "
              r"valeur de $x$ son aire vaut-elle ${{eval:r*(r+d)}}~\unit{cm^2}$ ?\n\n$x=?$",
              [var('r', '3..9'), var('d', '2..6')],
              [case('{{r}}', [erreur('{{eval:-(r+d)}}', M_J4_NEG, 'Solution négative'),
                              erreur('{{eval:r+d}}', M_J4_LONG, 'Longueur')])],
              [r"$x(x+{{d}})={{eval:r*(r+d)}}\iff x^2+{{d}}x-{{eval:r*(r+d)}}=0$.",
               r"$\Delta={{eval:d^2}}+{{eval:4*r*(r+d)}}={{eval:(2*r+d)^2}}$ : solutions "
               r"$-{{eval:r+d}}$ et ${{r}}$ ; une longueur est positive, $x=\mathbf{ {{r}} }$."],
              r"Écris l'équation $x(x+{{d}})={{eval:r*(r+d)}}$, puis ramène-la à un membre nul."),
    variation(r"Un jardin rectangulaire de ${{L}}$ m sur ${{w}}$ m est entouré d'une allée de "
              r"largeur $x$ m. Le jardin et l'allée occupent ensemble "
              r"${{eval:(L+2*k)*(w+2*k)}}~\unit{m^2}$. Quelle est la largeur de l'allée ?\n\n"
              r"$x=?$",
              [var('L', '10|12'), var('w', '6|8'), var('k', '1..3')],
              [case('{{k}}', [erreur('{{eval:-(L+w)/2-k}}', M_J4_NEG, 'Solution négative')])],
              [r"Le jardin et l'allée forment un rectangle de ${{L}}+2x$ m sur ${{w}}+2x$ m : "
               r"$({{L}}+2x)({{w}}+2x)={{eval:(L+2*k)*(w+2*k)}}$.",
               r"En développant : $4x^2+{{eval:2*(L+w)}}x{{eval:L*w-(L+2*k)*(w+2*k);+}}=0$ ; "
               r"solutions ${{k}}$ et ${{eval:-(L+w)/2-k}}$ ; une largeur est positive : "
               r"$x=\mathbf{ {{k}} }$ m."],
              r"Exprime les dimensions du grand rectangle (jardin et allée) en fonction de $x$."),
]
V40 = {'r': 5, 'd': 3}
V41 = {'L': 10, 'w': 6, 'k': 2}
j4s = [
    spec('r 5, d 3 : x = 5', 0, ['5'], 'correct', V40),
    spec('Solution négative', 0, ['-8'], 'incorrect', V40, M_J4_NEG),
    spec('Longueur', 0, ['8'], 'incorrect', V40, M_J4_LONG),
    spec('L 10, w 6, k 2 : x = 2', 1, ['2'], 'correct', V41),
    spec('Solution négative', 1, ['-10'], 'incorrect', V41, M_J4_NEG),
]
ecrire('J4-probleme-longueur-pour-une-aire-donnee', modele(
    'Problème : quelle longueur pour une aire donnée ?',
    'Aire d\'un rectangle ou d\'un jardin et de son allée : équation du second degré, solution '
    'positive.',
    j4, j4s, R_386, level=3, delay=240, cours=False))
