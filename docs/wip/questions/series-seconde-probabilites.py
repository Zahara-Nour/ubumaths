"""Écrit les 7 modèles neufs du chantier series-seconde-probabilites (2de, « Ne pas se laisser piéger
par un test : les probabilités conditionnelles ») dans scripts/questions/2-series-probabilites/.

Phase 0 : docs/archive/wip/series-seconde-probabilites-progress.md, section « Lot des modèles : phase 0 »
(C1, C2, C3, C4, C5, M1, P1) ; contenu : la composition validée,
docs/wip/questions/series-seconde-probabilites-composition.py (champ `ecrire` de chaque série).

Formes : cartes `courseCard` ; vrai/faux `melanger: non` ; choix simple, bonne proposition en premier ;
étapes à ranger (`signe: aucun`), places des specs relevées par scripts/questions/ranger-attendus.ts.
Intention : `course` (C1 à C5), `method` (M1), aucune pour P1 ; jamais `courseQuestion`.
P1 : trois erreurs prévues par case, parcourues sur tous les tirages (`p1_collisions`) : aucune ne
vaut la réponse, deux erreurs d'une case jamais égales ; le script s'arrête sinon. Part au dixième :
`round(1000*vp/np)/10`, comme le juge (positifs : demi vers le haut). Aucune variable `e` ni `i`.

Usage : python3 docs/wip/questions/series-seconde-probabilites.py scripts/questions/2-series-probabilites
"""
import json
import math
import os
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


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
           intent=None, shared=None):
    opts = {}
    if intent:
        opts['intent'] = intent
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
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


def croise(lignes, colonnes, cases, coin=None, masquer=None, totaux=True):
    """Bloc ```tableau-croise (lignes séparées par de vrais sauts de ligne)."""
    t = '```tableau-croise\nlignes: ' + ' ; '.join(lignes) + '\ncolonnes: ' + ' ; '.join(colonnes)
    for nom, valeurs in zip(lignes, cases):
        t += '\n' + nom + ' = ' + ' ; '.join(str(v) for v in valeurs)
    if coin:
        t += '\ncoin: ' + coin
    if masquer:
        t += '\nmasquer: ' + ' ; '.join(masquer)
    if not totaux:
        t += '\ntotaux: non'
    return t + '\n```'


def arrondi10(num, den):
    """round(1000*num/den)/10 du juge (positifs : demi vers le haut), en écriture JSON."""
    v = math.floor(Fraction(1000 * num, den) + Fraction(1, 2))
    return str(v // 10) if v % 10 == 0 else str(v / 10)


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))




# Places des étapes à ranger dans l'ordre AFFICHÉ, relevées par
# scripts/questions/ranger-attendus.ts (tirage fixe des specs).
ORDRES = json.loads('{"M1-0":["4","0","1","2","3"],"M1-1":["4","0","1","2","3"]}')


def ordre(cle, n):
    return ORDRES.get(cle, [str(k) for k in range(n)])


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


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


N_PS = 'Probabilités > Expériences aléatoires > probabilité simple'
N_FL = 'Statistiques > Échantillonnage > fluctuation'
N_AP = 'Probabilités > Probabilités conditionnelles > arbres pondérés'
N_IC = 'Probabilités > Probabilités conditionnelles > inversion du conditionnement'

# =============================================================================================
# C1 · Calculer une probabilité · Cours (2-497)
# =============================================================================================

H_C1 = ("Rappelle-toi les règles d'un modèle probabiliste : chaque probabilité entre 0 et 1, et la"
        " somme des probabilités des issues égale à 1.")
