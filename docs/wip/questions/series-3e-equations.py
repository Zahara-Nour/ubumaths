"""Écrit les 14 modèles neufs du chantier series-3e-equations (3e, « Trouver toutes les solutions :
équations et inéquations ») dans scripts/questions/3-series-equations/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-3e-equations-progress.md, section « Lot des
modèles : phase 0 », groupes A à D.

Formes (comme le lot series-3e-fonctions-lineaires) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), jamais de
  calcul, ou étapes à ranger (```ranger, `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- Cases : nombre ou ensemble, trois erreurs prévues par case ; A1 finit par un choix Oui / Non
  (sans erreur prévue). Aucune erreur ne vaut la bonne réponse sur un tirage (conditions des
  variations : t ≠ 0, t ≠ 1, d ≠ 0, c ≠ t, c ≠ 0 ; quotients de P3 jamais à moins d'un vingtième d'un
  entier, pour que l'arrondi au dixième ne soit pas entier).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Écart à la phase 0 : P2 sans figure, deux variations en texte (rectangle de côtés x + a et 2x − b,
puis x + a et 3x − b, qui demande de diviser par 2).

Rangement = nœud du point (arbre en prod, 2026-12-14) : 3-015 → « produit nul » ; 3-017 →
« Équations : premier degré » ; 3-014, 3-057 → « ax + b < c ».

Usage : python3 docs/wip/questions/series-3e-equations.py scripts/questions/3-series-equations
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
PRIM = r'\textcolor{{{color:primary.0}}}'

# Le message est réécrit à la résolution (couvrir-un-niveau.md § 5) : la spec le nomme sous sa
# forme réécrite ; le modèle garde l'écriture lisible. Les plus longues d'abord.
REECRITURES = [('$(-3)^2 = 9$', '$\\left( -3 \\right)^2 = 9$'),
               ('$-(2x - b) = -2x + b$', '$-\\left( 2 x - b \\right) = -2 x + b$'),
               ('$-(3x - b) = -3x + b$', '$-\\left( 3 x - b \\right) = -3 x + b$')]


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


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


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


def case(attendue, erreurs=None, ensemble=False):
    c = {'expectedAnswer': attendue}
    if ensemble:
        c = {'answerKind': 'intervalles', **c}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint):
    return {'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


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


def specs_cases(vi, justes, i, erreurs):
    """Une spec `incorrect` par erreur prévue de la case i ; `justes` = réponses justes de toutes
    les cases ; erreurs = liste de `erreur(…)`."""
    out = []
    for e in erreurs:
        reponses = list(justes)
        reponses[i] = e['answer']
        out.append(spec('Erreur : ' + e['label'], vi, reponses, 'incorrect',
                        message=e['message']))
    return out




def var(enonce, blanks, steps, hint, variables, conditions=None):
    """Variation à variables tirées : [(nom, expression)]."""
    return {'statement': enonce,
            'variables': [{'name': n, 'expression': e} for n, e in variables],
            'conditions': conditions or [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))



# Ordre affiché des étapes à ranger, relevé par ranger-attendus.ts (None = pas encore relevé)
ORDRES = {
    'M2': [['4', '0', '1', '2', '3'], None],
}

N_PN = 'Algèbre > Équations : produit et quotient > produit nul'
N_EQ = 'Algèbre > Équations : premier degré'
N_INEQ = 'Algèbre > Inéquations : premier degré > ax + b < c'


def c(contenu):
    return PRIM + '{' + contenu + '}'


OUI_NON = '\n\n```choix\nmelanger: non\n- Oui\n- Non\n```'


# =============================================================================================
# A. Équation produit nul (3-015)
# =============================================================================================

ajouter('C1-cours-carte-equation-produit-nul', modele(
    'Cours : l\'équation produit nul', N_PN, '3-015', 1,
    [carte_v('Comment résoudre une **équation produit nul**, comme $(x-2)(x+5)=0$ ?',
             [r'**Un produit est nul si et seulement si l\'un au moins de ses facteurs est nul.**',
              r'$(x-2)(x+5)=0 \iff x-2=0 \text{ ou } x+5=0 \iff x=2 \text{ ou } x=-5$.'
              r' L\'ensemble des solutions est $S=\{2\,;\,-5\}$.',
              r'La règle ne vaut que si l\'un des membres est $0$ : $(x-2)(x+5)=3$ ne se résout pas'
              r' ainsi.',
              r'Sinon, on passe tout dans un membre et on **factorise** : $x^2=3x \iff x^2-3x=0'
              r' \iff x(x-3)=0 \iff x=0 \text{ ou } x=3$. Diviser par $x$ ferait perdre la'
              r' solution $0$.'],
             'Un produit vaut $0$ seulement si l\'un des facteurs vaut $0$.')],
    [], 'Carte de cours : produit nul ⇔ un facteur nul, exemple (x − 2)(x + 5) = 0, S = {2 ; −5},'
    ' un membre doit être 0, factoriser d\'abord (x² = 3x)', cours=True, carte=True))

H_C2 = ('Un produit est nul si et seulement si l\'un de ses facteurs est nul : la règle ne vaut que'
        ' pour un produit égal à $0$.')
ajouter('C2-cours-vrai-faux-produit-nul', modele(
    'Cours : équation produit nul, vrai ou faux', N_PN, '3-015', 1,
    [vrai_faux(r'Les solutions de l\'équation $(x-3)(x+1)=0$ sont $3$ et $-1$.', True,
               [r'$(x-3)(x+1)=0 \iff x-3=0 \text{ ou } x+1=0 \iff x=3 \text{ ou } x=-1$.',
                r'$S=\{3\,;\,-1\}$.'], H_C2),
     vrai_faux(r'L\'équation $(x-3)(x+1)=5$ équivaut à : $x-3=5$ ou $x+1=5$.', False,
               [r'Un produit peut valoir $5$ sans qu\'aucun facteur ne vaille $5$ : $2,5\times 2=5$.',
                r'La règle du produit nul ne vaut que pour un produit égal à $0$.'], H_C2),
     vrai_faux(r'L\'équation $x(x+4)=0$ a une seule solution : $-4$.', False,
               [r'Le premier facteur est $x$ lui-même : $x=0$ est aussi une solution.',
                r'$x(x+4)=0 \iff x=0 \text{ ou } x=-4$ : $S=\{0\,;\,-4\}$.'], H_C2),
     vrai_faux(r'L\'équation $(2x-1)^2=0$ a une seule solution.', True,
               [r'$(2x-1)^2=(2x-1)(2x-1)$ : les deux facteurs sont égaux.',
                r'$2x-1=0 \iff x=\dfrac{1}{2}$ : une seule solution, $S=\left\{\dfrac{1}{2}\right\}$.'],
               H_C2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : (x − 3)(x + 1) = 0 → 3 et −1 (vrai) ; produit égal à 5 (faux) ; x(x + 4) = 0'
    ' une seule solution (faux) ; (2x − 1)² = 0 une seule solution (vrai)', cours=True))

H_M1 = ('Pour utiliser la règle du produit nul, il faut un **produit** dans un membre et **0** dans'
        ' l\'autre.')
ajouter('M1-methode-produit-nul-premiere-etape', modele(
    'Méthode : équation produit nul, quelle première étape ?', N_PN, '3-015', 1,
    [choix(r'Pour résoudre l\'équation $(x+2)(3x-1)=0$, quelle est la première étape ?',
           r'Écrire $x+2=0$ ou $3x-1=0$',
           [r'Développer $(x+2)(3x-1)$', r'Diviser les deux membres par $x+2$',
            r'Ajouter $1$ aux deux membres'],
           [r'C\'est déjà un produit égal à $0$ : on applique directement la règle du produit nul.',
            r'Développer ferait apparaître $x^2$ et compliquerait tout ; diviser par $x+2$ ferait'
            r' perdre la solution $-2$.'], H_M1),
     choix(r'Pour résoudre l\'équation $x^2-5x=0$, quelle est la première étape ?',
           r'Factoriser par $x$ : $x(x-5)=0$',
           [r'Diviser les deux membres par $x$', r'Écrire $x^2=5x$, donc $x=5$',
            r'Écrire $x^2=5x$, donc $x=\sqrt{5}$'],
           [r'$x^2-5x$ n\'est pas un produit : on le factorise par $x$, facteur commun.',
            r'Diviser par $x$ (ou « simplifier » $x^2=5x$) ferait perdre la solution $0$.'], H_M1),
     choix(r'Pour résoudre l\'équation $(x+1)(x-2)=(x+1)(2x+3)$, quelle est la première étape ?',
           r'Tout passer dans le membre de gauche, puis factoriser par $x+1$',
           [r'Diviser les deux membres par $x+1$', r'Écrire $x-2=2x+3$',
            r'Écrire $x+1=0$ ou $x-2=2x+3$, puis s\'arrêter'],
           [r'Le membre de droite n\'est pas $0$ : on écrit $(x+1)(x-2)-(x+1)(2x+3)=0$, puis on'
            r' factorise par $x+1$.',
            r'Diviser par $x+1$ (ou écrire $x-2=2x+3$) ferait perdre la solution $-1$.'], H_M1)],
    specs_choix(0, 'règle du produit nul', ['développer', 'diviser par x + 2', 'ajouter 1'])
    + specs_choix(1, 'factoriser par x', ['diviser par x', 'x = 5', 'x = √5'])
    + specs_choix(2, 'tout passer à gauche et factoriser',
                  ['diviser par x + 1', 'x − 2 = 2x + 3', 'produit nul mal posé']),
    'Choisir la première étape sans calculer : produit nul direct ; factoriser x² − 5x ; tout passer'
    ' dans un membre avant de factoriser (pièges : développer, diviser par un facteur)'))

H_P1 = ('Mets le problème en équation, passe tout dans un membre, puis factorise : la règle du produit'
        ' nul donne toutes les solutions.')
M_P1_PERDU = 'Il manque une solution : diviser par $x$ fait perdre $0$. Factorise par $x$ à la place.'
M_P1_SIGNE = 'Erreur de signe : $x - k = 0$ donne $x = k$.'
M_P1_SIGNE_PERDU = 'Il manque une solution, et l\'autre a le mauvais signe : factorise, puis résous chaque facteur.'
M_P1_BX = 'Tu as oublié le membre de droite : passe d\'abord tout dans un membre.'
M_P1_SIGNE1 = 'Erreur de signe dans le second facteur : vérifie en remplaçant $x$ par ta valeur.'
V_P1_0 = var(r'Je pense à un nombre. Son carré est égal à ${{k}}$ fois ce nombre.' + '\n\n'
             r'Quels nombres peuvent convenir ? Écris l\'ensemble de ces nombres.' + '\n\n$S=?$',
             [case(r'\{ 0 ; {{k}} \}',
                   [erreur(r'\{ {{k}} \}', M_P1_PERDU, 'Division par x'),
                    erreur(r'\{ 0 ; {{eval:-k}} \}', M_P1_SIGNE.replace('k', '{{k}}'), 'Signe'),
                    erreur(r'\{ {{eval:-k}} \}', M_P1_SIGNE_PERDU, 'Solution perdue et signe')], ensemble=True)],
             [r'On note $x$ le nombre : $x^2={{k}}x$.',
              r'$x^2-{{k}}x=0 \iff x(x-{{k}})=0 \iff x=0 \text{ ou } x={{k}}$.',
              r'Les nombres qui conviennent : $S=' + c(r'\{ 0 ; {{k}} \}') + '$.'], H_P1,
             [('k', '2..12')])
V_P1_1 = var(r'Je pense à un nombre. Je lui ajoute ${{a}}$, puis je multiplie le résultat par le'
             r' nombre de départ. J\'obtiens ${{b}}$ fois le nombre de départ.' + '\n\n'
             r'Quels nombres de départ peuvent convenir ? Écris l\'ensemble de ces nombres.'
             + '\n\n$S=?$',
             [case(r'\{ 0 ; {{eval:b-a}} \}',
                   [erreur(r'\{ {{eval:b-a}} \}', M_P1_PERDU, 'Division par x'),
                    erreur(r'\{ 0 ; {{eval:-a}} \}', M_P1_BX, 'Membre de droite oublié'),
                    erreur(r'\{ 0 ; {{eval:a-b}} \}', M_P1_SIGNE1, 'Signe')], ensemble=True)],
             [r'On note $x$ le nombre : $x(x+{{a}})={{b}}x$.',
              r'$x(x+{{a}})-{{b}}x=0 \iff x(x+{{a}}-{{b}})=0 \iff x(x{{eval:a-b;+}})=0$.',
              r'$x=0$ ou $x={{eval:b-a}}$ : $S=' + c(r'\{ 0 ; {{eval:b-a}} \}') + '$.'], H_P1,
             [('a', '1..9'), ('b', '2..12')], ['b != a'])
S_P1 = [spec('v0 : juste', 0, r'\{0;7\}', 'correct', {'k': 7}),
        spec('v0 : juste, autre ordre', 0, r'\{7;0\}', 'correct', {'k': 7}),
        spec('v0 : division par x', 0, r'\{7\}', 'incorrect', {'k': 7}, M_P1_PERDU),
        spec('v0 : signe', 0, r'\{0;-7\}', 'incorrect', {'k': 7},
             M_P1_SIGNE.replace('k', '7')),
        spec('v0 : solution perdue et signe', 0, r'\{-7\}', 'incorrect', {'k': 7}, M_P1_SIGNE_PERDU),
        spec('v1 : juste', 1, r'\{0;6\}', 'correct', {'a': 3, 'b': 9}),
        spec('v1 : division par x', 1, r'\{6\}', 'incorrect', {'a': 3, 'b': 9}, M_P1_PERDU),
        spec('v1 : membre de droite oublié', 1, r'\{0;-3\}', 'incorrect', {'a': 3, 'b': 9}, M_P1_BX),
        spec('v1 : signe', 1, r'\{0;-6\}', 'incorrect', {'a': 3, 'b': 9}, M_P1_SIGNE1),
        spec('v1 : juste, solution négative', 1, r'\{0;-4\}', 'correct', {'a': 9, 'b': 5})]
ajouter('P1-probleme-nombres-produit-nul', modele(
    'Problème : trouver des nombres par un produit nul', N_PN, '3-015', 2, [V_P1_0, V_P1_1], S_P1,
    'Mettre en équation un problème de nombres (x² = kx ; x(x + a) = bx), factoriser, produit nul ;'
    ' erreurs : 0 perdu en divisant par x, signe, membre de droite oublié', delay=90))


# =============================================================================================
# B. Analyse et synthèse (3-017)
# =============================================================================================

ajouter('C3-cours-carte-analyse-synthese', modele(
    'Cours : raisonner par analyse-synthèse', N_EQ, '3-017', 1,
    [carte_v('Qu\'est-ce que raisonner par **analyse-synthèse** pour résoudre une équation ?',
             [r'**Analyse** : on suppose que $x$ est solution, et on en déduit les valeurs'
              r' possibles de $x$.',
              r'**Synthèse** : on vérifie que chaque valeur trouvée est bien solution, et qu\'elle'
              r' convient au problème (une longueur est positive, un nombre de personnes est entier).',
              r'Vérifier qu\'un nombre est solution : on remplace $x$ par ce nombre dans **chaque'
              r' membre**, et on compare les deux résultats.',
              r'Exemple : un côté mesure $x+3$ et l\'on trouve $(x+3)(4-x)=0$. Analyse : $x=-3$ ou'
              r' $x=4$. Synthèse : $x=-3$ donne un côté nul, il ne convient pas ; la réponse est'
              r' $x=4$.'],
             'Trouver les valeurs possibles, puis les vérifier une à une.')],
    [], 'Carte de cours : analyse (valeurs possibles), synthèse (vérifier chacune et qu\'elle'
    ' convient), vérifier = remplacer dans chaque membre, exemple d\'une solution écartée',
    cours=True, carte=True))

H_C4 = ('Analyse : chercher les valeurs possibles. Synthèse : vérifier que chacune est solution et'
        ' convient au problème.')
ajouter('C4-cours-vrai-faux-analyse-synthese', modele(
    'Cours : analyse-synthèse, vrai ou faux', N_EQ, '3-017', 1,
    [vrai_faux('Une valeur trouvée pendant l\'analyse est toujours une solution du problème.', False,
               [r'L\'analyse donne seulement les valeurs **possibles**.',
                r'Il faut ensuite vérifier chacune (synthèse) : une longueur négative, par exemple,'
                r' ne convient pas.'], H_C4),
     vrai_faux(r'Pour vérifier que $2$ est solution d\'une équation, on remplace $x$ par $2$ dans'
               r' les deux membres.', True,
               [r'On calcule le membre de gauche et le membre de droite pour $x=2$.',
                r'On compare ensuite les deux résultats.'], H_C4),
     vrai_faux(r'Si les deux membres d\'une équation ont la même valeur pour $x=2$, alors $2$ est'
               r' solution de cette équation.', True,
               [r'C\'est la définition d\'une solution : un nombre qui rend l\'égalité vraie.',
                r'Les deux membres égaux pour $x=2$ : l\'égalité est vraie, $2$ est solution.'],
               H_C4)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    'Vrai ou faux : valeur de l\'analyse toujours solution (faux) ; vérifier = remplacer dans les deux'
    ' membres (vrai) ; membres égaux ⇒ solution (vrai)', cours=True))

H_M2 = ('Analyse : on trouve les valeurs possibles. Synthèse : on vérifie qu\'elles conviennent au'
        ' problème.')
ajouter('M2-methode-probleme-analyse-synthese', modele(
    'Méthode : résoudre un problème par analyse-synthèse', N_EQ, '3-017', 1,
    [ranger('Range dans l\'ordre les étapes de la résolution d\'un problème par une équation.',
            ['Choisir l\'inconnue $x$',
             'Traduire l\'énoncé par une équation',
             'Résoudre l\'équation : valeurs possibles de $x$ (analyse)',
             'Vérifier que chaque valeur convient au problème (synthèse)',
             'Conclure par une phrase'],
            [r'On nomme d\'abord ce que l\'on cherche, puis on écrit l\'équation.',
             r'La résolution donne des valeurs **possibles** (analyse) ; on vérifie ensuite qu\'elles'
             r' conviennent (synthèse), avant de conclure.'], H_M2),
     choix(r'On cherche la longueur $x$ d\'un côté, en cm. L\'équation du problème a pour solutions'
           r' $4$ et $-3$. Que conclure ?',
           r'Le côté mesure $4$ cm : $-3$ ne convient pas, car une longueur est positive',
           [r'Le côté mesure $4$ cm ou $-3$ cm', r'Le côté mesure $-3$ cm, la plus petite valeur',
            r'Le problème n\'a pas de solution, puisqu\'il y en a deux'],
           [r'La synthèse vérifie que chaque valeur convient au problème.',
            r'Une longueur ne peut pas être négative : on écarte $-3$ et l\'on garde $4$.'], H_M2)],
    specs_choix(1, 'garder 4', ['les deux', '−3', 'aucune']),
    'Ranger les étapes (inconnue, équation, analyse, synthèse, conclusion) ; choisir la conclusion'
    ' quand une valeur ne convient pas (longueur négative)'))

H_A1 = ('Remplace $x$ par le nombre, entre parenthèses, dans chaque membre ; calcule en respectant les'
        ' priorités, puis compare.')
M_A1_SIGNE = 'Le nombre est négatif : remplace $x$ par ce nombre entre parenthèses, avec son signe.'
M_A1_CONST = 'Le terme sans $x$ se recopie avec son signe.'
M_A1_PRIO = 'Priorités : on multiplie d\'abord, on ajoute ensuite.'
M_A1_CARRE = 'Le carré d\'un nombre négatif est positif : $(-3)^2 = 9$, pas $-9$.'
M_A1_BX = 'Attention au signe : moins par moins donne plus.'
M_A1_DOUBLE = 'Le carré n\'est pas le double : $x^2 = x \\times x$.'
M_A1_D_SIGNE = 'Attention au signe : retrancher un nombre négatif revient à ajouter son opposé.'
M_A1_D_ORDRE = 'Tu as inversé les deux termes : c\'est le nombre moins $x$.'
M_A1_D_TOUT = 'Le terme sans $x$ se recopie avec son signe.'
ENONCE_A1_0 = (r'On veut savoir si ${{t}}$ est solution de l\'équation'
               r' $${{a}}x{{eval:b;+}}={{c}}x{{eval:d;+}}$$' + '\n\n'
               r'Valeur du membre de gauche pour $x={{t}}$ : $?$' + '\n\n'
               r'Valeur du membre de droite pour $x={{t}}$ : $?$' + '\n\n'
               r'${{t}}$ est-il solution de l\'équation ?' + OUI_NON)
V_A1_0 = var(ENONCE_A1_0,
             [case('{{eval:a*t+b}}', [erreur('{{eval:-a*t+b}}', M_A1_SIGNE, 'Signe de x'),
                                      erreur('{{eval:a*t-b}}', M_A1_CONST, 'Signe de la constante'),
                                      erreur('{{eval:(a+b)*t}}', M_A1_PRIO, 'Priorité')]),
              case('{{eval:c*t+d}}', [erreur('{{eval:-c*t+d}}', M_A1_SIGNE, 'Signe de x'),
                                      erreur('{{eval:c*t-d}}', M_A1_CONST, 'Signe de la constante'),
                                      erreur('{{eval:(c+d)*t}}', M_A1_PRIO, 'Priorité')]),
              {'expectedAnswer': '{{if:w==0|0|1}}'}],
             [r'Membre de gauche : ${{a}}\times ({{t}}){{eval:b;+}}=' + c('{{eval:a*t+b}}') + '$.',
              r'Membre de droite : ${{c}}\times ({{t}}){{eval:d;+}}=' + c('{{eval:c*t+d}}') + '$.',
              r'{{if:w==0|Les deux membres sont égaux : ${{t}}$ **est** solution.|Les deux membres'
              r' sont différents : ${{t}}$ **n\'est pas** solution.}}'], H_A1,
             [('a', '2..6'), ('c', '2..6'), ('b', '1..9;±'), ('r', '-4..4'), ('w', '0|1'),
              ('m', '1..3;±'), ('t', 'eval:r+w*m'), ('d', 'eval:(a-c)*r+b')],
             ['a != c', 't != 0', 't != 1', 'd != 0'])
ENONCE_A1_1 = (r'On veut savoir si ${{t}}$ est solution de l\'équation $$x^2-{{b}}x={{c}}-x$$' + '\n\n'
               r'Valeur du membre de gauche pour $x={{t}}$ : $?$' + '\n\n'
               r'Valeur du membre de droite pour $x={{t}}$ : $?$' + '\n\n'
               r'${{t}}$ est-il solution de l\'équation ?' + OUI_NON)
V_A1_1 = var(ENONCE_A1_1,
             [case('{{eval:t*t-b*t}}', [erreur('{{eval:-t*t-b*t}}', M_A1_CARRE, 'Carré négatif'),
                                        erreur('{{eval:t*t+b*t}}', M_A1_BX, 'Signe de −bx'),
                                        erreur('{{eval:2*t-b*t}}', M_A1_DOUBLE, 'Carré pris pour le double')]),
              case('{{eval:c-t}}', [erreur('{{eval:c+t}}', M_A1_D_SIGNE, 'Signe de −x'),
                                    erreur('{{eval:t-c}}', M_A1_D_ORDRE, 'Termes inversés'),
                                    erreur('{{eval:-c-t}}', M_A1_D_TOUT, 'Signe de la constante')]),
              {'expectedAnswer': '{{if:w==0|0|1}}'}],
             [r'Membre de gauche : $({{t}})^2-{{b}}\times ({{t}})={{eval:t*t}}{{eval:-b*t;+}}='
              + c('{{eval:t*t-b*t}}') + '$.',
              r'Membre de droite : ${{c}}-({{t}})=' + c('{{eval:c-t}}') + '$.',
              r'{{if:w==0|Les deux membres sont égaux : ${{t}}$ **est** solution.|Les deux membres'
              r' sont différents : ${{t}}$ **n\'est pas** solution.}}'], H_A1,
             [('t', '-5..-1'), ('b', '2..6'), ('w', '0|1'), ('m', '1..4;±'),
              ('c', 'eval:t*t-b*t+t+w*m')],
             ['c != t', 'c != 0'])
S_A1 = [spec('v0 : juste, solution', 0, ['-1', '-1', '0'], 'correct',
             {'a': 3, 'c': 5, 'b': 5, 'r': -2, 'w': 0, 'm': 1, 't': -2, 'd': 9}),
        spec('v0 : juste, pas solution', 0, ['2', '4', '1'], 'correct',
             {'a': 3, 'c': 5, 'b': 5, 'r': -2, 'w': 1, 'm': 1, 't': -1, 'd': 9}),
        spec('v0 : oui au lieu de non', 0, ['2', '4', '0'], 'incorrect',
             {'a': 3, 'c': 5, 'b': 5, 'r': -2, 'w': 1, 'm': 1, 't': -1, 'd': 9})]
for (lab, g, msg) in [('signe de x', '11', M_A1_SIGNE), ('signe de la constante', '-11', M_A1_CONST),
                      ('priorité', '-16', M_A1_PRIO)]:
    S_A1.append(spec('v0 gauche : ' + lab, 0, [g, '-1', '0'], 'incorrect',
                     {'a': 3, 'c': 5, 'b': 5, 'r': -2, 'w': 0, 'm': 1, 't': -2, 'd': 9}, msg))
for (lab, g, msg) in [('signe de x', '19', M_A1_SIGNE), ('signe de la constante', '-19', M_A1_CONST),
                      ('priorité', '-28', M_A1_PRIO)]:
    S_A1.append(spec('v0 droite : ' + lab, 0, ['-1', g, '0'], 'incorrect',
                     {'a': 3, 'c': 5, 'b': 5, 'r': -2, 'w': 0, 'm': 1, 't': -2, 'd': 9}, msg))
# v1 : t = -3, b = 4, w = 0 → c = 9 + 12 - 3 = 18 ; gauche 21, droite 21
V1 = {'t': -3, 'b': 4, 'w': 0, 'm': 1, 'c': 18}
S_A1 += [spec('v1 : juste, solution', 1, ['21', '21', '0'], 'correct', V1),
         spec('v1 gauche : carré négatif', 1, ['3', '21', '0'], 'incorrect', V1, M_A1_CARRE),
         spec('v1 gauche : signe de −bx', 1, ['-3', '21', '0'], 'incorrect', V1, M_A1_BX),
         spec('v1 gauche : double', 1, ['6', '21', '0'], 'incorrect', V1, M_A1_DOUBLE),
         spec('v1 droite : signe de −x', 1, ['21', '15', '0'], 'incorrect', V1, M_A1_D_SIGNE),
         spec('v1 droite : termes inversés', 1, ['21', '-21', '0'], 'incorrect', V1, M_A1_D_ORDRE),
         spec('v1 droite : signe de la constante', 1, ['21', '-15', '0'], 'incorrect', V1,
              M_A1_D_TOUT)]
ajouter('A1-tester-si-un-nombre-est-solution', modele(
    'Tester si un nombre est solution d\'une équation', N_EQ, '3-017', 2, [V_A1_0, V_A1_1], S_A1,
    'Calculer chaque membre pour une valeur de x (négative souvent), puis dire si elle est solution :'
    ' ax + b = cx + d ; x² − bx = c − x', delay=90))

H_P2 = ('Écris l\'égalité des aires, passe tout dans un membre et factorise par le facteur commun.'
        ' Vérifie ensuite que chaque valeur donne des longueurs positives.')
M_P2_SYNTH = ('Synthèse oubliée : pour cette valeur, un côté mesure $0$ ou moins. Une longueur est'
              ' positive.')
M_P2_SIGNE = 'Erreur de signe en retranchant le second produit : $-(2x - b) = -2x + b$.'
M_P2_SEUL = 'Cette valeur donne un côté nul : elle ne convient pas. Cherche l\'autre facteur.'
M_P2_DEMI = 'Tu as oublié de diviser par le coefficient de $x$.'
V_P2_0 = var(r'Un carré a pour côté $x+{{a}}$ (en cm). Un rectangle a pour côtés $x+{{a}}$ et'
             r' $2x-{{b}}$ (en cm).' + '\n\n'
             r'Pour quelles valeurs de $x$ ces deux figures existent-elles et ont-elles la même aire ?'
             + '\n\n$S=?$',
             [case(r'\{ {{eval:a+b}} \}',
                   [erreur(r'\{ {{eval:-a}} ; {{eval:a+b}} \}', M_P2_SYNTH, 'Synthèse oubliée'),
                    erreur(r'\{ {{eval:a-b}} \}', M_P2_SIGNE, 'Signe'),
                    erreur(r'\{ {{eval:-a}} \}', M_P2_SEUL, 'Valeur à écarter')], ensemble=True)],
             [r'Analyse : $(x+{{a}})^2=(x+{{a}})(2x-{{b}}) \iff (x+{{a}})\big[(x+{{a}})-(2x-{{b}})\big]=0'
              r' \iff (x+{{a}})({{eval:a+b}}-x)=0$.',
              r'Donc $x=-{{a}}$ ou $x={{eval:a+b}}$.',
              r'Synthèse : pour $x=-{{a}}$, le côté $x+{{a}}$ vaut $0$ : le carré n\'existe pas.'
              r' Pour $x={{eval:a+b}}$, les côtés mesurent ${{eval:2*a+b}}$ cm et'
              r' ${{eval:2*a+b}}$ cm : ils conviennent.',
              r'$S=' + c(r'\{ {{eval:a+b}} \}') + '$.'], H_P2,
             [('a', '1..6'), ('b', '1..7')])
V_P2_1 = var(r'Un carré a pour côté $x+{{a}}$ (en cm). Un rectangle a pour côtés $x+{{a}}$ et'
             r' $3x-{{b}}$ (en cm).' + '\n\n'
             r'Pour quelles valeurs de $x$ ces deux figures existent-elles et ont-elles la même aire ?'
             + '\n\n$S=?$',
             [case(r'\{ {{eval:(a+b)/2}} \}',
                   [erreur(r'\{ {{eval:-a}} ; {{eval:(a+b)/2}} \}', M_P2_SYNTH, 'Synthèse oubliée'),
                    erreur(r'\{ {{eval:(a-b)/2}} \}',
                           'Erreur de signe en retranchant le second produit : $-(3x - b) = -3x + b$.',
                           'Signe'),
                    erreur(r'\{ {{eval:a+b}} \}', M_P2_DEMI, 'Division oubliée')], ensemble=True)],
             [r'Analyse : $(x+{{a}})^2=(x+{{a}})(3x-{{b}}) \iff (x+{{a}})\big[(x+{{a}})-(3x-{{b}})\big]=0'
              r' \iff (x+{{a}})({{eval:a+b}}-2x)=0$.',
              r'Donc $x=-{{a}}$ ou $x=\dfrac{ {{eval:a+b}} }{2}={{eval:(a+b)/2}}$.',
              r'Synthèse : pour $x=-{{a}}$, le côté $x+{{a}}$ vaut $0$ : le carré n\'existe pas.'
              r' Pour $x={{eval:(a+b)/2}}$, les côtés mesurent ${{eval:(3*a+b)/2}}$ cm : ils'
              r' conviennent.',
              r'$S=' + c(r'\{ {{eval:(a+b)/2}} \}') + '$.'], H_P2,
             [('a', '1..7'), ('b', '1..9')], ['mod(a+b, 2) == 0'])
P20 = {'a': 3, 'b': 2}
P21 = {'a': 5, 'b': 3}
S_P2 = [spec('v0 : juste', 0, r'\{5\}', 'correct', P20),
        spec('v0 : synthèse oubliée', 0, r'\{-3;5\}', 'incorrect', P20, M_P2_SYNTH),
        spec('v0 : signe', 0, r'\{1\}', 'incorrect', P20, M_P2_SIGNE),
        spec('v0 : valeur à écarter', 0, r'\{-3\}', 'incorrect', P20, M_P2_SEUL),
        spec('v1 : juste', 1, r'\{4\}', 'correct', P21),
        spec('v1 : synthèse oubliée', 1, r'\{-5;4\}', 'incorrect', P21, M_P2_SYNTH),
        spec('v1 : signe', 1, r'\{1\}', 'incorrect', P21,
             'Erreur de signe en retranchant le second produit : $-(3x - b) = -3x + b$.'),
        spec('v1 : division oubliée', 1, r'\{8\}', 'incorrect', P21, M_P2_DEMI)]
ajouter('P2-probleme-carre-rectangle-solution-a-ecarter', modele(
    'Carré et rectangle de même aire : une solution à écarter', N_EQ, '3-017', 3,
    [V_P2_0, V_P2_1], S_P2,
    'Égalité d\'aires (x + a)² = (x + a)(2x − b) (ou 3x − b) : factoriser, produit nul, puis écarter'
    ' x = −a (côté nul) ; erreurs : synthèse oubliée, signe, division oubliée', delay=150))


# =============================================================================================
# C. Inéquations par le calcul (3-014)
# =============================================================================================

ajouter('C5-cours-carte-inequation', modele(
    'Cours : l\'inéquation ax ⩾ b', N_INEQ, '3-014', 1,
    [carte_v(r'Comment résoudre une inéquation comme $3x\geqslant 12$ ou $-2x<6$ ?',
             [r'Une **solution** est un nombre qui rend l\'inégalité vraie. En général, une'
              r' inéquation a une **infinité** de solutions.',
              r'On divise les deux membres par le coefficient de $x$ : par un nombre **positif**, le'
              r' sens de l\'inégalité **ne change pas** ; par un nombre **négatif**, il **change**.',
              r'$3x\geqslant 12 \iff x\geqslant 4$. $\quad -2x<6 \iff x>-3$.',
              r'Sur une droite graduée : la borne est **comprise** avec $\geqslant$ ou $\leqslant$'
              r' (crochet tourné vers les solutions), **exclue** avec $>$ ou $<$ (crochet tourné vers'
              r' l\'extérieur).'],
             'Diviser par un nombre négatif change le sens de l\'inégalité.')],
    [], 'Carte de cours : solution d\'une inéquation, infinité de solutions, diviser par un positif'
    ' (sens gardé) ou un négatif (sens changé), crochets sur la droite graduée',
    cours=True, carte=True))

H_C6 = ('Une solution rend l\'inégalité vraie. Diviser par un nombre négatif change le sens de'
        ' l\'inégalité.')
ajouter('C6-cours-vrai-faux-inequation', modele(
    'Cours : inéquation ax ⩾ b, vrai ou faux', N_INEQ, '3-014', 1,
    [vrai_faux(r'$5$ est une solution de l\'inéquation $3x\geqslant 12$.', True,
               [r'Pour $x=5$ : $3\times 5=15$ et $15\geqslant 12$ est vrai.',
                r'$5$ est donc solution (comme tout nombre supérieur ou égal à $4$).'], H_C6),
     vrai_faux(r'L\'inéquation $-2x<6$ équivaut à $x<-3$.', False,
               [r'On divise par $-2$, un nombre **négatif** : le sens de l\'inégalité change.',
                r'$-2x<6 \iff x>-3$.'], H_C6),
     vrai_faux(r'Les inéquations $4x>8$ et $x>2$ ont les mêmes solutions.', True,
               [r'On divise les deux membres de $4x>8$ par $4$, nombre positif : le sens reste.',
                r'$4x>8 \iff x>2$.'], H_C6),
     vrai_faux(r'$4$ est une solution de l\'inéquation $3x>12$.', False,
               [r'Pour $x=4$ : $3\times 4=12$, et $12>12$ est faux (inégalité stricte).',
                r'$4$ n\'est pas solution ; les solutions sont les nombres $x>4$.'], H_C6)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : 5 solution de 3x ⩾ 12 (vrai) ; −2x < 6 ⇔ x < −3 (faux) ; 4x > 8 ⇔ x > 2 (vrai) ;'
    ' 4 solution de 3x > 12 (faux)', cours=True))

H_M3 = ('Regarde le signe du nombre par lequel tu divises : c\'est lui seul qui décide du sens de'
        ' l\'inégalité.')
ajouter('M3-methode-inequation-calcul-et-sens', modele(
    'Méthode : inéquation ax ⩾ b, quel calcul et quel sens ?', N_INEQ, '3-014', 1,
    [choix(r'Pour résoudre l\'inéquation $-4x\geqslant 20$, que faut-il faire ?',
           r'Diviser les deux membres par $-4$ et changer le sens de l\'inégalité',
           [r'Diviser les deux membres par $-4$ sans changer le sens',
            r'Ajouter $4$ aux deux membres',
            r'Diviser par $4$ et changer le sens, car $20$ est positif'],
           [r'Le coefficient de $x$ est $-4$ : on divise par $-4$.',
            r'$-4$ est **négatif** : le sens change. $-4x\geqslant 20 \iff x\leqslant -5$.'], H_M3),
     choix(r'Pour résoudre l\'inéquation $3x<-12$, que faut-il faire ?',
           r'Diviser les deux membres par $3$, sans changer le sens',
           [r'Diviser par $3$ et changer le sens, car $-12$ est négatif',
            r'Retrancher $3$ aux deux membres',
            r'Diviser par $-12$'],
           [r'On divise par $3$, le coefficient de $x$, qui est **positif** : le sens ne change pas.',
            r'Le signe de $-12$ ne compte pas : $3x<-12 \iff x<-4$.'], H_M3),
     choix(r'Les solutions d\'une inéquation sont les nombres $x\geqslant 4$. Comment les'
           r' représenter sur une droite graduée ?',
           r'Un crochet en $4$ tourné vers la droite : $4$ compris, et tous les nombres plus grands',
           [r'Un crochet en $4$ tourné vers la gauche : $4$ exclu, et tous les nombres plus grands',
            r'Tous les nombres plus petits que $4$, $4$ compris',
            r'Seulement le point $4$'],
           [r'$x\geqslant 4$ : $4$ est solution (« ou égal »), donc compris : le crochet est tourné'
            r' vers les solutions.',
            r'Les solutions sont à droite de $4$ : l\'intervalle $[4\,;+\infty[$.'], H_M3)],
    specs_choix(0, 'diviser par −4, sens changé', ['sens gardé', 'ajouter 4', 'diviser par 4'])
    + specs_choix(1, 'diviser par 3, sens gardé', ['sens changé', 'retrancher 3', 'diviser par −12'])
    + specs_choix(2, 'crochet vers la droite', ['4 exclu', 'vers la gauche', 'le point 4']),
    'Choisir sans calculer : diviser par un négatif change le sens ; le signe du second membre ne'
    ' compte pas ; crochet de x ⩾ 4 sur la droite graduée'))

H_P3 = ('Écris une inéquation avec le nombre cherché $x$, résous-la, puis cherche le nombre **entier**'
        ' qui répond à la question.')
M_P3_HAUT = 'Avec ce nombre, on dépasse la limite : prends le plus grand entier qui la respecte.'
M_P3_BAS = 'Avec ce nombre, on n\'atteint pas encore le montant : prends le plus petit entier qui suffit.'
M_P3_DEC = 'La réponse est un nombre entier : arrondis dans le sens qu\'impose la question.'
M_P3_DIFF = 'Tu as soustrait : le prix est payé une fois par place, il faut diviser.'
M_P3_DIFF2 = 'Tu as soustrait : la masse de chaque personne compte, il faut diviser.'
M_P3_DIFF3 = 'Tu as soustrait : on économise la somme chaque semaine, il faut diviser.'
DEC = 'round(10*{q})/10;d'
V_P3_0 = var(r'Une place de cinéma coûte ${{p}}$ €. Avec ${{B}}$ €, combien de places peut-on acheter'
             r' au plus ?' + '\n\n$?$ places',
             [case('{{eval:floor(B/p)}}',
                   [erreur('{{eval:floor(B/p)+1}}', M_P3_HAUT, 'Arrondi au-dessus'),
                    erreur('{{eval:' + DEC.format(q='B/p') + '}}', M_P3_DEC, 'Quotient décimal'),
                    erreur('{{eval:B-p}}', M_P3_DIFF, 'Différence')])],
             [r'On note $x$ le nombre de places : ${{p}}x\leqslant {{B}}$.',
              r'$x\leqslant \dfrac{ {{B}} }{ {{p}} }\approx {{eval:' + DEC.format(q='B/p') + '}}$.',
              r'$x$ est un nombre entier : on peut acheter au plus $' + c('{{eval:floor(B/p)}}')
              + '$ places.'], H_P3,
             [('p', '6..12'), ('B', '30..100'), ('r', 'eval:mod(B,p)')],
             ['20*r > p', '20*r < 19*p'])
V_P3_1 = var(r'Un ascenseur peut transporter ${{C}}$ kg au plus. Chaque personne pèse ${{m}}$ kg en'
             r' moyenne. Combien de personnes peut-il transporter au plus ?' + '\n\n$?$ personnes',
             [case('{{eval:floor(C/m)}}',
                   [erreur('{{eval:floor(C/m)+1}}', M_P3_HAUT, 'Arrondi au-dessus'),
                    erreur('{{eval:' + DEC.format(q='C/m') + '}}', M_P3_DEC, 'Quotient décimal'),
                    erreur('{{eval:C-m}}', M_P3_DIFF2, 'Différence')])],
             [r'On note $x$ le nombre de personnes : ${{m}}x\leqslant {{C}}$.',
              r'$x\leqslant \dfrac{ {{C}} }{ {{m}} }\approx {{eval:' + DEC.format(q='C/m') + '}}$.',
              r'$x$ est un nombre entier : au plus $' + c('{{eval:floor(C/m)}}') + '$ personnes.'],
             H_P3,
             [('j', '10..18'), ('C', 'eval:50*j'), ('m', '65|72|78|85|95'), ('r', 'eval:mod(C,m)')],
             ['20*r > m', '20*r < 19*m'])
V_P3_2 = var(r'Léo économise ${{m}}$ € par semaine. Il veut s\'acheter un vélo à ${{S}}$ €. Combien de'
             r' semaines lui faut-il au moins ?' + '\n\n$?$ semaines',
             [case('{{eval:ceil(S/m)}}',
                   [erreur('{{eval:floor(S/m)}}', M_P3_BAS, 'Arrondi au-dessous'),
                    erreur('{{eval:' + DEC.format(q='S/m') + '}}', M_P3_DEC, 'Quotient décimal'),
                    erreur('{{eval:S-m}}', M_P3_DIFF3, 'Différence')])],
             [r'On note $x$ le nombre de semaines : ${{m}}x\geqslant {{S}}$.',
              r'$x\geqslant \dfrac{ {{S}} }{ {{m}} }\approx {{eval:' + DEC.format(q='S/m') + '}}$.',
              r'$x$ est un nombre entier : il faut au moins $' + c('{{eval:ceil(S/m)}}')
              + '$ semaines.'], H_P3,
             [('m', '6..15'), ('S', '80..250'), ('r', 'eval:mod(S,m)')],
             ['20*r > m', '20*r < 19*m'])
P30 = {'p': 7, 'B': 60, 'r': 4}
P31 = {'j': 13, 'C': 650, 'm': 78, 'r': 26}
P32 = {'m': 12, 'S': 150, 'r': 6}
S_P3 = [spec('v0 : juste', 0, '8', 'correct', P30),
        spec('v0 : arrondi au-dessus', 0, '9', 'incorrect', P30, M_P3_HAUT),
        spec('v0 : quotient décimal', 0, '8{,}6', 'incorrect', P30, M_P3_DEC),
        spec('v0 : différence', 0, '53', 'incorrect', P30, M_P3_DIFF),
        spec('v1 : juste', 1, '8', 'correct', P31),
        spec('v1 : arrondi au-dessus', 1, '9', 'incorrect', P31, M_P3_HAUT),
        spec('v1 : quotient décimal', 1, '8{,}3', 'incorrect', P31, M_P3_DEC),
        spec('v1 : différence', 1, '572', 'incorrect', P31, M_P3_DIFF2),
        spec('v2 : juste', 2, '13', 'correct', P32),
        spec('v2 : arrondi au-dessous', 2, '12', 'incorrect', P32, M_P3_BAS),
        spec('v2 : quotient décimal', 2, '12{,}5', 'incorrect', P32, M_P3_DEC),
        spec('v2 : différence', 2, '138', 'incorrect', P32, M_P3_DIFF3)]
ajouter('P3-probleme-mettre-en-inequation', modele(
    'Problème : mettre en inéquation', N_INEQ, '3-014', 2, [V_P3_0, V_P3_1, V_P3_2], S_P3,
    'Mettre en inéquation px ⩽ B (au plus : arrondi inférieur) ou mx ⩾ S (au moins : arrondi'
    ' supérieur), réponse entière ; erreurs : arrondi dans l\'autre sens, quotient décimal, différence',
    delay=90))


# =============================================================================================
# D. Inéquations graphiquement (3-057)
# =============================================================================================

def courbe(a, b, desc):
    return ('\n\n```courbe\nx: -5 ; 5\ny: -9 ; 9\ngrille: 1 ; 1\n'
            f'f(x) = ({a})*x   bleu   nom=\\mathcal{{D}}\n'
            f'g(x) = {b}   rouge   pointillé   nom=\\mathcal{{H}}\n'
            f'taille: moyenne\ndescription: {desc}\n```\n\n')


H_M4 = ('Les solutions sont des **abscisses** : celles des points de la droite $\\mathcal{D}$ placés du'
        ' bon côté de l\'horizontale $\\mathcal{H}$.')
ajouter('M4-methode-inequation-graphiquement', modele(
    'Méthode : résoudre ax ⩾ b graphiquement', N_INEQ, '3-057', 1,
    [choix(r'On a tracé la droite $\mathcal{D}$ d\'équation $y=2x$ et l\'horizontale $\mathcal{H}$'
           r' d\'équation $y=4$.' + courbe(2, 4, 'Droite D d\'équation y = 2x et droite horizontale'
                                           ' H d\'équation y = 4.')
           + r'Pour résoudre l\'inéquation $2x\geqslant 4$, que faut-il lire ?',
           r'Les abscisses des points de $\mathcal{D}$ situés sur $\mathcal{H}$ ou au-dessus',
           [r'Les abscisses des points de $\mathcal{D}$ situés au-dessous de $\mathcal{H}$',
            r'Les ordonnées des points de $\mathcal{D}$ situés au-dessus de $\mathcal{H}$',
            r'L\'abscisse du seul point d\'intersection de $\mathcal{D}$ et $\mathcal{H}$'],
           [r'$2x$ est l\'ordonnée du point de $\mathcal{D}$ d\'abscisse $x$ : $2x\geqslant 4$ veut'
            r' dire que ce point est sur $\mathcal{H}$ ou au-dessus.',
            r'On lit les abscisses de ces points : ici $x\geqslant 2$. Le point d\'intersection ne'
            r' donne que la borne.'], H_M4),
     choix(r'On a tracé la droite $\mathcal{D}$ d\'équation $y=-2x$ et l\'horizontale $\mathcal{H}$'
           r' d\'équation $y=4$.' + courbe(-2, 4, 'Droite D d\'équation y = -2x et droite'
                                            ' horizontale H d\'équation y = 4.')
           + r'Pour résoudre l\'inéquation $-2x<4$, que faut-il lire ?',
           r'Les abscisses des points de $\mathcal{D}$ situés strictement au-dessous de $\mathcal{H}$',
           [r'Les abscisses des points de $\mathcal{D}$ situés au-dessus de $\mathcal{H}$',
            r'Les ordonnées des points de $\mathcal{D}$ situés au-dessous de $\mathcal{H}$',
            r'L\'abscisse du seul point d\'intersection de $\mathcal{D}$ et $\mathcal{H}$'],
           [r'$-2x<4$ veut dire que le point de $\mathcal{D}$ d\'abscisse $x$ est strictement'
            r' au-dessous de $\mathcal{H}$.',
            r'Ces points sont à droite du point d\'intersection : $x>-2$. La droite descend, d\'où'
            r' le sens qui change.'], H_M4)],
    specs_choix(0, 'au-dessus ou sur H', ['au-dessous', 'ordonnées', 'intersection seule'])
    + specs_choix(1, 'strictement au-dessous', ['au-dessus', 'ordonnées', 'intersection seule']),
    'Choisir ce qu\'il faut lire sur le graphique, sans le lire : abscisses des points de D du bon'
    ' côté de H (pièges : l\'autre côté, les ordonnées, le seul point d\'intersection)'))

# Specs des étapes à ranger, une fois l'ordre affiché relevé
for nom, m in MODELES:
    cle = nom.split('-')[0]
    if cle in ORDRES:
        for vi, ordre in enumerate(ORDRES[cle]):
            if ordre is not None:
                m['testSpecs'] += specs_ranger(vi, ordre)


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
