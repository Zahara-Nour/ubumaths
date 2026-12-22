"""Écrit les 13 modèles neufs du chantier series-seconde-signe (2de, « Résoudre en étudiant le signe :
les tableaux de signes ») dans scripts/questions/2-series-signe/.

Phase 0 : docs/wip/series-seconde-signe-progress.md, section « Lot des modèles : phase 0 »
(C1 à C5, M1 à M6, P1, P2) ; contenu : la composition validée,
docs/wip/questions/series-seconde-signe-composition.py (champ `ecrire` de chaque série).

Formes : comme le lot series-seconde-droites (cartes `courseCard` ; vrai/faux `melanger: non` ;
choix simple, bonne proposition en premier ; étapes à ranger, places des specs relevées par
scripts/questions/ranger-attendus.ts). P1, P2 : une case `S = ?` (`answerKind: 'intervalles'`),
trois erreurs prévues, vérifiées sur tous les tirages. Aucune variable `e` (Euler) ni `i`.

Usage : python3 docs/wip/questions/series-seconde-signe.py scripts/questions/2-series-signe
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def pm(x):
    """Formule mise en couleur, DÉJÀ entre dollars."""
    return PRIM + '{' + x + '}'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def obtenu(message, variables=None):
    """Message tel que le juge le rend (question:specs, « obtenu ») : variables remplacées."""
    for k, v in (variables or {}).items():
        message = message.replace('{{' + k + '}}', str(v))
    return message


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = obtenu(message, variables)
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, carte=False, delay=30,
           cours=True, options=None):
    opts = {}
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    if options:
        opts.update(options)
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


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


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    c['expectedErrors'] = erreurs
    return c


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


def tableau(valeurs, lignes):
    """Bloc ```variation de tableau de signes (affichage seul, sans case).

    valeurs : valeurs de x rangées (chaînes), sans -inf ni +inf ;
    lignes : [(étiquette, signes)] ; signes = liste alternée intervalle, valeur, intervalle, …
    (2 × len(valeurs) + 1 éléments) : '+' / '-' pour un intervalle, 'z' (zéro), '||' (double
    barre) ou '' (rien) pour une valeur.
    """
    bornes = ['-inf'] + valeurs + ['+inf']
    texte = '```variation\nvariable: x\ndomain: ' + ', '.join(bornes) + '\n'
    for etiquette, signes in lignes:
        texte += '\nsign: ' + etiquette + '\n'
        for k, s in enumerate(signes):
            if k % 2 == 0:
                texte += '  ' + bornes[k // 2] + ',' + bornes[k // 2 + 1] + ': ' + s + '\n'
            elif s:
                texte += '  ' + valeurs[k // 2] + ': ' + s + '\n'
    return texte + '```'


def tableau_t(valeurs, lignes, variable):
    """Même tableau, variable autre que x (t, v)."""
    return tableau(valeurs, lignes).replace('variable: x', 'variable: ' + variable, 1)


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par
# scripts/questions/ranger-attendus.ts (tirage fixe des specs).
ORDRES = json.loads('{"M2-0":["4","0","1","2","3"],"M2-1":["4","0","1","2","3"],'
                    '"M5-0":["4","0","1","2","3"],"M5-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


N_TS = 'Algèbre > Inéquations : produit et quotient > tableau de signes'
N_EQQ = 'Algèbre > Équations : produit et quotient > équation quotient'

# Exemples dessinés des cartes
TAB_C1 = tableau(['-1', '2'], [
    ('x+1', ['-', 'z', '+', '', '+']),
    ('2-x', ['+', '', '+', 'z', '-']),
    ('A(x)', ['-', 'z', '+', 'z', '-'])])
TAB_C3 = tableau(['-2', '1'], [
    ('x-1', ['-', '', '-', 'z', '+']),
    ('x+2', ['-', 'z', '+', '', '+']),
    ('Q(x)', ['+', '||', '-', 'z', '+'])])
TAB_AB = tableau(['-2', '3'], [
    ('x+2', ['-', 'z', '+', '', '+']),
    ('x-3', ['-', '', '-', 'z', '+']),
    ('A(x)', ['+', 'z', '-', 'z', '+'])])
TAB_B3 = tableau(['-1', '2', '5'], [
    ('B(x)', ['-', 'z', '+', 'z', '-', 'z', '+'])])

# =============================================================================================
# Signe d'un produit · Cours (2-330, 2-268), Méthodes (2-268, 2-330)
# =============================================================================================

ajouter('C1-cours-carte-tableau-de-signes-d-un-produit', modele(
    "Cours : tableau de signes d'un produit", N_TS, '2-330', 1,
    [carte_v(r"Quand un produit est-il positif ? Comment dresser le tableau de signes de"
             r" $(ax+b)(cx+d)$ ?",
             [r"Un produit est " + PRIM_T('positif') + r" quand ses facteurs ont le même signe,"
              r" " + PRIM_T('négatif') + r" quand ils ont des signes contraires, **nul** quand un"
              r" facteur est nul.",
              r"Pour $(ax+b)(cx+d)$ : **une ligne par facteur**. Le facteur $ax+b$ s'annule en"
              r" $-\dfrac{b}{a}$ ; il a le signe de $a$ à droite de cette valeur, le signe contraire"
              r" à gauche.",
              r"Les valeurs qui annulent les facteurs sont rangées dans l'ordre croissant sur la"
              r" ligne des $x$. La ligne du produit s'obtient par la " + PRIM_T('règle des signes')
              + r", colonne par colonne, avec un $0$ sous chaque valeur.",
              r"Un facteur toujours positif (un carré, un nombre $>0$) ne change pas le signe.",
              r"Exemple : $A(x)=(x+1)(2-x)$.",
              TAB_C1],
             "Pense à la règle des signes de la multiplication : que faut-il connaître de chaque facteur ?")],
    [], 'Carte de cours : règle des signes d\'un produit, une ligne par facteur (valeur qui annule,'
    ' signe de a à droite), ligne du produit colonne par colonne, facteur toujours positif ;'
    ' exemple dessiné (x + 1)(2 − x)', carte=True))

H_C2 = "Pense à la règle des signes : un produit est positif quand ses facteurs ont le même signe."
V_C2, S_C2 = serie_vf([
    (r"$(x-2)(x+3)$ est positif sur $\left]-3\,;2\right[$.", False,
     [r"Sur $\left]-3\,;2\right[$, $x+3>0$ et $x-2<0$ : les facteurs ont des signes contraires,"
      r" le produit est " + PRIM_T('négatif') + r".",
      r"Il est positif à l'extérieur, sur $\left]-\infty\,;-3\right[$ et sur"
      r" $\left]2\,;+\infty\right[$."]),
    (r"Un produit de deux facteurs négatifs est positif.", True,
     [r"Deux facteurs de même signe donnent un produit " + PRIM_T('positif') + r" : par exemple"
      r" $(-2)\times(-3)=6$."]),
    (r"Dans un tableau de signes, on range les valeurs qui annulent les facteurs dans l'ordre"
     r" croissant.", True,
     [r"La ligne des $x$ va de $-\infty$ à $+\infty$ : les valeurs y sont rangées dans l'"
      + PRIM_T('ordre croissant') + r", quel que soit l'ordre des facteurs."]),
    (r"$-2(x-1)$ a le même signe que $x-1$.", False,
     [r"Le facteur $-2$ est négatif : il " + PRIM_T('change tous les signes') + r". $-2(x-1)$ est"
      r" du signe contraire de $x-1$ (sauf en $1$, où les deux sont nuls)."]),
    (r"$(x-4)^2$ est positif ou nul pour tout réel $x$.", True,
     [r"Un carré est toujours " + PRIM_T('positif ou nul') + r" ; $(x-4)^2$ s'annule seulement en"
      r" $4$."])],
    H_C2)
ajouter('C2-cours-vrai-faux-signe-d-un-produit', modele(
    "Cours : signe d'un produit, vrai ou faux", N_TS, '2-268', 1, V_C2, S_C2,
    'Vrai ou faux : (x − 2)(x + 3) négatif entre ses racines, produit de deux négatifs, valeurs'
    ' rangées dans l\'ordre croissant, facteur −2 qui change le signe, carré positif ou nul'))

H_M1 = "Regarde la forme de l'expression : un produit, une somme, un carré, un nombre en facteur ?"
V_M1, S_M1 = serie_choix([
    (r"Pour étudier le signe de $(2x-1)(x+3)$, on commence par :",
     r"chercher la valeur qui annule chaque facteur, puis dresser un tableau de signes",
     [r"développer : $2x^2+5x-3$",
      r"étudier le signe de $2x-1$, puis celui de $x+3$, sans les réunir",
      r"additionner les signes des deux facteurs"],
     [r"C'est déjà un " + PRIM_T('produit') + r" de facteurs du premier degré : leurs valeurs qui"
      r" annulent ($\dfrac{1}{2}$ et $-3$) et leurs signes vont dans un tableau, et la règle des"
      r" signes donne celui du produit.",
      r"Développer perd la forme produit ; étudier chaque facteur sans les réunir ne dit pas le"
      r" signe du produit."],
     ('tableau de signes', ['développer', 'facteurs sans conclure', 'signes additionnés'])),
    (r"Pour étudier le signe de $x^2-4$, on commence par :",
     r"le factoriser : $x^2-4=(x-2)(x+2)$, puis dresser un tableau de signes",
     [r"appliquer la règle des signes à $x^2$ et à $-4$",
      r"dire que $x^2-4$ est du signe de $x^2$, donc positif",
      r"dresser un tableau avec une ligne pour $x^2$ et une ligne pour $-4$"],
     [r"$x^2-4$ est une " + PRIM_T('somme') + r" : la règle des signes ne vaut que pour un produit."
      r" On factorise d'abord : $(x-2)(x+2)$.",
      r"$x^2-4$ n'est pas toujours positif : pour $x=0$, il vaut $-4$."],
     ('factoriser', ['règle des signes sur une somme', 'signe de x²', 'lignes des termes'])),
    (r"Pour étudier le signe de $A(x)=2x^2-6x$, on commence par :",
     r"le factoriser : $A(x)=2x(x-3)$, puis dresser un tableau de signes",
     [r"étudier le signe de $2x^2$ et de $-6x$, puis appliquer la règle des signes",
      r"dire que $2x^2$ est positif, donc $A(x)$ aussi",
      r"calculer $A(x)$ pour quelques valeurs de $x$ et conclure"],
     [r"$A(x)$ est développé : on le " + PRIM_T('factorise') + r" par $2x$, et le tableau de"
      r" signes de $2x(x-3)$ donne son signe.",
      r"$2x^2$ et $-6x$ sont des termes, pas des facteurs : la règle des signes ne s'applique"
      r" pas. Quelques valeurs ne suffisent pas à conclure."],
     ('factoriser', ['règle des signes sur les termes', 'signe de 2x²', 'quelques valeurs'])),
    (r"Dans le tableau de signes de $-3(x-2)(x+1)$, le facteur $-3$ :",
     r"a sa ligne, toujours $-$ : il change tous les signes du produit",
     [r"ne compte pas, car il ne s'annule jamais",
      r"s'annule en $x=-3$",
      r"change seulement le signe de $x-2$"],
     [r"$-3$ est " + PRIM_T('négatif') + r" pour tout $x$ : sa ligne porte $-$ partout, et la"
      r" ligne du produit est l'inverse de celle de $(x-2)(x+1)$.",
      r"Un nombre ne s'annule pas, mais son signe compte dans la règle des signes."],
     ('toujours −', ['ne compte pas', 's\'annule en −3', 'un seul facteur'])),
    (r"Dans le tableau de signes de $(x-1)^2(x+4)$, le facteur $(x-1)^2$ :",
     r"est positif ou nul : il ne change aucun signe, il s'annule seulement en $1$",
     [r"change de signe en $1$, comme $x-1$",
      r"est toujours strictement positif, il ne s'annule pas",
      r"est négatif à gauche de $1$"],
     [r"Un carré est " + PRIM_T('positif ou nul') + r" : sa ligne porte $+$ partout, et $0$ sous"
      r" $1$. Le produit a le signe de $x+4$, sauf en $1$ où il est nul.",
      r"$(x-1)^2$ ne change pas de signe en $1$ : il y touche $0$, puis redevient positif."],
     ('positif ou nul', ['change de signe', 'jamais nul', 'négatif à gauche']))],
    H_M1)
ajouter('M1-methode-etudier-le-signe-par-quoi-commencer', modele(
    "Méthode : étudier le signe d'une expression, par quoi commencer ?", N_TS, '2-268', 2, V_M1,
    S_M1,
    'Choisir la démarche, sans calculer : produit (tableau de signes), somme x² − 4 (factoriser),'
    ' 2x² − 6x (factoriser, pas développer), facteur −3 (change tous les signes), carré en facteur'
    ' (positif ou nul) (pièges : développer, facteurs sans conclure, règle des signes sur une somme)',
    delay=45))

H_M2 = "Commence par ce qui annule chaque facteur, et finis par la ligne du produit."
V_M2 = [
    ranger(r"On dresse le tableau de signes de $A(x)=(2x-6)(x+1)$. Remets les étapes dans"
           r" l'ordre.",
           [r"$2x-6=0$ pour $x=3$ ; $x+1=0$ pour $x=-1$.",
            r"On place $-1$, puis $3$, sur la ligne des $x$, dans l'ordre croissant.",
            r"Ligne de $2x-6$ : $-$ avant $3$, $+$ après ; ligne de $x+1$ : $-$ avant $-1$, $+$"
            r" après.",
            r"On complète chaque ligne par un $0$ sous la valeur qui annule son facteur.",
            r"Ligne de $A(x)$, par la règle des signes, colonne par colonne : $+$, $0$, $-$, $0$,"
            r" $+$."],
           [r"On cherche les " + PRIM_T('valeurs qui annulent') + r" les facteurs, on les range,"
            r" on remplit la ligne de chaque facteur (signes et $0$), puis celle du produit.",
            tableau(['-1', '3'], [
                ('2x-6', ['-', '', '-', 'z', '+']),
                ('x+1', ['-', 'z', '+', '', '+']),
                ('A(x)', ['+', 'z', '-', 'z', '+'])])],
           H_M2),
    ranger(r"On dresse le tableau de signes de $B(x)=x(-2x+8)$. Remets les étapes dans l'ordre.",
           [r"Le facteur $x$ s'annule en $0$ ; $-2x+8=0$ pour $x=4$.",
            r"On place $0$, puis $4$, sur la ligne des $x$, dans l'ordre croissant.",
            r"Ligne de $x$ : $-$ avant $0$, $+$ après ; ligne de $-2x+8$ : $+$ avant $4$, $-$ après"
            r" (signe de $-2$ à droite de $4$).",
            r"On complète chaque ligne par un $0$ sous la valeur qui annule son facteur.",
            r"Ligne de $B(x)$, par la règle des signes, colonne par colonne : $-$, $0$, $+$, $0$,"
            r" $-$."],
           [r"Même démarche que pour $(ax+b)(cx+d)$ : le facteur $x$ s'annule en $0$, et son signe"
            r" est celui de $x$.",
            tableau(['0', '4'], [
                ('x', ['-', 'z', '+', '', '+']),
                ('-2x+8', ['+', '', '+', 'z', '-']),
                ('B(x)', ['-', 'z', '+', 'z', '-'])])],
           H_M2),
]
S_M2 = specs_ranger(0, ordre('M2-0', 5)) + specs_ranger(1, ordre('M2-1', 5))
ajouter('M2-methode-tableau-de-signes-d-un-produit-les-etapes', modele(
    "Méthode : tableau de signes d'un produit, les étapes", N_TS, '2-330', 2, V_M2, S_M2,
    'Ranger : valeurs qui annulent, rangées sur la ligne des x, signe de chaque facteur, 0 sous'
    ' chaque valeur, règle des signes colonne par colonne ; pour (2x − 6)(x + 1), puis x(−2x + 8)',
    delay=60))

# =============================================================================================
# Signe d'un quotient · Cours (2-446, 2-426), Méthodes (2-446)
# =============================================================================================

ajouter('C3-cours-carte-tableau-de-signes-d-un-quotient', modele(
    "Cours : tableau de signes d'un quotient", N_TS, '2-446', 1,
    [carte_v(r"Comment dresser le tableau de signes d'un quotient $\dfrac{A(x)}{B(x)}$ ?",
             [r"$\dfrac{A}{B}$ suit la " + PRIM_T('même règle des signes') + r" que $A\times B$ :"
              r" positif quand $A$ et $B$ ont le même signe, négatif sinon.",
              r"Il **n'existe pas** quand $B=0$ : c'est une " + PRIM_T('valeur interdite') + r","
              r" marquée d'une **double barre** dans la ligne du quotient.",
              r"Il est **nul** quand $A=0$ et $B\neq 0$.",
              r"Une ligne pour $A$, une ligne pour $B$, puis celle de $\dfrac{A}{B}$.",
              r"Exemple : $Q(x)=\dfrac{x-1}{x+2}$, valeur interdite $-2$.",
              TAB_C3],
             "Pense au produit A × B : qu'est-ce qui change quand B est au dénominateur ?")],
    [], 'Carte de cours : A/B a la règle des signes de A × B, valeur interdite (B = 0) en double'
    ' barre, nul quand A = 0 et B ≠ 0, une ligne pour A, B, A/B ; exemple dessiné (x − 1)/(x + 2)',
    carte=True))

H_C4 = "Un quotient suit la règle des signes d'un produit, mais il n'existe pas quand le dénominateur est nul."
V_C4, S_C4 = serie_vf([
    (r"$\dfrac{x-1}{x+2}$ et $(x-1)(x+2)$ ont le même signe là où le quotient existe.", True,
     [r"Diviser ou multiplier par $x+2$ suit la " + PRIM_T('même règle des signes') + r" : le"
      r" quotient et le produit ont le même signe pour $x\neq -2$."]),
    (r"$\dfrac{x-1}{x+2}$ est nul pour $x=-2$.", False,
     [r"Pour $x=-2$, le dénominateur est nul : le quotient " + PRIM_T("n'existe pas") + r"."
      r" Il est nul pour $x=1$, où le numérateur s'annule."]),
    (r"Dans un tableau de signes, la double barre marque une valeur où le quotient n'existe pas.",
     True,
     [r"La double barre marque une " + PRIM_T('valeur interdite') + r" : le dénominateur y est"
      r" nul."]),
    (r"Un quotient de deux nombres négatifs est négatif.", False,
     [r"Deux nombres de même signe donnent un quotient " + PRIM_T('positif') + r" : par exemple"
      r" $\dfrac{-6}{-2}=3$."]),
    (r"$\dfrac{x-3}{x-3}$ vaut $1$ pour tout réel $x$.", False,
     [r"Pour $x=3$, le dénominateur est nul : le quotient " + PRIM_T("n'existe pas") + r". Il vaut"
      r" $1$ seulement pour $x\neq 3$."])],
    H_C4)
ajouter('C4-cours-vrai-faux-signe-d-un-quotient', modele(
    "Cours : signe d'un quotient, vrai ou faux", N_TS, '2-426', 1, V_C4, S_C4,
    'Vrai ou faux : quotient et produit de même signe, quotient qui n\'existe pas en −2, double'
    ' barre, quotient de deux négatifs, (x − 3)/(x − 3) qui n\'existe pas en 3'))

H_M3 = "Une valeur qui annule le numérateur donne 0 ; une valeur qui annule le dénominateur est interdite."
V_M3, S_M3 = serie_choix([
    (r"Dans le tableau de signes de $\dfrac{2x-4}{x+3}$, sous $x=2$, la ligne du quotient porte :",
     r"un $0$ : $2$ annule le numérateur, pas le dénominateur",
     [r"une double barre, car $2$ annule un facteur",
      r"le signe $+$",
      r"rien, car $2$ n'est pas une valeur interdite"],
     [r"$2\times 2-4=0$ et $2+3\neq 0$ : le quotient est " + PRIM_T('nul') + r" en $2$, on écrit"
      r" $0$.",
      r"La double barre est réservée aux valeurs qui annulent le dénominateur."],
     ('0', ['double barre', 'signe +', 'rien'])),
    (r"Dans le tableau de signes de $\dfrac{2x-4}{x+3}$, sous $x=-3$, la ligne du quotient porte :",
     r"une double barre : $-3$ annule le dénominateur, le quotient n'existe pas",
     [r"un $0$, car $-3$ annule un facteur",
      r"le signe de la colonne voisine",
      r"rien : on met seulement un $0$ dans la ligne de $x+3$"],
     [r"$-3+3=0$ : $-3$ est la " + PRIM_T('valeur interdite') + r", marquée d'une double barre"
      r" dans la ligne du quotient.",
      r"Un $0$ dirait que le quotient est nul, alors qu'il n'existe pas ; sans double barre, on"
      r" oublie de l'exclure des solutions."],
     ('double barre', ['0', 'signe voisin', 'rien'])),
    (r"Entre $-3$ et $2$, pour trouver le signe de $\dfrac{2x-4}{x+3}$, on :",
     r"applique la règle des signes aux lignes de $2x-4$ et de $x+3$, comme pour un produit",
     [r"prend le signe du numérateur seulement",
      r"prend le signe du dénominateur seulement",
      r"soustrait le signe du dénominateur à celui du numérateur"],
     [r"Un quotient suit la " + PRIM_T('règle des signes') + r" d'un produit : ici $2x-4<0$ et"
      r" $x+3>0$, le quotient est négatif.",
      r"Les deux lignes comptent : le signe d'une seule ne suffit pas."],
     ('règle des signes', ['numérateur seul', 'dénominateur seul', 'soustraction'])),
    (r"Pour $\dfrac{x-1}{(x-1)(x+2)}$, la valeur $1$ annule le numérateur et le dénominateur. Sous"
     r" $1$, la ligne du quotient porte :",
     r"une double barre : le quotient n'existe pas en $1$",
     [r"un $0$, car le numérateur est nul",
      r"le nombre $\dfrac{1}{3}$, car on simplifie par $x-1$",
      r"un $0$ et une double barre"],
     [r"Le dénominateur est nul en $1$ : la " + PRIM_T('double barre') + r" l'emporte, même si le"
      r" numérateur est nul aussi.",
      r"Simplifier par $x-1$ n'est permis que pour $x\neq 1$."],
     ('double barre', ['0', 'simplifier', '0 et double barre'])),
    (r"Le dénominateur de $\dfrac{x-5}{x^2+1}$ est toujours strictement positif. Le signe du"
     r" quotient est :",
     r"celui de $x-5$",
     [r"celui de $x^2+1$, donc toujours positif",
      r"le contraire de celui de $x-5$",
      r"impossible à trouver sans la valeur interdite"],
     [r"$x^2+1>0$ ne change aucun signe et ne s'annule jamais : il n'y a " + PRIM_T('pas de valeur'
      r' interdite') + r", et le quotient a le signe de $x-5$.",
      r"Un dénominateur positif garde le signe du numérateur."],
     ('signe de x − 5', ['toujours positif', 'contraire', 'valeur interdite']))],
    H_M3)
ajouter('M3-methode-tableau-de-signes-d-un-quotient-0-ou-double-barre', modele(
    "Méthode : tableau de signes d'un quotient, 0 ou double barre ?", N_TS, '2-446', 2, V_M3,
    S_M3,
    'Choisir, sans calculer : 0 sous la valeur qui annule le numérateur, double barre sous la valeur'
    ' interdite, règle des signes entre deux valeurs, double barre quand les deux s\'annulent,'
    ' dénominateur x² + 1 (pièges : 0 sous la valeur interdite, double barre oubliée)', delay=45))

# =============================================================================================
# Équations et inéquations produit · Méthodes (2-450), Problèmes (2-450)
# =============================================================================================

H_M4 = "Lis la dernière ligne du tableau, celle de l'expression entière, pas celle d'un facteur."
E_AB = r"Le tableau donne le signe de $A(x)=(x+2)(x-3)$.\n\n" + TAB_AB + r"\n\n"
V_M4, S_M4 = serie_choix([
    (E_AB + r"Les solutions de $A(x)=0$ sont :",
     r"$-2$ et $3$, les valeurs marquées $0$ dans la ligne de $A(x)$",
     [r"les nombres des intervalles où $A(x)$ porte $+$",
      r"$2$ et $-3$",
      r"$0$"],
     [r"$A(x)=0$ pour les valeurs où la ligne de $A(x)$ porte un " + PRIM_T('0') + r" :"
      r" $S=\{-2\,;3\}$.",
      r"Les signes des facteurs se lisent sur les lignes ; $2$ et $-3$ ont le signe changé."],
     ('valeurs marquées 0', ['intervalles +', 'signes changés', '0'])),
    (E_AB + r"L'ensemble des solutions de $A(x)>0$ est :",
     r"$\left]-\infty\,;-2\right[\cup\left]3\,;+\infty\right[$",
     [r"$\left]-\infty\,;-2\right]\cup\left[3\,;+\infty\right[$",
      r"$\left]-2\,;+\infty\right[$, où $x+2$ porte $+$",
      r"$\left]3\,;+\infty\right[$"],
     [r"On lit les $+$ de la ligne de $A(x)$, " + PRIM_T('bornes exclues') + r" car l'inégalité"
      r" est stricte : $\left]-\infty\,;-2\right[\cup\left]3\,;+\infty\right[$.",
      r"La ligne de $x+2$ n'est pas celle du produit ; $\left]3\,;+\infty\right[$ oublie un"
      r" intervalle."],
     ('deux intervalles ouverts', ['bornes incluses', 'ligne d\'un facteur', 'un intervalle oublié'])),
    (E_AB + r"L'ensemble des solutions de $A(x)\leqslant 0$ est :",
     r"$\left[-2\,;3\right]$",
     [r"$\left]-2\,;3\right[$",
      r"$\left]-\infty\,;-2\right]\cup\left[3\,;+\infty\right[$",
      r"$\left]-\infty\,;3\right]$, où $x-3$ porte $-$ ou $0$"],
     [r"On lit les $-$ et les $0$ de la ligne de $A(x)$ : $A$ s'annule en $-2$ et $3$, les"
      r" " + PRIM_T('bornes sont incluses') + r".",
      r"$\left]-\infty\,;-2\right]\cup\left[3\,;+\infty\right[$ est le signe lu à l'envers ; la"
      r" ligne de $x-3$ n'est pas celle du produit."],
     ('bornes incluses', ['crochets ouverts', 'signe à l\'envers', 'ligne d\'un facteur'])),
    (r"Le tableau donne le signe de $B(x)=(x+1)(x-2)(x-5)$.\n\n" + TAB_B3 + r"\n\nL'ensemble des"
     r" solutions de $B(x)\geqslant 0$ est :",
     r"$\left[-1\,;2\right]\cup\left[5\,;+\infty\right[$",
     [r"$\left[-1\,;+\infty\right[$",
      r"$\left[-1\,;2\right]$",
      r"$\left[-1\,;2\right]\cap\left[5\,;+\infty\right[$"],
     [r"$B(x)$ porte $+$ ou $0$ sur deux intervalles : on les " + PRIM_T('réunit') + r" par"
      r" $\cup$.",
      r"$\left[-1\,;+\infty\right[$ garde $\left]2\,;5\right[$, où $B(x)<0$ ; l'intersection"
      r" $\cap$ de deux intervalles disjoints est vide."],
     ('réunion par ∪', ['un seul grand intervalle', 'un intervalle oublié', 'intersection'])),
    (r"Pour résoudre $(x-1)(x+4)>3(x-1)$, on commence par :",
     r"tout passer d'un côté et factoriser : $(x-1)(x+4)-3(x-1)=(x-1)(x+1)>0$",
     [r"diviser les deux membres par $x-1$ : $x+4>3$",
      r"dresser le tableau de signes de $(x-1)(x+4)$ et lire où il est positif",
      r"résoudre $x-1>3$ et $x+4>3$"],
     [r"Un tableau de signes compare à $0$ : on " + PRIM_T("passe tout d'un côté") + r", puis on"
      r" factorise par $x-1$.",
      r"Diviser par $x-1$ change le sens quand $x-1<0$ ; le tableau de $(x-1)(x+4)$ oublie le"
      r" membre de droite."],
     ('tout d\'un côté, factoriser', ['diviser par x − 1', 'membre de droite oublié', 'facteurs séparés']))],
    H_M4)
ajouter('M4-methode-lire-les-solutions-dans-un-tableau-de-signes', modele(
    'Méthode : lire les solutions dans un tableau de signes', N_TS, '2-450', 2, V_M4, S_M4,
    'Choisir, avec un tableau donné : A(x) = 0 (valeurs marquées 0), A(x) > 0 (bornes exclues),'
    ' A(x) ⩽ 0 (bornes incluses), réunion par ∪, A(x) > B(x) (tout d\'un côté, factoriser) (pièges'
    ' : ligne d\'un facteur, crochets, intervalle oublié)', delay=45))

# --- P1 : quand un produit est-il positif ? (2-450) ------------------------------------------

M_P1A_ENV = (r"Sur ces intervalles, le bénéfice est négatif : l'entreprise y perd de l'argent."
             r" Elle gagne là où la ligne du produit porte $+$.")
M_P1A_BOR = (r"Pour ${{a}}$ et ${{b}}$ centaines, le bénéfice est nul : l'entreprise ne gagne rien."
             r" Gagner de l'argent, c'est un bénéfice strictement positif : crochets ouverts.")
M_P1A_FAC = (r"Tu as lu la ligne du facteur $x - {{a}}$ seulement : le facteur ${{b}} - x$ devient"
             r" négatif après ${{b}}$, et le produit aussi.")

M_P1B_ENV = (r"Sur ces intervalles, la hauteur est négative : la balle serait sous le sol. Lis les"
             r" $+$ de la dernière ligne.")
M_P1B_BOR = (r"Aux instants $0$ et ${{w}}$, la hauteur est nulle : la balle touche le sol."
             r" « Au-dessus du sol » demande une hauteur strictement positive : crochets ouverts.")
M_P1B_FAC = (r"Tu as lu la ligne du facteur $t - {{w}}$ seulement : le facteur $-5 t$ change de signe"
             r" en $0$, et un temps est positif.")

M_P1C_ENV = (r"Entre ${{p}}$ et ${{q}}$, le produit est positif : l'aire y dépasse ${{k}}$ cm². Lis"
             r" les $-$ de la ligne du produit.")
M_P1C_BOR = (r"Pour $x = {{p}}$ et $x = {{q}}$, l'aire vaut exactement ${{k}}$ cm² : elle n'est pas"
             r" strictement inférieure. Crochets ouverts en ${{p}}$ et ${{q}}$.")
M_P1C_CTX = (r"$x$ et ${{c}} - x$ sont des longueurs : $x$ est entre $0$ et ${{c}}$. Ne garde que ces"
             r" valeurs.")

V_P1 = [
    variation(r"Une entreprise fabrique $x$ centaines d'objets, avec $x\in\left[0\,;10\right]$. Son"
              r" bénéfice, en milliers d'euros, est $(x-{{a}})({{b}}-x)$.\n\nL'ensemble des quantités"
              r" $x$ pour lesquelles l'entreprise gagne de l'argent est $S=?$.",
              [var('a', '1..3'), var('b', '5..8')],
              [case(']{{a}};{{b}}[', [
                  erreur(r'[0;{{a}}[\cup]{{b}};10]', M_P1A_ENV, 'Signe lu à l\'envers'),
                  erreur('[{{a}};{{b}}]', M_P1A_BOR, 'Bornes incluses'),
                  erreur(']{{a}};10]', M_P1A_FAC, 'Ligne d\'un facteur')],
                  answerKind='intervalles')],
              [r"$x-{{a}}$ s'annule en ${{a}}$, ${{b}}-x$ s'annule en ${{b}}$ ; le facteur"
               r" ${{b}}-x$ a le signe de $-1$ à droite de ${{b}}$.",
               tableau(['{{a}}', '{{b}}'], [
                   ('x-{{a}}', ['-', 'z', '+', '', '+']),
                   ('{{b}}-x', ['+', '', '+', 'z', '-']),
                   ('(x-{{a}})({{b}}-x)', ['-', 'z', '+', 'z', '-'])]),
               r"L'entreprise gagne de l'argent quand le bénéfice est " + PRIM_T('strictement positif')
               + r" : $S=" + pm(r'\left]{{a}}\,;{{b}}\right[') + r"$, contenu dans"
               r" $\left[0\,;10\right]$."],
              r"Gagner de l'argent, c'est un bénéfice strictement positif : dresse le tableau de"
              r" signes du produit."),
    variation(r"Une balle est lancée du sol. Sa hauteur, en mètres, au bout de $t$ secondes est"
              r" $-5t(t-{{w}})$, pour $t\geqslant 0$ jusqu'à ce qu'elle retombe.\n\nL'ensemble"
              r" des instants $t$ où la balle est au-dessus du sol est $S=?$.",
              [var('w', '2..5')],
              [case(']0;{{w}}[', [
                  erreur(r']-\infty;0[\cup]{{w}};+\infty[', M_P1B_ENV, 'Signe lu à l\'envers'),
                  erreur('[0;{{w}}]', M_P1B_BOR, 'Bornes incluses'),
                  erreur(r']-\infty;{{w}}[', M_P1B_FAC, 'Ligne d\'un facteur')],
                  answerKind='intervalles')],
              [r"$-5t$ s'annule en $0$, $t-{{w}}$ s'annule en ${{w}}$.",
               tableau_t(['0', '{{w}}'], [
                   ('-5t', ['+', 'z', '-', '', '-']),
                   ('t-{{w}}', ['-', '', '-', 'z', '+']),
                   ('-5t(t-{{w}})', ['-', 'z', '+', 'z', '-'])], 't'),
               r"La balle est au-dessus du sol quand sa hauteur est " + PRIM_T('strictement positive')
               + r" : $S=" + pm(r'\left]0\,;{{w}}\right[') + r"$."],
              r"Au-dessus du sol, la hauteur est strictement positive : dresse le tableau de signes"
              r" du produit."),
    variation(r"Un rectangle a pour côtés $x$ et ${{c}}-x$, en cm, avec $0<x<{{c}}$. On vérifie"
              r" que $x({{c}}-x)-{{k}}=(x-{{p}})({{q}}-x)$.\n\nL'ensemble des valeurs de $x$ pour"
              r" lesquelles l'aire du rectangle est strictement inférieure à ${{k}}$ cm² est $S=?$.",
              [var('p', '1..4'), var('g', '2..5'), var('q', 'eval:p+g'), var('c', 'eval:2*p+g'),
               var('k', 'eval:p*(p+g)')],
              [case(r']0;{{p}}[\cup]{{q}};{{c}}[', [
                  erreur(']{{p}};{{q}}[', M_P1C_ENV, 'Signe lu à l\'envers'),
                  erreur(r']0;{{p}}]\cup[{{q}};{{c}}[', M_P1C_BOR, 'Bornes incluses'),
                  erreur(r']-\infty;{{p}}[\cup]{{q}};+\infty[', M_P1C_CTX, 'Contexte oublié')],
                  answerKind='intervalles')],
              [r"L'aire est $x({{c}}-x)$ ; elle est inférieure à ${{k}}$ quand"
               r" $x({{c}}-x)-{{k}}<0$, c'est-à-dire $(x-{{p}})({{q}}-x)<0$.",
               tableau(['{{p}}', '{{q}}'], [
                   ('x-{{p}}', ['-', 'z', '+', '', '+']),
                   ('{{q}}-x', ['+', '', '+', 'z', '-']),
                   ('(x-{{p}})({{q}}-x)', ['-', 'z', '+', 'z', '-'])]),
               r"Le produit est strictement négatif sur $\left]-\infty\,;{{p}}\right[$ et sur"
               r" $\left]{{q}}\,;+\infty\right[$ ; avec $0<x<{{c}}$ :"
               r" $S=" + pm(r'\left]0\,;{{p}}\right[\cup\left]{{q}}\,;{{c}}\right[') + r"$."],
              r"Ramène la comparaison à « produit < 0 », puis garde seulement les $x$ entre $0$ et"
              r" la somme des côtés."),
]
VP1A = {'a': 2, 'b': 6}
VP1B = {'w': 4}
VP1C = {'p': 2, 'g': 3, 'q': 5, 'c': 7, 'k': 10}
S_P1 = [
    spec('Bonne réponse', 0, ']2;6[', 'correct', VP1A),
    spec('Erreur : signe lu à l\'envers', 0, r'[0;2[\cup]6;10]', 'incorrect', VP1A, M_P1A_ENV),
    spec('Erreur : bornes incluses', 0, '[2;6]', 'incorrect', VP1A, M_P1A_BOR),
    spec('Erreur : ligne d\'un facteur', 0, ']2;10]', 'incorrect', VP1A, M_P1A_FAC),
    spec('Bonne réponse', 1, ']0;4[', 'correct', VP1B),
    spec('Erreur : signe lu à l\'envers', 1, r']-\infty;0[\cup]4;+\infty[', 'incorrect', VP1B,
         M_P1B_ENV),
    spec('Erreur : bornes incluses', 1, '[0;4]', 'incorrect', VP1B, M_P1B_BOR),
    spec('Erreur : ligne d\'un facteur', 1, r']-\infty;4[', 'incorrect', VP1B, M_P1B_FAC),
    spec('Bonne réponse', 2, r']0;2[\cup]5;7[', 'correct', VP1C),
    spec('Erreur : signe lu à l\'envers', 2, ']2;5[', 'incorrect', VP1C, M_P1C_ENV),
    spec('Erreur : bornes incluses', 2, r']0;2]\cup[5;7[', 'incorrect', VP1C, M_P1C_BOR),
    spec('Erreur : contexte oublié', 2, r']-\infty;2[\cup]5;+\infty[', 'incorrect', VP1C,
         M_P1C_CTX),
]
ajouter('P1-probleme-quand-un-produit-est-il-positif', modele(
    'Problème : quand un produit est-il positif ?', N_TS, '2-450', 2, V_P1, S_P1,
    'Bénéfice (x − a)(b − x) sur [0 ; 10], hauteur d\'une balle −5t(t − T), aire d\'un rectangle'
    ' x(c − x) sous une valeur, forme factorisée donnée ; S = ? en intervalles ; pièges : signe lu'
    ' à l\'envers, bornes incluses, ligne d\'un facteur, contexte oublié', cours=False, delay=120))

# =============================================================================================
# Inéquations quotient · Méthodes (2-451), Problèmes (2-451)
# =============================================================================================

H_M5 = "Cherche d'abord la valeur interdite, et compare le quotient à 0 avant le tableau."
V_M5 = [
    ranger(r"On résout $\dfrac{2x-6}{x+1}\geqslant 0$. Remets les étapes dans l'ordre.",
           [r"Valeur interdite : $x+1=0$ pour $x=-1$.",
            r"Le numérateur $2x-6$ s'annule en $x=3$.",
            r"Tableau de signes : lignes de $2x-6$ et de $x+1$, puis celle du quotient $Q(x)$, avec une"
            r" double barre sous $-1$.",
            r"On lit les $+$ et le $0$ de la ligne du quotient : $x<-1$ ou $x\geqslant 3$.",
            r"Crochet ouvert en $-1$, même avec $\geqslant$ :"
            r" $S=\left]-\infty\,;-1\right[\cup\left[3\,;+\infty\right[$."],
           [r"La " + PRIM_T('valeur interdite') + r" d'abord, puis la valeur qui annule le"
            r" numérateur, le tableau, la lecture, et la conclusion.",
            tableau(['-1', '3'], [
                ('2x-6', ['-', '', '-', 'z', '+']),
                ('x+1', ['-', 'z', '+', '', '+']),
                (r'Q(x)', ['+', '||', '-', 'z', '+'])])],
           H_M5),
    ranger(r"On résout $\dfrac{x+5}{x-1}\leqslant 2$. Remets les étapes dans l'ordre.",
           [r"On passe tout d'un côté : $\dfrac{x+5}{x-1}-2\leqslant 0$.",
            r"Même dénominateur : $\dfrac{x+5-2(x-1)}{x-1}=\dfrac{-x+7}{x-1}\leqslant 0$.",
            r"Tableau de signes de $-x+7$, de $x-1$ (valeur interdite $1$) et du quotient $Q(x)$.",
            r"Conclusion : $S=\left]-\infty\,;1\right[\cup\left[7\,;+\infty\right[$."],
           [r"Un tableau de signes compare à $0$ : on " + PRIM_T("passe tout d'un côté") + r","
            r" on réduit au même dénominateur, puis on dresse le tableau.",
            tableau(['1', '7'], [
                ('-x+7', ['+', '', '+', 'z', '-']),
                ('x-1', ['-', 'z', '+', '', '+']),
                (r'Q(x)', ['-', '||', '+', 'z', '-'])])],
           H_M5),
]
S_M5 = specs_ranger(0, ordre('M5-0', 5)) + specs_ranger(1, ordre('M5-1'))
ajouter('M5-methode-inequation-quotient-les-etapes', modele(
    'Méthode : inéquation quotient, les étapes', N_TS, '2-451', 2, V_M5, S_M5,
    'Ranger : valeur interdite, valeur qui annule le numérateur, tableau, lecture des +, crochet'
    ' ouvert à la valeur interdite ; puis tout d\'un côté, même dénominateur, tableau, conclusion',
    delay=60))

# --- P2 : un quotient en situation (2-451) --------------------------------------------------

M_P2A_ENV = (r"Sur ces intervalles, le quotient est positif : le coût moyen y dépasse le seuil. Lis"
             r" les $-$ et les $0$ de la dernière ligne.")
M_P2A_BOR = (r"Pour ${{p}}$ et ${{q}}$ centaines, le coût moyen vaut exactement ${{s}}$ : « inférieur"
             r" ou égal » les garde, crochets fermés.")
M_P2A_CTX = (r"Une quantité produite est positive : $x > 0$. Le quotient est négatif avant $0$, mais"
             r" ces valeurs n'ont pas de sens ici.")

M_P2B_ENV = (r"Avant ${{t0}}$ h, la concentration est sous le seuil : tu as lu la ligne à l'envers."
             r" Cherche les $+$ et le $0$ du quotient.")
M_P2B_BOR = (r"À ${{t0}}$ h, la concentration vaut exactement ${{s}}$ mg/L : « au moins » la garde,"
             r" crochet fermé.")
M_P2B_CTX = (r"Le temps est positif : $t\geqslant 0$. Avant $-{{b}}$, le quotient est positif, mais"
             r" ces valeurs n'ont pas de sens ici.")

M_P2C_ENV = (r"Pour ces vitesses, la vitesse moyenne ne dépasse pas ${{s}}$ km/h : c'est l'inverse"
             r" de ce qu'on cherche. Lis les $+$ du quotient.")
M_P2C_BOR = (r"Pour $v = {{w}}$, la vitesse moyenne vaut exactement ${{s}}$ km/h : elle ne la dépasse"
             r" pas, crochet ouvert.")
M_P2C_INT = (r"$-{{a}}$ est la valeur interdite : le quotient n'y existe pas, elle n'est jamais"
             r" solution. Et une vitesse est positive : ne garde que $v > 0$.")

V_P2 = [
    variation(r"Une entreprise fabrique $x$ centaines d'objets, avec $x>0$. Le coût moyen d'une"
              r" centaine, en milliers d'euros, est $x+\dfrac{ {{k}} }{x}$. On vérifie que"
              r" $x+\dfrac{ {{k}} }{x}-{{s}}=\dfrac{(x-{{p}})(x-{{q}})}{x}$.\n\nL'ensemble des"
              r" quantités $x$ pour lesquelles le coût moyen est inférieur ou égal à ${{s}}$ milliers"
              r" d'euros est $S=?$.",
              [var('p', '1..3'), var('g', '2..5'), var('q', 'eval:p+g'), var('s', 'eval:2*p+g'),
               var('k', 'eval:p*(p+g)')],
              [case('[{{p}};{{q}}]', [
                  erreur(r']0;{{p}}[\cup]{{q}};+\infty[', M_P2A_ENV, 'Signe lu à l\'envers'),
                  erreur(']{{p}};{{q}}[', M_P2A_BOR, 'Bornes exclues'),
                  erreur(r']-\infty;0[\cup[{{p}};{{q}}]', M_P2A_CTX, 'Contexte oublié')],
                  answerKind='intervalles')],
              [r"Coût moyen inférieur ou égal à ${{s}}$ : $Q(x)=\dfrac{(x-{{p}})(x-{{q}})}{x}\leqslant 0$,"
               r" avec la valeur interdite $0$.",
               tableau(['0', '{{p}}', '{{q}}'], [
                   ('x-{{p}}', ['-', '', '-', 'z', '+', '', '+']),
                   ('x-{{q}}', ['-', '', '-', '', '-', 'z', '+']),
                   ('x', ['-', 'z', '+', '', '+', '', '+']),
                   ('Q(x)', ['-', '||', '+', 'z', '-', 'z', '+'])]),
               r"Le quotient est négatif ou nul sur $\left]-\infty\,;0\right[$ et sur"
               r" $\left[{{p}}\,;{{q}}\right]$ ; avec $x>0$ :"
               r" $S=" + pm(r'\left[{{p}}\,;{{q}}\right]') + r"$."],
              r"Utilise la forme factorisée donnée : dresse le tableau de signes du quotient, puis"
              r" garde les $x>0$."),
    variation(r"On injecte un médicament à un patient. Au bout de $t$ heures ($t\geqslant 0$), sa"
              r" concentration dans le sang, en mg/L, est $\dfrac{ {{a}}t}{t+{{b}}}$. On vérifie que"
              r" $\dfrac{ {{a}}t}{t+{{b}}}-{{s}}=\dfrac{ {{d}}(t-{{t0}})}{t+{{b}}}$.\n\nL'ensemble"
              r" des instants $t$ où la concentration est d'au moins ${{s}}$ mg/L est $S=?$.",
              [var('u', '1..3'), var('t0', '2..6'), var('b', '1..3'), var('s', 'eval:u*t0'),
               var('d', 'eval:u*b'), var('a', 'eval:u*(t0+b)')],
              [case(r'[{{t0}};+\infty[', [
                  erreur('[0;{{t0}}[', M_P2B_ENV, 'Signe lu à l\'envers'),
                  erreur(r']{{t0}};+\infty[', M_P2B_BOR, 'Borne exclue'),
                  erreur(r']-\infty;-{{b}}[\cup[{{t0}};+\infty[', M_P2B_CTX, 'Contexte oublié')],
                  answerKind='intervalles')],
              [r"Concentration d'au moins ${{s}}$ : $Q(t)=\dfrac{ {{d}}(t-{{t0}})}{t+{{b}}}\geqslant 0$,"
               r" avec la valeur interdite $-{{b}}$.",
               tableau_t(['-{{b}}', '{{t0}}'], [
                   ('{{d}}(t-{{t0}})', ['-', '', '-', 'z', '+']),
                   ('t+{{b}}', ['-', 'z', '+', '', '+']),
                   ('Q(t)', ['+', '||', '-', 'z', '+'])], 't'),
               r"Le quotient est positif ou nul sur $\left]-\infty\,;-{{b}}\right[$ et sur"
               r" $\left[{{t0}}\,;+\infty\right[$ ; avec $t\geqslant 0$ :"
               r" $S=" + pm(r'\left[{{t0}}\,;+\infty\right[') + r"$."],
              r"Utilise la forme factorisée donnée : dresse le tableau de signes du quotient, puis"
              r" garde les $t\geqslant 0$.",
              ['u*b > 1']),
    variation(r"Une automobiliste fait un aller-retour : l'aller à ${{a}}$ km/h, le retour à $v$"
              r" km/h ($v>0$). Sa vitesse moyenne sur le trajet est $\dfrac{ {{eval:2*a}}v}{v+{{a}}}$"
              r" km/h. On vérifie que $\dfrac{ {{eval:2*a}}v}{v+{{a}}}-{{s}}=\dfrac{ {{g}}(v-{{w}})}"
              r"{v+{{a}}}$.\n\nL'ensemble des vitesses $v$ du retour pour lesquelles la vitesse"
              r" moyenne dépasse ${{s}}$ km/h est $S=?$.",
              [var('m', '1..3'), var('n', '1..4'), var('a', 'eval:30*m'), var('w', 'eval:30*n'),
               var('s', 'eval:60*m*n/(m+n)'), var('g', 'eval:2*a-s')],
              [case(r']{{w}};+\infty[', [
                  erreur(']0;{{w}}[', M_P2C_ENV, 'Signe lu à l\'envers'),
                  erreur(r'[{{w}};+\infty[', M_P2C_BOR, 'Borne incluse'),
                  erreur(r']-\infty;-{{a}}]\cup]{{w}};+\infty[', M_P2C_INT,
                         'Valeur interdite incluse')],
                  answerKind='intervalles')],
              [r"Vitesse moyenne supérieure à ${{s}}$ : $Q(v)=\dfrac{ {{g}}(v-{{w}})}{v+{{a}}}>0$, avec la"
               r" valeur interdite $-{{a}}$.",
               tableau_t(['-{{a}}', '{{w}}'], [
                   ('{{g}}(v-{{w}})', ['-', '', '-', 'z', '+']),
                   ('v+{{a}}', ['-', 'z', '+', '', '+']),
                   ('Q(v)', ['+', '||', '-', 'z', '+'])], 'v'),
               r"Le quotient est strictement positif sur $\left]-\infty\,;-{{a}}\right[$ et sur"
               r" $\left]{{w}}\,;+\infty\right[$ ; avec $v>0$ :"
               r" $S=" + pm(r'\left]{{w}}\,;+\infty\right[') + r"$."],
              r"Utilise la forme factorisée donnée : dresse le tableau de signes du quotient, puis"
              r" garde les $v>0$.",
              ['m != n', 'm+n != 7']),
]
VP2A = {'p': 2, 'g': 3, 'q': 5, 's': 7, 'k': 10}
VP2B = {'u': 2, 't0': 3, 'b': 1, 's': 6, 'd': 2, 'a': 8}
VP2C = {'m': 2, 'n': 1, 'a': 60, 'w': 30, 's': 40, 'g': 80}
S_P2 = [
    spec('Bonne réponse', 0, '[2;5]', 'correct', VP2A),
    spec('Erreur : signe lu à l\'envers', 0, r']0;2[\cup]5;+\infty[', 'incorrect', VP2A, M_P2A_ENV),
    spec('Erreur : bornes exclues', 0, ']2;5[', 'incorrect', VP2A, M_P2A_BOR),
    spec('Erreur : contexte oublié', 0, r']-\infty;0[\cup[2;5]', 'incorrect', VP2A, M_P2A_CTX),
    spec('Bonne réponse', 1, r'[3;+\infty[', 'correct', VP2B),
    spec('Erreur : signe lu à l\'envers', 1, '[0;3[', 'incorrect', VP2B, M_P2B_ENV),
    spec('Erreur : borne exclue', 1, r']3;+\infty[', 'incorrect', VP2B, M_P2B_BOR),
    spec('Erreur : contexte oublié', 1, r']-\infty;-1[\cup[3;+\infty[', 'incorrect', VP2B,
         M_P2B_CTX),
    spec('Bonne réponse', 2, r']30;+\infty[', 'correct', VP2C),
    spec('Erreur : signe lu à l\'envers', 2, ']0;30[', 'incorrect', VP2C, M_P2C_ENV),
    spec('Erreur : borne incluse', 2, r'[30;+\infty[', 'incorrect', VP2C, M_P2C_BOR),
    spec('Erreur : valeur interdite incluse', 2, r']-\infty;-60]\cup]30;+\infty[', 'incorrect',
         VP2C, M_P2C_INT),
]
ajouter('P2-probleme-un-quotient-en-situation', modele(
    'Problème : un quotient en situation', N_TS, '2-451', 2, V_P2, S_P2,
    'Coût moyen x + k/x sous un seuil, concentration at/(t + b) au-dessus d\'un seuil, vitesse'
    ' moyenne d\'un aller-retour qui dépasse une valeur, forme factorisée donnée ; S = ? en'
    ' intervalles ; pièges : signe lu à l\'envers, bornes, contexte oublié, valeur interdite'
    ' incluse', cours=False, delay=120))

# =============================================================================================
# Équation quotient · Cours (2-269), Méthodes (2-269)
# =============================================================================================

H_C5 = "Un quotient est nul quand son numérateur est nul, à condition que son dénominateur ne le soit pas."
V_C5, S_C5 = serie_vf([
    (r"$\dfrac{A(x)}{B(x)}=0$ équivaut à $A(x)=0$ et $B(x)\neq 0$.", True,
     [r"Un quotient est nul quand son " + PRIM_T('numérateur est nul') + r", et il n'existe que si"
      r" son dénominateur n'est pas nul."]),
    (r"L'équation $\dfrac{x-2}{x-2}=0$ a pour solution $2$.", False,
     [r"$2$ est la " + PRIM_T('valeur interdite') + r" : le quotient n'existe pas en $2$. Ailleurs,"
      r" il vaut $1$ : l'équation n'a aucune solution."]),
    (r"L'équation $\dfrac{3}{x}=6$ a pour solution $x=\dfrac{1}{2}$.", True,
     [r"Pour $x\neq 0$ : $3=6x$, donc " + p(r"x=\dfrac{1}{2}") + r", qui n'est pas interdite."]),
    (r"Pour résoudre une équation quotient, on cherche d'abord la valeur interdite.", True,
     [r"On cherche d'abord la " + PRIM_T('valeur interdite') + r" : une solution qui lui est égale"
      r" sera rejetée."]),
    (r"L'équation $\dfrac{x^2-1}{x-1}=0$ a deux solutions.", False,
     [r"$x^2-1=0$ pour $x=1$ ou $x=-1$, mais $1$ est la " + PRIM_T('valeur interdite') + r" :"
      r" la seule solution est $-1$."])],
    H_C5)
ajouter('C5-cours-vrai-faux-equation-quotient', modele(
    'Cours : équation quotient, vrai ou faux', N_EQQ, '2-269', 1, V_C5, S_C5,
    'Vrai ou faux : A/B = 0 équivaut à A = 0 et B ≠ 0, (x − 2)/(x − 2) = 0 sans solution,'
    ' 3/x = 6, valeur interdite d\'abord, (x² − 1)/(x − 1) = 0 qui rejette 1'))

H_M6 = "Commence toujours par la valeur interdite : une solution qui lui est égale est rejetée."
V_M6, S_M6 = serie_choix([
    (r"Pour résoudre $\dfrac{x+4}{x-2}=0$, on :",
     r"écarte la valeur interdite $2$, puis résout $x+4=0$ : $x=-4$ convient",
     [r"résout $x+4=0$ et $x-2=0$ : $S=\{-4\,;2\}$",
      r"écrit $x+4=x-2$",
      r"résout $x-2=0$ : $x=2$"],
     [r"Un quotient est nul quand son " + PRIM_T('numérateur est nul') + r" : $x=-4$, différent de"
      r" la valeur interdite $2$.",
      r"$2$ annule le dénominateur : le quotient n'y existe pas, ce n'est jamais une solution."],
     ('valeur interdite, puis numérateur', ['valeur interdite gardée', 'numérateur = dénominateur', 'dénominateur nul'])),
    (r"Pour résoudre $\dfrac{2x+1}{x-3}=5$, on :",
     r"écarte la valeur interdite $3$, puis résout $2x+1=5(x-3)$",
     [r"résout $2x+1=5$",
      r"résout $2x+1=5x-3$",
      r"résout $2x+1=0$"],
     [r"Pour $x\neq 3$, on multiplie les deux membres par $x-3$ : " + p(r"2x+1=5(x-3)") + r".",
      r"Le dénominateur ne disparaît pas ; dans $5(x-3)$, le $5$ multiplie aussi le $3$."],
     ('A = k B', ['dénominateur oublié', '5 non distribué', 'quotient nul'])),
    (r"Pour résoudre $\dfrac{6}{x}=4$, on :",
     r"écrit, pour $x\neq 0$ : $6=4x$, donc $x=\dfrac{6}{4}=\dfrac{3}{2}$",
     [r"écrit $x=6\times 4=24$",
      r"écrit $x=\dfrac{4}{6}$",
      r"écrit $x=6-4=2$"],
     [r"On multiplie par $x$ (non nul) : $6=4x$, puis " + p(r"x=\dfrac{6}{4}=\dfrac{3}{2}") + r".",
      r"$\dfrac{6}{24}$ et $\dfrac{6}{2/3}$ ne valent pas $4$ : on vérifie la solution."],
     ('x = a/b', ['produit', 'quotient renversé', 'soustraction'])),
    (r"Pour résoudre $\dfrac{x+1}{x-2}=\dfrac{3}{x}$, on :",
     r"écarte les valeurs interdites $2$ et $0$, puis écrit $x(x+1)=3(x-2)$",
     [r"écrit $3(x+1)=x(x-2)$",
      r"écrit $x+1=3$ et $x-2=x$",
      r"écrit $x(x+1)=3(x-2)$, sans valeur interdite"],
     [r"Deux quotients égaux : " + PRIM_T('produit en croix') + r", $A\times D=B\times C$, pour"
      r" $x\neq 2$ et $x\neq 0$.",
      r"Le produit en croix multiplie le numérateur de l'un par le dénominateur de l'autre ;"
      r" sans les valeurs interdites, on risque de garder une fausse solution."],
     ('valeurs interdites, produit en croix', ['croix mal faite', 'termes égalés', 'valeurs interdites oubliées'])),
    (r"En résolvant $\dfrac{x^2-9}{x-3}=0$, on trouve que le numérateur s'annule pour $x=3$ ou"
     r" $x=-3$. On conclut :",
     r"$S=\{-3\}$ : $3$ est la valeur interdite, elle est rejetée",
     [r"$S=\{-3\,;3\}$",
      r"$S=\{3\}$",
      r"$S=\varnothing$, car le numérateur et le dénominateur s'annulent tous les deux"],
     [r"$3$ annule le dénominateur : le quotient n'y existe pas, $3$ est " + PRIM_T('rejetée') + r"."
      r" Seul $-3$ convient.",
      r"$-3$ annule le numérateur sans annuler le dénominateur : c'est bien une solution."],
     ('rejeter la valeur interdite', ['valeur interdite gardée', 'seulement 3', 'aucune solution']))],
    H_M6)
ajouter('M6-methode-equation-quotient-quelle-demarche', modele(
    'Méthode : équation quotient, quelle démarche ?', N_EQQ, '2-269', 2, V_M6, S_M6,
    'Choisir la démarche : A/B = 0 (valeur interdite, puis A = 0), A/B = k (A = k B), a/x = b'
    ' (x = a/b), A/B = C/D (produit en croix), solution égale à la valeur interdite rejetée'
    ' (pièges : valeur interdite gardée, 5 non distribué, croix mal faite)', delay=45))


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


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