V_C1, S_C1 = serie_vf([
    (r"Une probabilité peut valoir $1{,}2$.", False,
     [r"Une probabilité est toujours " + PRIM_T('comprise entre 0 et 1') + r" : $1{,}2$ n'en est pas"
      r" une.",
      r"La plus grande valeur possible est $1$, celle d'un évènement certain."]),
    (r"Dans un modèle probabiliste, la somme des probabilités de toutes les issues vaut $1$.", True,
     [r"Une loi de probabilité donne à chaque issue un nombre entre $0$ et $1$, et la "
      + PRIM_T('somme') + r" de ces nombres vaut $1$.",
      r"Exemple : un dé équilibré, six issues de probabilité $\dfrac{1}{6}$ ;"
      r" $6\times\dfrac{1}{6}=1$."]),
    (r"Pour tout évènement $A$, $P(\overline{A})=1-P(A)$.", True,
     [r"$A$ et son contraire $\overline{A}$ se partagent toutes les issues : $P(A)+P(\overline{A})=1$,"
      r" donc " + p(r'P(\overline{A})=1-P(A)') + r".",
      r"Exemple : si $P(A)=0{,}3$, alors $P(\overline{A})=0{,}7$."]),
    (r"On peut démontrer qu'un dé est équilibré en le lançant un grand nombre de fois.", False,
     [r"« Le dé est équilibré » est une " + PRIM_T('hypothèse du modèle') + r" : on la choisit.",
      r"Des lancers donnent des fréquences, proches des probabilités mais pas égales : ils peuvent"
      r" rendre l'hypothèse plausible ou la mettre en doute, jamais la démontrer."]),
    (r"Dans une situation d'équiprobabilité,"
     r" $P(A)=\dfrac{\text{nombre d'issues de } A}{\text{nombre total d'issues}}$.", True,
     [r"Quand toutes les issues ont la même probabilité, chacune vaut"
      r" $\dfrac{1}{\text{nombre total d'issues}}$ : on " + PRIM_T('compte') + r" les issues de $A$.",
      r"Exemple : un dé équilibré, $A$ « obtenir un nombre pair », $P(A)=\dfrac{3}{6}=\dfrac{1}{2}$."]),
], H_C1)

ajouter('C1-cours-le-modele-probabiliste-vrai-ou-faux', modele(
    'Cours : le modèle probabiliste, vrai ou faux', N_PS, '2-497', 1, V_C1, S_C1,
    'Vrai ou faux : une probabilité vaut 1,2 ; somme des probabilités des issues égale à 1 ;'
    ' P(Ā) = 1 − P(A) ; « le dé est équilibré » se démontre par des lancers (non : hypothèse du'
    ' modèle) ; équiprobabilité, issues de A ÷ nombre total d\'issues', intent='course'))

# =============================================================================================
# C2 · Loi des grands nombres · Cours (2-389)
# =============================================================================================

H_C2 = ("Avec un grand nombre de répétitions, la fréquence est proche de la probabilité, sauf"
        " exception : proche ne veut pas dire égale.")
V_C2, S_C2 = serie_vf([
    (r"Quand on répète une expérience un grand nombre de fois, la fréquence observée d'un évènement"
     r" est égale à sa probabilité.", False,
     [r"La fréquence observée est " + PRIM_T('proche') + r" de la probabilité, sauf exception : elle"
      r" n'est pas égale.",
      r"Sur $1\,000$ lancers d'une pièce équilibrée, on obtient par exemple $0{,}512$ et non $0{,}5$."]),
    (r"Une pièce équilibrée vient de tomber $5$ fois de suite sur Pile : au lancer suivant, Face a"
     r" plus de chances de sortir.", False,
     [r"La pièce n'a pas de mémoire : à chaque lancer, Face a toujours la probabilité "
      + p(r'\dfrac{1}{2}') + r".",
      r"La loi des grands nombres parle d'un grand nombre de lancers, pas du lancer suivant."]),
    (r"Sur $10\,000$ lancers d'une pièce équilibrée, la fréquence de Pile peut, exceptionnellement,"
     r" s'écarter nettement de $0{,}5$.", True,
     [r"La loi des grands nombres dit que la fréquence est proche de $0{,}5$ "
      + PRIM_T('sauf exception') + r" : un écart net est très rare, mais possible.",
      r"Plus le nombre de lancers est grand, plus un tel écart est rare."]),
    (r"En lançant une punaise un grand nombre de fois, on peut choisir pour modèle la fréquence"
     r" observée de « pointe en haut » comme probabilité de cet évènement.", True,
     [r"Sans symétrie pour calculer une probabilité, on l'" + PRIM_T('estime') + r" par une fréquence"
      r" observée sur un grand nombre d'essais.",
      r"C'est la loi des grands nombres qui justifie ce choix de modèle."]),
    (r"Un modèle construit à partir des fréquences observées décrit exactement la réalité.", False,
     [r"Un modèle est une " + PRIM_T('approximation') + r" de la situation réelle : on distingue le"
      r" modèle et la réalité.",
      r"Les fréquences changent d'une série d'essais à l'autre ; la probabilité du modèle reste"
      r" fixe."]),
], H_C2)

ajouter('C2-cours-la-loi-des-grands-nombres-vrai-ou-faux', modele(
    'Cours : la loi des grands nombres, vrai ou faux', N_FL, '2-389', 1, V_C2, S_C2,
    'Vrai ou faux : fréquence égale à la probabilité (non : proche, sauf exception) ; après 5 Pile,'
    ' Face plus probable (non) ; écart exceptionnel sur 10 000 lancers (oui) ; modèle d\'une punaise'
    ' par les fréquences (oui) ; le modèle est la réalité (non)', intent='course'))

# =============================================================================================
# C3 · Calculer sur un arbre · Cours, carte (2-398)
# =============================================================================================

ARBRE_C3 = ('```probtree\nA:0.3\n  B:0.8\n  \\overline{B}:0.2\n\\overline{A}:0.7\n  B:0.4\n'
            '  \\overline{B}:0.6\n```')

ajouter('C3-cours-carte-l-arbre-pondere', modele(
    "Cours : l'arbre pondéré", N_AP, '2-398', 1,
    [carte_v(r"Arbre pondéré : que porte une branche du premier niveau, du second niveau ? Comment"
             r" calcule-t-on la probabilité d'un chemin ?",
             [r"Une branche du **premier niveau** porte la probabilité d'un évènement : $P(A)$,"
              r" $P(\overline{A})$.",
              r"Une branche du **second niveau** porte une " + PRIM_T('probabilité conditionnelle')
              + r" : de $A$ vers $B$, $P_A(B)$, la probabilité de $B$ sachant $A$.",
              r"**Règle du nœud** : les branches qui partent d'un même nœud ont pour somme $1$ :"
              r" $P_A(B)+P_A(\overline{B})=1$.",
              r"La probabilité d'un chemin est le " + PRIM_T('produit') + r" des probabilités de ses"
              r" branches : $P(A\cap B)=P(A)\times P_A(B)$.",
              r"Exemple : $P(A)=0{,}3$, $P_A(B)=0{,}8$, $P_{\overline{A}}(B)=0{,}4$.",
              ARBRE_C3,
              r"$P(A\cap B)=0{,}3\times 0{,}8=0{,}24$ ; au nœud $\overline{A}$ : $0{,}4+0{,}6=1$."],
             "Pense à ce qu'on sait déjà quand on arrive au second niveau de l'arbre.")],
    [], "Carte de cours : premier niveau P(A), P(Ā) ; second niveau P_A(B) ; règle du nœud ;"
    " probabilité d'un chemin = produit = P(A ∩ B) ; arbre dessiné en exemple", carte=True,
    intent='course'))

# =============================================================================================
# Faux positifs · Cours : C4 (carte), C5 (choix) (2-400)
# =============================================================================================

TAB_C4 = croise(('Malades', 'Non malades'), ('Test positif', 'Test négatif'),
                [[99, 1], [495, 9405]], coin='État \\ Test')

ajouter('C4-cours-carte-le-vocabulaire-d-un-test-de-depistage', modele(
    "Cours : le vocabulaire d'un test de dépistage", N_IC, '2-400', 1,
    [carte_v(r"Test de dépistage : que sont un faux positif, un faux négatif, la sensibilité, la"
             r" spécificité ?",
             [r"On note $M$ « la personne est malade » et $T$ « le test est positif ».",
              r"Un " + PRIM_T('faux positif') + r" n'est pas malade mais a un test positif :"
              r" $T\cap\overline{M}$. Un **faux négatif** est malade mais a un test négatif :"
              r" $\overline{T}\cap M$.",
              r"La " + PRIM_T('sensibilité') + r" est $P_M(T)$ : la probabilité d'un test positif pour"
              r" un malade. La **spécificité** est $P_{\overline{M}}(\overline{T})$ : la probabilité"
              r" d'un test négatif pour une personne non malade.",
              r"La personne testée positive veut connaître $P_T(M)$, qui n'est pas $P_M(T)$ : on"
              r" " + PRIM_T('inverse le conditionnement') + r".",
              r"Exemple : $10\,000$ personnes, $1\,\%$ de malades, sensibilité $99\,\%$, spécificité"
              r" $95\,\%$.",
              TAB_C4,
              r"$P_T(M)=\dfrac{99}{594}\approx 0{,}17$ : un test positif sur six environ correspond à"
              r" un malade, alors que $P_M(T)=0{,}99$."],
             "Pense à qui est la condition : les malades pour la sensibilité, les non malades pour"
             " la spécificité.")],
    [], "Carte de cours : M, T ; faux positif T ∩ M̄, faux négatif T̄ ∩ M ; sensibilité P_M(T),"
    " spécificité P_M̄(T̄) ; P_T(M) ≠ P_M(T) ; tableau de 10 000 personnes en exemple", carte=True,
    intent='course'))

H_C5 = "Repère la condition, ce qu'on sait déjà : elle se met en indice."
TT = r'\overline{T}'
MM = r'\overline{M}'
V_C5, S_C5 = serie_choix([
    (r"On note $M$ « la personne est malade » et $T$ « le test est positif ». La sensibilité du test"
     r" est :",
     r"$P_M(T)$", [r"$P_T(M)$", r"$P(M\cap T)$", r"$P_{" + MM + r"}(" + TT + r")$"],
     [r"La sensibilité est la probabilité d'un test positif " + PRIM_T('pour un malade') + r" :"
      r" on sait que la personne est malade, $M$ est en indice, " + p('P_M(T)') + r".",
      r"$P_T(M)$ est la probabilité d'être malade quand le test est positif ; $P(M\cap T)$ ne"
      r" suppose rien ; $P_{" + MM + r"}(" + TT + r")$ est la spécificité."],
     ('P_M(T)', ['P_T(M), conditionnement inversé', 'intersection', 'spécificité'])),
    (r"On note $M$ « la personne est malade » et $T$ « le test est positif ». La spécificité du test"
     r" est :",
     r"$P_{" + MM + r"}(" + TT + r")$",
     [r"$P_{" + TT + r"}(" + MM + r")$", r"$P_M(T)$", r"$P(" + MM + r"\cap " + TT + r")$"],
     [r"La spécificité est la probabilité d'un test négatif " + PRIM_T('pour une personne non malade')
      + r" : " + p(r'P_{' + MM + r'}(' + TT + r')') + r".",
      r"$P_{" + TT + r"}(" + MM + r")$ inverse le conditionnement ; $P_M(T)$ est la sensibilité ;"
      r" l'intersection ne suppose rien."],
     ('P_M̄(T̄)', ['conditionnement inversé', 'sensibilité', 'intersection'])),
    (r"On note $M$ « la personne est malade » et $T$ « le test est positif ». Un faux positif est une"
     r" personne de l'évènement :",
     r"$T\cap " + MM + r"$",
     [r"$" + TT + r"\cap M$", r"$T\cap M$", r"$" + TT + r"\cap " + MM + r"$"],
     [r"Un faux positif a un test " + PRIM_T('positif') + r", $T$, à tort : il n'est pas malade,"
      r" $" + MM + r"$. D'où " + p(r'T\cap ' + MM) + r".",
      r"$" + TT + r"\cap M$ est un faux négatif ; $T\cap M$ et $" + TT + r"\cap " + MM + r"$ sont"
      r" les cas où le test a raison."],
     ('T ∩ M̄', ['faux négatif', 'vrai positif', 'vrai négatif'])),
    (r"On note $M$ « la personne est malade » et $T$ « le test est positif ». Un faux négatif est une"
     r" personne de l'évènement :",
     r"$" + TT + r"\cap M$",
     [r"$T\cap " + MM + r"$", r"$T\cap M$", r"$" + TT + r"\cap " + MM + r"$"],
     [r"Un faux négatif a un test " + PRIM_T('négatif') + r", $" + TT + r"$, alors qu'il est malade,"
      r" $M$. D'où " + p(TT + r'\cap M') + r".",
      r"$T\cap " + MM + r"$ est un faux positif ; $T\cap M$ et $" + TT + r"\cap " + MM + r"$ sont"
      r" les cas où le test a raison."],
     ('T̄ ∩ M', ['faux positif', 'vrai positif', 'vrai négatif'])),
    (r"On note $M$ « la personne est malade » et $T$ « le test est positif ». La probabilité qu'une"
     r" personne soit malade sachant que son test est positif est :",
     r"$P_T(M)$", [r"$P_M(T)$", r"$P(T\cap M)$", r"$P(M)$"],
     [r"« Sachant que son test est positif » : la condition est $T$, en indice, "
      + p('P_T(M)') + r".",
      r"$P_M(T)$ est la sensibilité, le conditionnement inversé ; $P(T\cap M)$ ne suppose rien ;"
      r" $P(M)$ oublie le résultat du test."],
     ('P_T(M)', ['sensibilité', 'intersection', 'condition oubliée'])),
], H_C5)

ajouter('C5-cours-sensibilite-specificite-faux-positifs', modele(
    'Cours : sensibilité, spécificité, faux positifs', N_IC, '2-400', 1, V_C5, S_C5,
    'Choix : sensibilité P_M(T), spécificité P_M̄(T̄), faux positif T ∩ M̄, faux négatif T̄ ∩ M,'
    ' probabilité d\'être malade sachant le test positif P_T(M) ; pièges : conditionnement inversé,'
    ' intersection', intent='course'))

# =============================================================================================
# M1 · Faux positifs · Méthodes, étapes à ranger (2-400)
# =============================================================================================

H_M1 = "Commence par un nombre de personnes, puis compte avant de diviser."
V_M1 = [
    ranger(r"$2\,\%$ d'une population est malade. Un test est positif pour $95\,\%$ des malades et"
           r" négatif pour $90\,\%$ des personnes non malades. On cherche la probabilité qu'une"
           r" personne testée positive soit malade. Remets les étapes dans l'ordre.",
           [r"On imagine $10\,000$ personnes.",
            r"Malades : $2\,\%$ de $10\,000$, soit $200$ ; non malades : $9\,800$.",
            r"Vrais positifs : $95\,\%$ des $200$ malades, soit $190$ ; faux positifs : $10\,\%$ des"
            r" $9\,800$ non malades, soit $980$.",
            r"Tests positifs : $190+980=1\,170$.",
            r"$P_T(M)=\dfrac{190}{1\,170}\approx 0{,}16$."],
           [r"On prend un " + PRIM_T('grand nombre de personnes') + r" pour travailler sur des"
            r" effectifs, puis on applique chaque pourcentage à son groupe : les malades, puis les"
            r" non malades.",
            r"On divise les vrais positifs par " + PRIM_T('tous les tests positifs') + r", vrais et"
            r" faux : le test se trompe souvent quand la maladie est rare."],
           H_M1),
    ranger(r"Dans une usine, $4\,\%$ des pièces sont défectueuses. Une alarme se déclenche pour"
           r" $90\,\%$ des pièces défectueuses et pour $5\,\%$ des pièces sans défaut. On cherche la"
           r" probabilité qu'une pièce qui déclenche l'alarme soit défectueuse. Remets les étapes"
           r" dans l'ordre.",
           [r"On imagine $10\,000$ pièces.",
            r"Pièces défectueuses : $4\,\%$ de $10\,000$, soit $400$ ; sans défaut : $9\,600$.",
            r"Alarme pour $90\,\%$ des $400$ pièces défectueuses, soit $360$, et pour $5\,\%$ des"
            r" $9\,600$ pièces sans défaut, soit $480$.",
            r"Alarmes : $360+480=840$.",
            r"La probabilité cherchée est $\dfrac{360}{840}\approx 0{,}43$."],
           [r"On prend " + PRIM_T('10 000 pièces') + r", on compte les défectueuses, puis les"
            r" alarmes dans chaque groupe.",
            r"On divise les alarmes justes par " + PRIM_T('toutes les alarmes') + r" : plus d'une"
            r" alarme sur deux est fausse."],
           H_M1),
]
S_M1 = specs_ranger(0, ordre('M1-0', 5)) + specs_ranger(1, ordre('M1-1', 5))

ajouter('M1-methode-d-un-test-de-depistage-a-pt-m-par-10-000-personnes', modele(
    "Méthode : d'un test de dépistage à P_T(M), par 10 000 personnes", N_IC, '2-400', 2, V_M1,
    S_M1, 'Ranger : 10 000 personnes ; malades ; vrais et faux positifs ; total des positifs ;'
    ' P_T(M) = vrais positifs ÷ positifs ; puis une alarme de contrôle qualité', delay=60,
    intent='method'))

# =============================================================================================
# P1 · Faux positifs · Problèmes (2-400)
# =============================================================================================
# 10 000 individus, p % du groupe cherché (malades), sensibilité s %, spécificité t %.
# vp = s % de 100 p = p s ; fp = (100 − t) % de 100 (100 − p) = (100 − t)(100 − p) ; np = vp + fp ;
# pt = round(1000 vp / np) / 10 (part au dixième, en %).

P1_VARS = [var('vp', 'eval:p*s'), var('fp', 'eval:(100-t)*(100-p)'), var('np', 'eval:vp+fp'),
           var('pt', 'eval:round(1000*vp/np)/10')]

# (contexte, q1, q2, q3, plages, mots du tableau, messages[3][3], mots des étapes, hint)
P1_CONTEXTES = [
    dict(
        nom='maladie',
        contexte=r"Une maladie touche ${{p}}\,\%$ de la population. Un test de dépistage est positif"
                 r" pour ${{s}}\,\%$ des malades (sa sensibilité) et négatif pour ${{t}}\,\%$ des"
                 r" personnes non malades (sa spécificité). On imagine $10\,000$ personnes testées.",
        q=(r"Le nombre de malades dont le test est positif est",
           r"Le nombre de tests positifs est",
           r"Parmi les personnes testées positives, la part des malades est"),
        plages=(1, 5, 85, 99, 90, 98),
        lignes=('Malades', 'Non malades'), colonnes=('Positif', 'Négatif'),
        groupe='malades', autres='non malades', positifs='tests positifs',
        messages=[
            [r"Tu as appliqué le pourcentage des tests positifs à toutes les personnes : il porte sur"
             r" les malades seulement. Calcule d'abord le nombre de malades.",
             r"Tu as donné le nombre de malades : prends-en le pourcentage des tests positifs.",
             r"Tu as compté les malades dont le test est négatif, les faux négatifs : on cherche ceux"
             r" dont le test est positif."],
            [r"Tu as oublié les faux positifs : des personnes non malades ont aussi un test positif.",
             r"Tu as ajouté les non malades dont le test est négatif : les faux positifs sont les"
             r" autres non malades, ceux que la spécificité ne compte pas.",
             r"Tu as appliqué la sensibilité à toutes les personnes : compte les tests positifs des"
             r" malades, puis ceux des non malades."],
            [r"Tu as donné la part des tests positifs parmi les malades, la sensibilité : on cherche"
             r" l'inverse, la part des malades parmi les tests positifs.",
             r"Tu as divisé par les 10 000 personnes : on cherche la part parmi les tests positifs"
             r" seulement.",
             r"Tu as divisé par les faux positifs : on divise par tous les tests positifs, vrais et"
             r" faux."]],
        hint="Compte d'abord les malades, puis les tests positifs dans chaque groupe.",
    ),
    dict(
        nom='alcootest',
        contexte=r"Lors d'un contrôle routier, ${{p}}\,\%$ des conducteurs ont trop bu. L'alcootest"
                 r" est positif pour ${{s}}\,\%$ de ceux qui ont trop bu et négatif pour ${{t}}\,\%$"
                 r" de ceux qui n'ont pas trop bu. On imagine $10\,000$ conducteurs contrôlés.",
        q=(r"Le nombre de conducteurs qui ont trop bu et dont l'alcootest est positif est",
           r"Le nombre d'alcootests positifs est",
           r"Parmi les conducteurs à l'alcootest positif, la part de ceux qui ont trop bu est"),
        plages=(2, 8, 80, 95, 92, 99),
        lignes=('Trop bu', 'Pas trop bu'), colonnes=('Positif', 'Négatif'),
        groupe='conducteurs qui ont trop bu', autres='conducteurs qui n\'ont pas trop bu',
        positifs='alcootests positifs',
        messages=[
            [r"Tu as appliqué le pourcentage des alcootests positifs à tous les conducteurs : il porte"
             r" sur ceux qui ont trop bu seulement. Calcule d'abord leur nombre.",
             r"Tu as donné le nombre de conducteurs qui ont trop bu : prends-en le pourcentage"
             r" d'alcootests positifs.",
             r"Tu as compté les conducteurs qui ont trop bu et dont l'alcootest est négatif : on"
             r" cherche ceux dont l'alcootest est positif."],
            [r"Tu as oublié les faux positifs : des conducteurs qui n'ont pas trop bu ont aussi un"
             r" alcootest positif.",
             r"Tu as ajouté les conducteurs sobres dont l'alcootest est négatif : les faux positifs"
             r" sont les autres conducteurs sobres.",
             r"Tu as appliqué le premier pourcentage à tous les conducteurs : compte les alcootests"
             r" positifs de ceux qui ont trop bu, puis ceux des autres."],
            [r"Tu as donné la part des alcootests positifs parmi ceux qui ont trop bu : on cherche"
             r" l'inverse, la part de ceux qui ont trop bu parmi les alcootests positifs.",
             r"Tu as divisé par les 10 000 conducteurs : on cherche la part parmi les alcootests"
             r" positifs seulement.",
             r"Tu as divisé par les faux positifs : on divise par tous les alcootests positifs, vrais"
             r" et faux."]],
        hint="Compte d'abord les conducteurs qui ont trop bu, puis les alcootests positifs dans"
             " chaque groupe.",
    ),
    dict(
        nom='fraude',
        contexte=r"Une banque estime que ${{p}}\,\%$ des paiements sont frauduleux. Son logiciel"
                 r" donne l'alerte pour ${{s}}\,\%$ des paiements frauduleux et ne la donne pas pour"
                 r" ${{t}}\,\%$ des paiements honnêtes. On imagine $10\,000$ paiements.",
        q=(r"Le nombre de paiements frauduleux qui donnent l'alerte est",
           r"Le nombre d'alertes est",
           r"Parmi les paiements qui donnent l'alerte, la part des paiements frauduleux est"),
        plages=(1, 4, 85, 98, 95, 99),
        lignes=('Frauduleux', 'Honnêtes'), colonnes=('Alerte', 'Pas d\'alerte'),
        groupe='paiements frauduleux', autres='paiements honnêtes', positifs='alertes',
        messages=[
            [r"Tu as appliqué le pourcentage des alertes à tous les paiements : il porte sur les"
             r" paiements frauduleux seulement. Calcule d'abord leur nombre.",
             r"Tu as donné le nombre de paiements frauduleux : prends-en le pourcentage des alertes.",
             r"Tu as compté les paiements frauduleux qui ne donnent pas l'alerte : on cherche ceux"
             r" qui la donnent."],
            [r"Tu as oublié les fausses alertes : des paiements honnêtes donnent aussi l'alerte.",
             r"Tu as ajouté les paiements honnêtes sans alerte : les fausses alertes sont les autres"
             r" paiements honnêtes.",
             r"Tu as appliqué le premier pourcentage à tous les paiements : compte les alertes des"
             r" paiements frauduleux, puis celles des paiements honnêtes."],
            [r"Tu as donné la part des alertes parmi les paiements frauduleux : on cherche l'inverse,"
             r" la part des paiements frauduleux parmi les alertes.",
             r"Tu as divisé par les 10 000 paiements : on cherche la part parmi les alertes"
             r" seulement.",
             r"Tu as divisé par les fausses alertes : on divise par toutes les alertes, justes et"
             r" fausses."]],
        hint="Compte d'abord les paiements frauduleux, puis les alertes dans chaque groupe.",
    ),
]

# Erreurs : (case, réponse du juge, fonction python, libellé)
P1_ERREURS = [
    (0, '{{eval:100*s}}', lambda p, s, t: 100 * s, 'Pourcentage pris sur l\'effectif total'),
    (0, '{{eval:100*p}}', lambda p, s, t: 100 * p, 'Effectif du groupe'),
    (0, '{{eval:p*(100-s)}}', lambda p, s, t: p * (100 - s), 'Faux négatifs'),
    (1, '{{eval:vp}}', lambda p, s, t: p * s, 'Faux positifs oubliés'),
    (1, '{{eval:vp+t*(100-p)}}', lambda p, s, t: p * s + t * (100 - p),
     'Spécificité prise pour les faux positifs'),
    (1, '{{eval:100*s}}', lambda p, s, t: 100 * s, 'Sensibilité prise sur l\'effectif total'),
    (2, '{{eval:s}}', lambda p, s, t: s, 'Conditionnement inversé'),
    (2, '{{eval:round(vp/10)/10}}', lambda p, s, t: Fraction(arrondi10(p * s, 10000)),
     'Divisé par l\'effectif total'),
    (2, '{{eval:round(1000*vp/fp)/10}}',
     lambda p, s, t: Fraction(arrondi10(p * s, (100 - t) * (100 - p))), 'Divisé par les faux positifs'),
]


def p1_juste(p, s, t):
    vp, fp = p * s, (100 - t) * (100 - p)
    return [Fraction(vp), Fraction(vp + fp), Fraction(arrondi10(vp, vp + fp))]


def p1_collisions(p, s, t):
    """Liste des (case, libellé) d'erreurs qui valent la réponse ou une autre erreur de la case."""
    juste = p1_juste(p, s, t)
    out = []
    for c in range(3):
        vals = [(lab, Fraction(f(p, s, t))) for cc, _, f, lab in P1_ERREURS if cc == c]
        for k, (lab, v) in enumerate(vals):
            if v == juste[c] or any(v == w for _, w in vals[:k]):
                out.append((c, lab))
    return out


def p1_variation(ctx):
    m = ctx['messages']
    p0, p1_, s0, s1, t0, t1 = ctx['plages']
    cases = []
    for c, attendue in enumerate(['{{eval:vp}}', '{{eval:np}}', '{{eval:pt}}']):
        errs = [erreur(rep, m[c][k], lab)
                for k, (cc, rep, _, lab) in enumerate([x for x in P1_ERREURS if x[0] == c])]
        cases.append(case(attendue, errs))
    lg, la = ctx['lignes']
    etapes = [
        r"Sur $10\,000$ : ${{p}}\,\%$ de " + ctx['groupe'] + r", soit ${{eval:100*p}}$, et"
        r" ${{eval:10000-100*p}}$ " + ctx['autres'] + r".",
        r"Chaque pourcentage porte sur " + PRIM_T('son groupe') + r" : ${{s}}\,\%$ des"
        r" ${{eval:100*p}}$, soit " + PRIM + r"{ {{vp}} }$ ; et $100-{{t}}={{eval:100-t}}\,\%$ des"
        r" ${{eval:10000-100*p}}$ " + ctx['autres'] + r", soit ${{fp}}$ faux positifs.",
        ctx['positifs'][0].upper() + ctx['positifs'][1:] + r" : ${{vp}}+{{fp}}=" + PRIM
        + r"{ {{np}} }$.",
        r"La part cherchée est $\dfrac{ {{vp}} }{ {{np}} }\approx" + PRIM
        + r"{ {{eval:pt;d}}\,\% }$ : bien moins que ${{s}}\,\%$, car le groupe cherché est petit.",
        croise((lg, la), ctx['colonnes'],
               [['{{vp}}', '{{eval:100*p-vp}}'], ['{{fp}}', '{{eval:10000-100*p-fp}}']]),
    ]
    # Les étapes 1 et 2 ont un $ ouvert à fermer : « soit \textcolor{…}{vp}$ » commence sans $.
    etapes[1] = etapes[1].replace(r"soit " + PRIM, r"soit $" + PRIM)
    q1, q2, q3 = ctx['q']
    plages = [var('p', f'{p0}..{p1_}'), var('s', f'{s0}..{s1}'), var('t', f'{t0}..{t1}')]
    # Coïncidences écartées : s = t (sensibilité sur l'effectif total = spécificité prise pour les
    # faux positifs, p s + s (100 − p) = 100 s) ; pt = s (alcootest 5, 81, 99 : 405 ÷ 500 = 81 %).
    conditions = ['s != t', 'pt != s']
    bad = [(p, s, t) for p in range(p0, p1_ + 1) for s in range(s0, s1 + 1)
           for t in range(t0, t1 + 1)
           if s != t and Fraction(arrondi10(p * s, p * s + (100 - t) * (100 - p))) != s
           and p1_collisions(p, s, t)]
    return variation(
        ctx['contexte'] + r"\n\n" + q1 + r" $?$.\n\n" + q2 + r" $?$.\n\n" + q3
        + r" $?\,\%$ (arrondie au dixième).",
        plages + P1_VARS, cases, etapes, ctx['hint'], conditions), bad


def vp1(p, s, t):
    vp, fp = p * s, (100 - t) * (100 - p)
    return {'p': p, 's': s, 't': t, 'vp': vp, 'fp': fp, 'np': vp + fp,
            'pt': arrondi10(vp, vp + fp)}


def specs_p1(vi, v, ctx):
    p_, s_, t_ = v['p'], v['s'], v['t']
    juste = [str(v['vp']), str(v['np']), v['pt']]
    out = [spec('Bonne réponse : ' + ', '.join(juste), vi, juste, 'correct', v)]
    par_case = [0, 0, 0]
    for c, _, f, lab in P1_ERREURS:
        val = f(p_, s_, t_)
        val = str(val) if not isinstance(val, Fraction) else (
            str(val.numerator) if val.denominator == 1 else str(float(val)))
        rep = list(juste)
        rep[c] = val
        out.append(spec('Erreur : ' + lab + ' (' + val + ')', vi, rep, 'incorrect', v,
                        ctx['messages'][c][par_case[c]]))
        par_case[c] += 1
    return out


V_P1, S_P1, P1_BAD = [], [], {}
for k, (ctx, temoin) in enumerate(zip(P1_CONTEXTES, [(2, 90, 95), (5, 90, 96), (2, 95, 98)])):
    v, bad = p1_variation(ctx)
    V_P1.append(v)
    P1_BAD[ctx['nom']] = bad
    S_P1 += specs_p1(k, vp1(*temoin), ctx)

ajouter('P1-probleme-un-test-de-depistage-sur-10-000-personnes', modele(
    'Problème : un test de dépistage sur 10 000 personnes', N_IC, '2-400', 3, V_P1, S_P1,
    'Sur 10 000 individus (maladie rare, alcootest, détecteur de fraude) : vrais positifs, total des'
    ' positifs, P_T(M) en % au dixième ; pièges : pourcentage pris sur l\'effectif total, faux'
    ' positifs oubliés, spécificité prise pour les faux positifs, conditionnement inversé', delay=180,
    shared={'blankDefaults': {'acceptDecimal': True}}))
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
for nom, bad in P1_BAD.items():
    if bad:
        raise SystemExit(f'P1 {nom} : {len(bad)} tirages où une erreur coïncide, ex. {bad[:5]}')
    print(f'P1 {nom} : aucune coïncidence sur tous les tirages')
