"""Écrit les 29 modèles neufs du chantier series-5e-volumes (5e, « Mesurer ce que contient un solide : les volumes »)
dans le dossier donné (scripts/questions/5e-series-volumes).

Phase 0 validée par David le 2026-12-22 : docs/wip/series-5e-volumes-progress.md, section « Lot des modèles : phase 0 ».

Formes (comme le lot series-5e-fonctions) : Cours = cartes à retourner (`courseCard`) et vrai/faux (`melanger: non`,
Vrai = 0, Faux = 1), intention `course` ; Méthodes = choix SIMPLE sans calcul (bonne proposition écrite en premier) ou
étapes à ranger, intention `method` ; A1 et P1 à P5 = saisie, trois erreurs prévues par case, vérifiées sur TOUS les
tirages. Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Usage : python3 docs/wip/questions/series-5e-volumes.py scripts/questions/5e-series-volumes
        python3 docs/wip/questions/series-5e-volumes.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_PER = 'Géométrie > Solides > perspective cavalière'
N_PAT = 'Géométrie > Solides > patrons'
N_CUB = 'Grandeurs et mesures > Volumes > cube et pavé'
N_CON = 'Grandeurs et mesures > Volumes > conversions'
N_PRI = 'Grandeurs et mesures > Volumes > prisme et cylindre'
N_DIS = 'Grandeurs et mesures > Aires > disque'
PRIM = r'\textcolor{{{color:primary}}}'


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, variations, specs, description, intent=None, carte=False, delay=20,
           consigne=None, shared=None, options=None):
    opts = dict(options or {})
    if intent:
        opts['intent'] = intent
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title, 'description': description,
         'grades': ['5'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': opts,
         'shared': shared or {}, 'variations': variations, 'testSpecs': specs}
    if consigne:
        m['exerciseInstruction'] = consigne
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': x} for n, x in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def bloc_choix(bonne, autres):
    return '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
    return tirage({'statement': enonce + bloc_choix(bonne, autres), 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint},
                  variables, conditions)


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + x + '\n' for x in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, x in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + x, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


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


def erreur(answer, message, label):
    return {'answer': str(answer), 'message': message, 'label': label}


MODELES = []


def ajouter(nom, mod):
    MODELES.append((nom, mod))


def R(a, b):
    return list(range(a, b + 1))


# Cases à écrire : (nom du modèle, variation, index de la case, tirages, expression juste, erreurs
# [(label, expression, message, garde ou None)]). Garde = (condition Python, condition du gabarit, expression de repli) :
# quand la condition est vraie, l'erreur reprend le repli, une erreur précédente (doublon inerte).
CASES = []


def solide(forme, *lignes):
    return '```solide\nforme: ' + forme + ''.join('\n' + x for x in lignes) + '\n```'


def patron(forme, *lignes):
    return '```patron\nsolide: ' + forme + ''.join('\n' + x for x in lignes) + '\n```'


def val(expr):
    """Gabarit d'une valeur : décimale exacte."""
    return '{{eval:' + expr + ';d}}'


def saisie(enonce, justes, steps, hint, variables, conditions=None):
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': j if '{{' in j else val(j)} for j in justes],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def vf(items):
    """[(affirmation, vrai, étapes, coup de pouce[, variables, spec, conditions])] → variations, specs."""
    vs, sp = [], []
    for k, it in enumerate(items):
        aff, vrai, steps, hint = it[:4]
        var, t = (it[4], it[5]) if len(it) > 4 else (None, None)
        vs.append(vrai_faux(aff, vrai, steps, hint, var, it[6] if len(it) > 6 else None))
        sp += specs_vf(k, vrai, t)
    return vs, sp


PI = r"On prend $3{,}14$ pour $\pi$."
REGLE_PRISME = r"**Volume d'un prisme droit** : aire de la base $\times$ hauteur."
REGLE_CYL = r"**Volume d'un cylindre** : aire de la base $\times$ hauteur, soit $\pi \times R \times R \times h$."
REGLE_PAVE = r"**Volume d'un pavé droit** : longueur $\times$ largeur $\times$ hauteur."
REGLE_DISQUE = r"**Aire d'un disque** : $\pi \times R \times R$, où $R$ est le rayon."

# =============================================================================================
# 1. Perspective cavalière (5-048)
# =============================================================================================

ajouter('01-C1-carte-perspective-cavaliere', modele(
    'Cours : la perspective cavalière', N_PER, '5-048',
    [carte_v("Quelles sont les règles d'un dessin en **perspective cavalière** ?\n\n" + solide('pave 4 2 3'),
             [r"La face de **devant** est dessinée en vraie grandeur : un rectangle reste un rectangle.",
              r"Les arêtes qui partent vers l'arrière sont dessinées **parallèles** entre elles, et plus courtes que"
              r" dans la réalité.",
              r"Les arêtes **cachées** sont en pointillés.",
              r"Deux arêtes parallèles du solide restent parallèles sur le dessin."],
             r"Regarde la face de devant, les arêtes qui partent vers l'arrière, puis les pointillés.")],
    [], "Carte de cours : face de devant en vraie grandeur, arêtes fuyantes parallèles et raccourcies, arêtes cachées"
    " en pointillés", 'course', carte=True, delay=30))

ajouter('02-C2-carte-prisme-et-cylindre', modele(
    'Cours : le prisme droit et le cylindre', N_PER, '5-048',
    [carte_v("À quoi reconnaît-on un **prisme droit** ? Et un **cylindre de révolution** ?\n\n"
             + solide('prisme triangle 3 2.5 4') + '\n\n' + solide('cylindre 1.5 3.5'),
             [r"Un **prisme droit** a deux **bases** parallèles et superposables (ici, deux triangles). Ses autres"
              r" faces, les faces latérales, sont des **rectangles**.",
              r"Un **cylindre de révolution** a deux bases qui sont des **disques** de même rayon, parallèles, et une"
              r" surface qui s'enroule autour.",
              r"La **hauteur** du prisme ou du cylindre est la distance entre les deux bases.",
              r"Un pavé droit est un prisme droit particulier : ses bases sont des rectangles."],
             r"Cherche les deux faces superposables et parallèles de chaque solide.")],
    [], "Carte de cours : bases parallèles et superposables, faces latérales rectangulaires, hauteur ; cylindre",
    'course', carte=True, delay=30))

v, s = vf([
    (r"En perspective cavalière, les arêtes cachées sont dessinées en pointillés.", True,
     [r"Les traits pleins montrent les arêtes visibles, les pointillés celles que le solide cache."],
     r"Comment distinguer, sur le dessin, une arête qu'on ne verrait pas ?"),
    (r"Si deux arêtes d'un solide sont parallèles, elles sont dessinées parallèles en perspective cavalière.", True,
     [r"La perspective cavalière garde le parallélisme : les arêtes qui partent vers l'arrière, par exemple, sont"
      r" toutes parallèles sur le dessin."],
     r"Pense au dessin d'un cube : que dire des arêtes qui partent vers l'arrière ?"),
    ("Sur ce dessin d'un cube en perspective cavalière, toutes les arêtes sont tracées avec la même longueur.\n\n"
     + solide('cube 3'), False,
     [r"Dans la réalité, toutes les arêtes d'un cube ont la même longueur.",
      r"Sur le dessin, celles qui partent vers l'arrière sont tracées **plus courtes** que les autres."],
     r"Compare une arête de la face de devant et une arête qui part vers l'arrière."),
    ("Sur ce dessin d'un cube en perspective cavalière, les six faces sont dessinées comme des carrés.\n\n"
     + solide('cube 3'), False,
     [r"Seules la face de devant et celle de derrière sont dessinées comme des carrés.",
      r"Les quatre autres faces sont dessinées comme des **parallélogrammes**, même si ce sont des carrés dans la"
      r" réalité."],
     r"Quelle forme a la face du dessus sur le dessin ?")])
ajouter('03-C3-vrai-faux-perspective', modele(
    'Cours : vrai ou faux sur la perspective cavalière', N_PER, '5-048', v, s,
    "Vrai ou faux : arêtes cachées en pointillés ; parallélisme gardé ; arêtes d'un cube toutes de même longueur sur le"
    " dessin (faux) ; six faces dessinées carrées (faux)", 'course'))

ajouter('04-M1-methode-dessiner-un-solide', modele(
    'Méthode : dessiner un solide en perspective cavalière', N_PER, '5-048',
    [ranger(r"On dessine un pavé droit en perspective cavalière. Range les étapes dans l'ordre.",
            [r"Tracer la face de devant en vraie grandeur : un rectangle",
             r"Tracer, à partir de ses sommets, quatre segments parallèles et de même longueur vers l'arrière",
             r"Relier les extrémités de ces segments pour obtenir la face de derrière",
             r"Repasser en pointillés les arêtes cachées"],
            [r"On part de la face de devant, la seule qu'on dessine en vraie grandeur avec celle de derrière. Puis"
             r" viennent les arêtes qui partent vers l'arrière, la face de derrière, et enfin les arêtes cachées."],
            r"Quelle face peut-on dessiner sans la déformer ?"),
     choix(r"On dessine en perspective cavalière un prisme droit dont une base est face à nous. On trace en vraie"
           r" grandeur…",
           r"la base qui est face à nous",
           [r"une face latérale, avec ses angles droits", r"toutes les faces du prisme",
            r"la face du dessous, sur laquelle le prisme est posé"],
           [r"En perspective cavalière, seules les faces placées **face à nous** (devant et derrière) gardent leur"
            r" vraie forme.",
            r"Les faces latérales et la face du dessous partent vers l'arrière : elles sont déformées."],
           r"Quelles faces ne sont pas déformées sur le dessin ?")],
    specs_choix(1, 'La base face à nous', ['une face latérale', 'toutes les faces', 'la face du dessous']),
    "Étapes à ranger pour dessiner un pavé ; choisir la face tracée en vraie grandeur pour un prisme", 'method',
    delay=40))

# =============================================================================================
# 2. Patron d'un solide (5-049)
# =============================================================================================

ajouter('05-C4-carte-patron', modele(
    "Cours : le patron d'un solide", N_PAT, '5-049',
    [carte_v("Qu'est-ce que le **patron** d'un solide ? De quoi est formé celui d'un pavé, d'un prisme droit, d'un"
             " cylindre ?\n\n" + patron('cylindre 1 3'),
             [r"Un patron est un dessin à plat qui, découpé et plié, donne le solide, sans trou et sans que deux faces"
              r" se recouvrent.",
              r"**Pavé droit** : $6$ rectangles, deux à deux identiques.",
              r"**Prisme droit** : les $2$ bases, et un rectangle pour chaque côté de la base.",
              r"**Cylindre** : $2$ disques et un rectangle. Un côté du rectangle est la hauteur du cylindre, l'autre"
              r" est le **périmètre** du disque, car il s'enroule autour."],
             r"Imagine que tu déplies chaque solide face par face.")],
    [], "Carte de cours : le patron du pavé, du prisme droit et du cylindre (rectangle : hauteur et périmètre du"
    " disque)", 'course', carte=True, delay=30))

v, s = vf([
    (r"Le patron d'un prisme droit à base triangulaire est formé de $2$ triangles et de $3$ rectangles.", True,
     [r"Les deux bases sont des triangles, et il y a un rectangle pour chaque côté du triangle : $3$ rectangles."],
     r"Combien un triangle a-t-il de côtés ?"),
    (r"Un solide n'a qu'un seul patron possible.", False,
     [r"On peut déplier un solide de plusieurs façons : un cube, par exemple, a $11$ patrons différents."],
     r"Peut-on déplier un cube en commençant par une autre arête ?"),
    (r"Dans le patron d'un cylindre, un côté du rectangle est la hauteur du cylindre, l'autre est le diamètre de la"
     r" base.", False,
     [r"Le rectangle s'enroule autour du disque : son second côté est le **périmètre** de la base, pas le diamètre.",
      r"Ce côté vaut $2 \times \pi \times R$ : un peu plus de $3$ fois le diamètre."],
     r"Quand on enroule le rectangle, quelle longueur du disque recouvre-t-il ?")])
ajouter('06-C5-vrai-faux-patrons', modele(
    'Cours : vrai ou faux sur les patrons de solides', N_PAT, '5-049', v, s,
    "Vrai ou faux : 2 triangles et 3 rectangles pour un prisme triangulaire ; un seul patron (faux) ; le rectangle du"
    " cylindre et le diamètre (faux : périmètre)", 'course'))

ajouter('07-M2-methode-du-solide-au-patron', modele(
    'Méthode : du solide au patron', N_PAT, '5-049',
    [choix(r"On trace le patron d'un cylindre de rayon ${{r}}~\unit{cm}$ et de hauteur ${{h}}~\unit{cm}$. Le côté du"
           r" rectangle qui s'enroule autour du disque se calcule par…",
           r'$2 \times \pi \times {{r}}$',
           [r'$\pi \times {{r}} \times {{r}}$', r'$2 \times {{r}}$', r'$\pi \times {{r}} \times {{h}}$'],
           [r"Ce côté fait exactement le tour du disque : c'est son **périmètre**, $2 \times \pi \times {{r}}$.",
            r"$\pi \times {{r}} \times {{r}}$ est l'aire du disque, et $2 \times {{r}}$ son diamètre."],
           r"Quelle longueur du disque ce côté recouvre-t-il en s'enroulant ?", [('r', '3..9'), ('h', '10..15')]),
     choix(r"Un prisme droit a pour base un {{if:n==5|pentagone ($5$ côtés)|hexagone ($6$ côtés)}}. Son patron est"
           r" formé de ses deux bases et de…",
           r'${{n}}$ rectangles',
           [r'${{eval:n+2}}$ rectangles', r'$4$ rectangles', r'$2$ rectangles'],
           [r"Chaque côté de la base donne une face latérale rectangulaire : il y a donc ${{n}}$ rectangles.",
            r"${{eval:n+2}}$ est le nombre total de faces, bases comprises."],
           r"Combien de faces latérales touchent une base ?", [('n', '5..6')]),
     choix(r"Un dessin est formé de $6$ rectangles. Pour savoir si c'est le patron d'un pavé droit, on…",
           r"vérifie que les faces opposées sont identiques et que, une fois pliées, deux faces ne se recouvrent pas",
           [r"vérifie seulement qu'il y a bien $6$ rectangles", r"vérifie que les $6$ rectangles sont identiques",
            r"vérifie que les $6$ rectangles sont alignés"],
           [r"Six rectangles ne suffisent pas : en pliant, deux faces peuvent venir au même endroit, ou ne pas avoir"
            r" les bonnes dimensions.",
            r"Il faut trois paires de faces opposées identiques, qui se placent chacune à leur endroit."],
           r"Que peut-il arriver de gênant quand on plie le dessin ?")],
    specs_choix(0, 'Périmètre du disque', ['aire du disque', 'diamètre', 'rayon par hauteur'], {'r': 4, 'h': 10})
    + specs_choix(1, 'Un rectangle par côté', ['bases comptées', '4 comme un pavé', '2'], {'n': 5})
    + specs_choix(2, 'Faces opposées et recouvrement', ['6 rectangles', 'tous identiques', 'alignés']),
    "Choisir sans calculer : le côté enroulé du rectangle d'un cylindre, le nombre de rectangles d'un prisme, ce qu'on"
    " vérifie sur un patron de pavé", 'method', delay=30))

A1 = '08-A1-dimensions-d-un-patron'
ajouter(A1, modele(
    "Dimensions du patron d'un cylindre ou d'un prisme", N_PAT, '5-049',
    [saisie("Voici un cylindre et son patron. " + PI + "\n\n" + solide('cylindre {{r}} {{h}}', 'cotes: cm') + '\n\n'
            + patron('cylindre {{r}} {{h}}')
            + "\n\nLe côté du rectangle qui s'enroule autour du disque mesure $?~\\unit{cm}$. L'autre côté du rectangle"
            " mesure $?~\\unit{cm}$.",
            ['628*r/100', 'h'],
            [r"Le côté qui s'enroule est le **périmètre** du disque : $2 \times 3{,}14 \times {{r}} = " + PRIM
             + r"{{{eval:628*r/100;d}}}~\unit{cm}$.",
             r"L'autre côté est la **hauteur** du cylindre : $" + PRIM + r"{{{h}}}~\unit{cm}$."],
            r"En s'enroulant, ce côté fait exactement le tour du disque.",
            [('r', '3|4|5|10'), ('h', '7..15')], ['h!=2*r', 'h!=r']),
     saisie("Un prisme droit a pour base un triangle dont les côtés mesurent ${{a}}~\\unit{cm}$, ${{b}}~\\unit{cm}$ et"
            " ${{c}}~\\unit{cm}$. Sa hauteur est ${{h}}~\\unit{cm}$.\n\n"
            + solide('prisme triangle-rectangle {{a}} {{b}} {{h}}')
            + "\n\nDans un patron de ce prisme, les trois faces latérales, placées côte à côte, forment un grand"
            " rectangle. Un côté de ce rectangle est la hauteur du prisme ; l'autre côté mesure $?~\\unit{cm}$.",
            ['a+b+c'],
            [r"Chaque face latérale a pour largeur un côté de la base. Mises côte à côte, elles font le **tour de la"
             r" base**.",
             r"${{a}} + {{b}} + {{c}} = " + PRIM + r"{{{eval:a+b+c}}}~\unit{cm}$ : c'est le périmètre de la base."],
            r"Quelle est la largeur de chacune des trois faces latérales ?",
            [('k', '1..3'), ('a', 'eval:3*k'), ('b', 'eval:4*k'), ('c', 'eval:5*k'), ('h', '8..15')],
            ['h!=12*k', 'h!=7*k'])],
    [], "Patron d'un cylindre : le côté enroulé (périmètre, π ≈ 3,14) et la hauteur ; patron d'un prisme triangulaire :"
    " la longueur de la bande des faces latérales", delay=60))
T = [{'r': r, 'h': h} for r in (3, 4, 5, 10) for h in R(7, 15) if h != 2 * r and h != r]
CASES.append((A1, 0, 0, T, '628*r/100', [
    ('Moitié du périmètre', '314*r/100', r"Tu as calculé $3{,}14 \times R$ : c'est la moitié du tour du disque. Le"
     r" périmètre est $2 \times 3{,}14 \times R$.", None),
    ('Aire du disque', '314*r*r/100', r"Tu as calculé l'aire du disque : ce côté est une longueur, le tour du disque.",
     None),
    ('Diamètre', '2*r', r"C'est le diamètre du disque : le rectangle s'enroule autour, il faut le périmètre.", None)]))
CASES.append((A1, 0, 1, T, 'h', [
    ('Rayon', 'r', r"C'est le rayon de la base : ce côté du rectangle est la hauteur du cylindre.", None),
    ('Diamètre', '2*r', r"C'est le diamètre de la base : ce côté du rectangle est la hauteur du cylindre.", None),
    ('Hauteur doublée', '2*h', r"Tu as doublé la hauteur : ce côté du rectangle est la hauteur du cylindre, une seule"
     r" fois.", None)]))
T = [{'k': k, 'a': 3 * k, 'b': 4 * k, 'c': 5 * k, 'h': h} for k in R(1, 3) for h in R(8, 15)
     if h != 12 * k and h != 7 * k]
CASES.append((A1, 1, 0, T, 'a+b+c', [
    ('Un côté oublié', 'a+b', r"Il y a trois faces latérales : ajoute aussi le troisième côté de la base.", None),
    ('Hauteur', 'h', r"C'est la hauteur du prisme, l'autre côté du grand rectangle.", None),
    ('Hauteur ajoutée', 'a+b+c+h', r"Tu as ajouté la hauteur : ce côté est seulement le tour de la base.", None)]))

# =============================================================================================
# 3. Volume d'un pavé droit (5-050)
# =============================================================================================

ajouter('09-C6-carte-volume-pave', modele(
    'Cours : le volume du pavé droit et du cube', N_CUB, '5-050',
    [carte_v("Comment calculer le volume d'un **pavé droit** ? Et celui d'un **cube** ?\n\n"
             + solide('pave 4 2 3', 'cotes: cm'),
             [r"**Pavé droit** : volume $=$ longueur $\times$ largeur $\times$ hauteur.",
              r"Ici : $4 \times 2 \times 3 = 24$, soit $24~\unit{cm^3}$ : on peut y ranger $24$ cubes de $1~\unit{cm}$"
              r" d'arête.",
              r"**Cube** d'arête $a$ : volume $= a \times a \times a = a^3$.",
              r"Les trois longueurs doivent être dans la **même unité** : des $\unit{cm}$ donnent des"
              r" $\unit{cm^3}$."],
             r"Combien de cubes de $1~\unit{cm}$ d'arête dans une couche ? Et combien de couches ?")],
    [], "Carte de cours : longueur × largeur × hauteur ; a × a × a = a³ ; la même unité pour les trois longueurs",
    'course', carte=True, delay=30))

v, s = vf([
    (r"Un cube de ${{a}}~\unit{cm}$ d'arête a un volume de ${{eval:a*a}}~\unit{cm^3}$.", False,
     [r"${{a}} \times {{a}} = {{eval:a*a}}$ est l'aire d'une face, en $\unit{cm^2}$.",
      r"Le volume est ${{a}} \times {{a}} \times {{a}} = {{eval:a*a*a}}$, en $\unit{cm^3}$."],
     r"Combien de longueurs multiplie-t-on pour un volume ?", [('a', '3..9')], {'a': 3}),
    (r"Si on double la hauteur d'un pavé droit, sans changer sa longueur ni sa largeur, son volume double.", True,
     [r"C'est comme poser un second pavé identique sur le premier : il y a deux fois plus de petits cubes."],
     r"Imagine deux pavés identiques posés l'un sur l'autre."),
    (r"Pour calculer le volume d'un pavé droit, on peut multiplier ses trois dimensions dans l'ordre qu'on veut.", True,
     [r"Dans un produit, on peut changer l'ordre des facteurs : $5 \times 7 \times 2 = 5 \times 2 \times 7 = 70$."],
     r"Compare $5 \times 7 \times 2$ et $5 \times 2 \times 7$.")])
ajouter('10-C7-vrai-faux-volume-pave', modele(
    "Cours : vrai ou faux sur le volume d'un pavé droit", N_CUB, '5-050', v, s,
    "Vrai ou faux : un cube d'arête a et a × a (faux) ; hauteur doublée, volume doublé ; ordre des trois facteurs",
    'course'))

ajouter('11-M3-methode-avec-le-volume-d-un-pave', modele(
    "Méthode : calculer avec le volume d'un pavé droit", N_CUB, '5-050',
    [choix(r"Un pavé droit mesure ${{a}}~\unit{dm}$ de long, ${{b}}~\unit{cm}$ de large et ${{c}}~\unit{cm}$ de haut."
           r" Pour calculer son volume, on commence par…",
           r"écrire les trois longueurs dans la même unité",
           [r"multiplier les trois nombres, puis choisir une unité", r"additionner les trois longueurs",
            r"multiplier les trois nombres, puis multiplier le résultat par $1\,000$"],
           [r"La longueur est en $\unit{dm}$, les autres en $\unit{cm}$ : on écrit d'abord"
            r" ${{a}}~\unit{dm} = {{eval:10*a}}~\unit{cm}$, puis on multiplie.",
            r"Multiplier des nombres écrits dans des unités différentes ne donne un volume ni en $\unit{cm^3}$, ni en"
            r" $\unit{dm^3}$."],
           r"Regarde bien les unités.", [('a', '2..5'), ('b', '6..9'), ('c', '11..15')]),
     choix(r"On connaît le volume d'un pavé droit, sa longueur et sa largeur. Pour trouver sa hauteur, on…",
           r"divise le volume par le produit de la longueur et de la largeur",
           [r"soustrait la longueur et la largeur au volume",
            r"divise le volume par la somme de la longueur et de la largeur",
            r"multiplie le volume par la longueur et par la largeur"],
           [r"Volume $=$ (longueur $\times$ largeur) $\times$ hauteur : la hauteur est le facteur qui manque.",
            r"On la trouve en divisant le volume par longueur $\times$ largeur."],
           r"Dans longueur $\times$ largeur $\times$ hauteur, quel facteur manque ?"),
     choix(r"Un solide est formé de deux pavés droits collés l'un contre l'autre. Pour calculer son volume, on…",
           r"calcule le volume de chaque pavé, puis on les additionne",
           [r"calcule le volume de chaque pavé, puis on les multiplie",
            r"additionne toutes les longueurs, puis on applique la formule du pavé",
            r"multiplie la plus grande longueur, la plus grande largeur et la plus grande hauteur"],
           [r"On **découpe** le solide en pavés, on calcule chaque volume, puis on **ajoute** : les petits cubes de l'un"
            r" et de l'autre se comptent ensemble.",
            r"Multiplier les plus grandes dimensions donnerait le volume d'un grand pavé qui entoure le solide."],
           r"Comment compterais-tu les petits cubes des deux pavés ?")],
    specs_choix(0, "Même unité d'abord", ['multiplier tout de suite', 'additionner', 'multiplier par 1 000'],
                {'a': 3, 'b': 7, 'c': 12})
    + specs_choix(1, 'Diviser par longueur × largeur', ['soustraire', 'diviser par la somme', 'multiplier'])
    + specs_choix(2, 'Découper et ajouter', ['multiplier les volumes', 'additionner les longueurs', 'grand pavé']),
    "Choisir sans calculer : même unité d'abord ; hauteur = volume ÷ (longueur × largeur) ; solide formé de deux pavés",
    'method', delay=30))

FIG_MARCHE = ("```figure\nfenetre: -2 ; {{eval:a+2}} ; -1.5 ; {{eval:2*h+1.5}}\ngrille: non\n"
              "description: Vue de face, en forme de marche : un rectangle de {{a}} dm sur {{h}} dm, surmonté à gauche"
              " d'un rectangle de {{b}} dm sur {{h}} dm.\n---\n"
              "A = point(0, 0, visible=faux)\nB = point({{a}}, 0, visible=faux)\nC = point({{a}}, {{h}}, visible=faux)\n"
              "D = point({{b}}, {{h}}, visible=faux)\nE = point({{b}}, {{eval:2*h}}, visible=faux)\n"
              "F = point(0, {{eval:2*h}}, visible=faux)\nG = point(0, {{h}}, visible=faux)\n"
              "polygone(A, B, C, G, couleur=\"noir\", epaisseur=2, remplissage=\"bleu\", opacite_fond=0.2)\n"
              "polygone(G, D, E, F, couleur=\"noir\", epaisseur=2, remplissage=\"orange\", opacite_fond=0.2)\n"
              "texte({{eval:a/2;d}}, -0.7, \"{{a}} dm\")\ntexte({{eval:b/2;d}}, {{eval:2*h+0.7;d}}, \"{{b}} dm\")\n"
              "texte({{eval:a+1.1;d}}, {{eval:h/2;d}}, \"{{h}} dm\")\ntexte(-1.1, {{eval:3*h/2;d}}, \"{{h}} dm\")\n```")
P1 = '12-P1-cartons-et-paves'
ajouter(P1, modele(
    'Problème : cartons et pavés droits', N_CUB, '5-050',
    [saisie("Un carton a la forme d'un pavé droit de ${{L}}~\\unit{dm}$ de long et ${{l}}~\\unit{dm}$ de large. Son volume"
            " est ${{V}}~\\unit{dm^3}$.\n\nLa hauteur du carton est $?~\\unit{dm}$.",
            ['h'],
            [r"Le fond du carton a pour aire ${{L}} \times {{l}} = {{eval:L*l}}~\unit{dm^2}$.",
             r"Volume $=$ aire du fond $\times$ hauteur, donc hauteur $= {{V}} \div {{eval:L*l}} = " + PRIM
             + r"{{{h}}}~\unit{dm}$."],
            r"Volume $=$ longueur $\times$ largeur $\times$ hauteur : quel facteur manque ?",
            [('s', '5|8|10'), ('l', '2..4'), ('L', 'eval:s-l'), ('h', '3..9'), ('V', 'eval:L*l*h')], ['L>l']),
     saisie("Un marchepied en bois plein est formé de deux pavés droits posés l'un sur l'autre. Le voici vu de face. Il"
            " mesure ${{p}}~\\unit{dm}$ de profondeur partout.\n\n" + FIG_MARCHE
            + "\n\nLe volume de bois est $?~\\unit{dm^3}$.",
            ['p*h*(a+b)'],
            [r"On découpe le solide en deux pavés de ${{p}}~\unit{dm}$ de profondeur.",
             r"Pavé du bas : ${{a}} \times {{h}} \times {{p}} = {{eval:a*h*p}}~\unit{dm^3}$. Pavé du haut :"
             r" ${{b}} \times {{h}} \times {{p}} = {{eval:b*h*p}}~\unit{dm^3}$.",
             r"En tout : ${{eval:a*h*p}} + {{eval:b*h*p}} = " + PRIM + r"{{{eval:p*h*(a+b)}}}~\unit{dm^3}$."],
            r"Calcule séparément le volume de chaque pavé.",
            [('a', '6..9'), ('b', '2..4'), ('h', '2..3'), ('p', '3..8')]),
     saisie("On range des boîtes cubiques de ${{c}}~\\unit{dm}$ d'arête dans un grand carton de ${{eval:m*c}}~\\unit{dm}$"
            " de long, ${{eval:n*c}}~\\unit{dm}$ de large et ${{eval:q*c}}~\\unit{dm}$ de haut, sans laisser de vide."
            "\n\nLe carton plein contient $?$ boîtes.",
            ['m*n*q'],
            [r"Dans la longueur : ${{eval:m*c}} \div {{c}} = {{m}}$ boîtes ; dans la largeur :"
             r" ${{eval:n*c}} \div {{c}} = {{n}}$ ; dans la hauteur : ${{eval:q*c}} \div {{c}} = {{q}}$.",
             r"${{m}} \times {{n}} \times {{q}} = " + PRIM + r"{{{eval:m*n*q}}}$ boîtes."],
            r"Combien de boîtes tiennent côte à côte dans la longueur ?",
            [('c', '2..4'), ('m', '5..7'), ('n', '3..4'), ('q', '2..4')])],
    [], "Pavés droits en situation : la hauteur d'un carton de volume connu, le volume d'un marchepied formé de deux"
    " pavés, le nombre de boîtes dans un carton", delay=90))
T = [{'s': s_, 'l': l, 'L': s_ - l, 'h': h, 'V': (s_ - l) * l * h} for s_ in (5, 8, 10) for l in R(2, 4)
     for h in R(3, 9) if s_ - l > l]
CASES.append((P1, 0, 0, T, 'h', [
    ('Une seule dimension', 'V/L', r"Tu as divisé seulement par la longueur : divise aussi par la largeur.", None),
    ('Divisé par la somme', 'V/(L+l)', r"Tu as divisé par la somme des deux longueurs : il faut diviser par leur"
     r" produit, l'aire du fond.", None),
    ('Soustraction', 'V-L*l', r"Tu as soustrait l'aire du fond : le volume est un produit, on cherche un facteur, donc"
     r" on divise.", None)]))
T = [{'a': a, 'b': b, 'h': h, 'p': p} for a in R(6, 9) for b in R(2, 4) for h in R(2, 3) for p in R(3, 8)]
CASES.append((P1, 1, 0, T, 'p*h*(a+b)', [
    ('Pavé du bas seul', 'p*h*a', r"C'est le volume du pavé du bas : ajoute celui du pavé du haut.", None),
    ('Pavé du haut seul', 'p*h*b', r"C'est le volume du pavé du haut : ajoute celui du pavé du bas.", None),
    ('Grand pavé', '2*p*h*a', r"C'est le volume du grand pavé qui entoure la marche : il compte aussi du vide.",
     None)]))
T = [{'c': c, 'm': m, 'n': n, 'q': q} for c in R(2, 4) for m in R(5, 7) for n in R(3, 4) for q in R(2, 4)]
CASES.append((P1, 2, 0, T, 'm*n*q', [
    ('Une seule couche', 'm*n', r"C'est le nombre de boîtes d'une seule couche : combien y a-t-il de couches ?", None),
    ('Somme', 'm+n+q', r"Tu as additionné les nombres de boîtes par côté : il faut les multiplier.", None),
    ('Volume du carton', 'm*n*q*c*c*c', r"C'est le volume du carton, en décimètres cubes : on demande un nombre de"
     r" boîtes.", None)]))

# =============================================================================================
# 4. Convertir des volumes et des contenances (5-051, 5-129)
# =============================================================================================

ajouter('13-C8-carte-unites-de-volume', modele(
    'Cours : les unités de volume', N_CON, '5-051',
    [carte_v(r"Comment passe-t-on d'une **unité de volume** à la suivante ($\unit{m^3}$, $\unit{dm^3}$,"
             r" $\unit{cm^3}$) ?",
             [r"$1~\unit{dm} = 10~\unit{cm}$, donc un cube de $1~\unit{dm}$ d'arête contient"
              r" $10 \times 10 \times 10 = 1\,000$ cubes de $1~\unit{cm}$ d'arête.",
              r"$1~\unit{dm^3} = 1\,000~\unit{cm^3}$ et $1~\unit{m^3} = 1\,000~\unit{dm^3}$.",
              r"Vers l'unité voisine plus **petite**, on **multiplie** par $1\,000$ ; vers l'unité voisine plus"
              r" **grande**, on **divise** par $1\,000$.",
              r"À ne pas confondre : $10$ pour les longueurs, $100$ pour les aires, $1\,000$ pour les volumes."],
             r"Combien de cubes de $1~\unit{cm}$ d'arête dans un cube de $1~\unit{dm}$ d'arête ?")],
    [], "Carte de cours : 1 m³ = 1 000 dm³, 1 dm³ = 1 000 cm³, parce que 10 × 10 × 10 = 1 000", 'course', carte=True,
    delay=30))

ajouter('14-C9-carte-volume-et-contenance', modele(
    'Cours : volume et contenance', N_CON, '5-129',
    [carte_v(r"Quel lien y a-t-il entre les **litres** et les **unités de volume** ?",
             [r"$1~\unit{L} = 1~\unit{dm^3}$ : un litre remplit un cube de $1~\unit{dm}$ d'arête.",
              r"$1~\unit{mL} = 1~\unit{cm^3}$, car $1~\unit{L} = 1\,000~\unit{mL}$ et"
              r" $1~\unit{dm^3} = 1\,000~\unit{cm^3}$.",
              r"$1~\unit{m^3} = 1\,000~\unit{L}$, car $1~\unit{m^3} = 1\,000~\unit{dm^3}$.",
              r"Entre unités de contenance voisines ($\unit{L}$, $\unit{dL}$, $\unit{cL}$, $\unit{mL}$), on multiplie ou"
              r" on divise par $10$."],
             r"Quelle est l'arête du cube qui contient exactement un litre ?")],
    [], "Carte de cours : 1 L = 1 dm³, 1 mL = 1 cm³, 1 m³ = 1 000 L ; facteur 10 entre L, dL, cL, mL", 'course',
    carte=True, delay=30))

v, s = vf([
    (r"$1~\unit{m^3} = 100~\unit{dm^3}$", False,
     [r"Un cube de $1~\unit{m}$ d'arête contient $10 \times 10 \times 10$ cubes de $1~\unit{dm}$ d'arête :"
      r" $1~\unit{m^3} = 1\,000~\unit{dm^3}$.",
      r"$100$ est le facteur des **aires** : $1~\unit{m^2} = 100~\unit{dm^2}$."],
     r"Combien de cubes de $1~\unit{dm}$ d'arête dans un cube de $1~\unit{m}$ d'arête ?"),
    (r"Une boîte cubique de $1~\unit{dm}$ d'arête contient exactement $1$ litre.", True,
     [r"Le volume de cette boîte est $1~\unit{dm^3}$, et $1~\unit{dm^3} = 1~\unit{L}$."],
     r"Quel est le volume de cette boîte, en $\unit{dm^3}$ ?"),
    (r"Une cuve de ${{n}}~\unit{m^3}$ peut contenir ${{n}}\,000~\unit{L}$ d'eau.", True,
     [r"$1~\unit{m^3} = 1\,000~\unit{dm^3} = 1\,000~\unit{L}$, donc ${{n}}~\unit{m^3} = {{n}}\,000~\unit{L}$."],
     r"Combien de $\unit{dm^3}$ dans $1~\unit{m^3}$ ?", [('n', '2..9')], {'n': 3}),
    (r"$1~\unit{cL} = 1~\unit{cm^3}$", False,
     [r"C'est le **millilitre** qui vaut $1~\unit{cm^3}$.",
      r"$1~\unit{cL} = 10~\unit{mL} = 10~\unit{cm^3}$."],
     r"Quelle unité de contenance tient dans un cube de $1~\unit{cm}$ d'arête ?")])
ajouter('15-C10-vrai-faux-volumes-contenances', modele(
    'Cours : vrai ou faux sur les volumes et les contenances', N_CON, '5-129', v, s,
    "Vrai ou faux : 1 m³ = 100 dm³ (faux) ; 1 dm³ contient 1 L ; n m³ = n 000 L ; 1 cL = 1 cm³ (faux)", 'course'))

ajouter('16-M4-methode-convertir', modele(
    'Méthode : convertir un volume ou une contenance', N_CON, '5-129',
    [choix(r"Pour convertir des $\unit{dm^3}$ en $\unit{cm^3}$, on…",
           r"multiplie par $1\,000$",
           [r"divise par $1\,000$", r"multiplie par $100$", r"multiplie par $10$"],
           [r"Le $\unit{cm^3}$ est plus petit que le $\unit{dm^3}$ : il en faut **plus**, donc on multiplie.",
            r"Pour les volumes, le facteur est $10 \times 10 \times 10 = 1\,000$ ; $10$ est celui des longueurs, $100$"
            r" celui des aires."],
           r"L'unité d'arrivée est-elle plus petite ou plus grande ? En faut-il plus ou moins ?"),
     choix(r"Pour convertir des $\unit{cm^3}$ en $\unit{m^3}$, on…",
           r"divise par $1\,000$, puis encore par $1\,000$",
           [r"divise par $1\,000$, une seule fois", r"divise par $100$, puis encore par $100$",
            r"multiplie par $1\,000$, puis encore par $1\,000$"],
           [r"On passe par les $\unit{dm^3}$ : de $\unit{cm^3}$ à $\unit{dm^3}$ on divise par $1\,000$, puis de"
            r" $\unit{dm^3}$ à $\unit{m^3}$ encore par $1\,000$.",
            r"L'unité d'arrivée est plus grande : il en faut **moins**, donc on divise."],
           r"Quelle unité y a-t-il entre le $\unit{cm^3}$ et le $\unit{m^3}$ ?"),
     ranger(r"On veut écrire $750~\unit{cm^3}$ en $\unit{cL}$. Range les étapes dans l'ordre.",
            [r"Se rappeler que $1~\unit{cm^3} = 1~\unit{mL}$",
             r"Écrire le volume en millilitres : $750~\unit{cm^3} = 750~\unit{mL}$",
             r"Se rappeler que $10~\unit{mL} = 1~\unit{cL}$, et diviser par $10$",
             r"Conclure : $750~\unit{cm^3} = 75~\unit{cL}$"],
            [r"On passe du volume à la contenance par $1~\unit{cm^3} = 1~\unit{mL}$, puis on convertit entre unités de"
             r" contenance : $750 \div 10 = 75$."],
            r"Quelle unité de contenance correspond au $\unit{cm^3}$ ?")],
    specs_choix(0, 'Multiplier par 1 000', ['diviser', 'facteur 100', 'facteur 10'])
    + specs_choix(1, 'Diviser deux fois par 1 000', ['une seule fois', 'facteur des aires', 'multiplier']),
    "Choisir l'opération et le facteur (dm³ → cm³, cm³ → m³) ; ranger les étapes de cm³ à cL", 'method', delay=40))

P2 = '17-P2-combien-de-litres'
ajouter(P2, modele(
    'Problème : combien de litres ?', N_CON, '5-129',
    [saisie("Un aquarium a la forme d'un pavé droit. On le remplit entièrement.\n\n"
            + solide('pave {{L}} {{l}} {{h}}', 'cotes: cm')
            + "\n\nIl contient $?~\\unit{L}$ d'eau.",
            ['L*l*h/1000'],
            [r"${{L}}~\unit{cm} = {{a}}~\unit{dm}$, ${{l}}~\unit{cm} = {{b}}~\unit{dm}$ et"
             r" ${{h}}~\unit{cm} = {{c}}~\unit{dm}$.",
             r"Volume : ${{a}} \times {{b}} \times {{c}} = {{eval:a*b*c}}~\unit{dm^3}$.",
             r"$1~\unit{dm^3} = 1~\unit{L}$ : l'aquarium contient $" + PRIM + r"{{{eval:a*b*c}}}~\unit{L}$."],
            r"$1~\unit{L} = 1~\unit{dm^3}$ : et si tu écrivais les longueurs en $\unit{dm}$ ?",
            [('a', '5..9'), ('b', '2..4'), ('c', '3..5'), ('L', 'eval:10*a'), ('l', 'eval:10*b'), ('h', 'eval:10*c')]),
     saisie("Un petit bassin a la forme d'un pavé droit de ${{a}}~\\unit{m}$ de long, ${{b}}~\\unit{m}$ de large et"
            " ${{eval:c/10;d}}~\\unit{m}$ de profondeur. On le remplit entièrement.\n\nIl contient $?~\\unit{L}$ d'eau.",
            ['100*a*b*c'],
            [r"Volume : ${{a}} \times {{b}} \times {{eval:c/10;d}} = {{eval:a*b*c/10;d}}~\unit{m^3}$.",
             r"$1~\unit{m^3} = 1\,000~\unit{L}$ : ${{eval:a*b*c/10;d}} \times 1\,000 = " + PRIM
             + r"{{{eval:100*a*b*c}}}$, en litres."],
            r"Calcule d'abord le volume en $\unit{m^3}$. Combien de litres dans $1~\unit{m^3}$ ?",
            [('a', '3..5'), ('b', '2..3'), ('c', '3..6')]),
     saisie("Une citerne contient ${{v}}~\\unit{m^3}$ d'eau de pluie. On la vide avec un arrosoir de $10~\\unit{L}$, plein"
            " à chaque fois.\n\nOn peut remplir l'arrosoir $?$ fois.",
            ['100*v'],
            [r"${{v}}~\unit{m^3} = {{v}} \times 1\,000~\unit{L} = {{v}}\,000~\unit{L}$.",
             r"${{v}}\,000 \div 10 = " + PRIM + r"{{{eval:100*v}}}$ fois."],
            r"Écris d'abord la quantité d'eau en litres.", [('v', '2..9')])],
    [], "Un volume, puis des litres : aquarium en cm, bassin en m, citerne en m³ vidée par un arrosoir de 10 L",
    delay=90))
T = [{'a': a, 'b': b, 'c': c, 'L': 10 * a, 'l': 10 * b, 'h': 10 * c} for a in R(5, 9) for b in R(2, 4) for c in R(3, 5)]
CASES.append((P2, 0, 0, T, 'L*l*h/1000', [
    ('cm³ recopiés', 'L*l*h', r"C'est le volume en centimètres cubes : il faut $1\,000~\unit{cm^3}$ pour faire un"
     r" litre.", None),
    ('Divisé par 100', 'L*l*h/100', r"Tu as divisé par 100, comme pour des aires : $1~\unit{L} = 1\,000~\unit{cm^3}$.",
     None),
    ('Divisé par 10', 'L*l*h/10', r"Tu as divisé par 10, comme pour des longueurs : $1~\unit{L} = 1\,000~\unit{cm^3}$.",
     None)]))
T = [{'a': a, 'b': b, 'c': c} for a in R(3, 5) for b in R(2, 3) for c in R(3, 6)]
CASES.append((P2, 1, 0, T, '100*a*b*c', [
    ('m³ recopiés', 'a*b*c/10', r"C'est le volume en mètres cubes : écris-le en litres.", None),
    ('Multiplié par 100', '10*a*b*c', r"Tu as multiplié par 100, comme pour des aires : $1~\unit{m^3} = 1\,000~\unit{L}$.",
     None),
    ('Multiplié par 10', 'a*b*c', r"Tu as multiplié par 10, comme pour des longueurs : $1~\unit{m^3} = 1\,000~\unit{L}$.",
     None)]))
T = [{'v': x} for x in R(2, 9)]
CASES.append((P2, 2, 0, T, '100*v', [
    ('Nombre de litres', '1000*v', r"C'est le nombre de litres : combien d'arrosoirs de 10 litres cela fait-il ?", None),
    ('1 m³ pris pour 100 L', '10*v', r"Un mètre cube, c'est $1\,000$ litres, pas $100$.", None),
    ('Sans conversion', 'v/10', r"Tu as divisé des mètres cubes par des litres : écris d'abord la quantité d'eau en"
     r" litres.", None)]))

# =============================================================================================
# 5. Volume d'un prisme droit (5-108)
# =============================================================================================

ajouter('18-C11-carte-volume-prisme', modele(
    'Cours : le volume du prisme droit', N_PRI, '5-108',
    [carte_v("Comment calculer le volume d'un **prisme droit** ?\n\n" + solide('prisme triangle-rectangle 3 2 5',
                                                                                  'marquer: face devant'),
             [r"Volume $=$ **aire de la base** $\times$ **hauteur**.",
              r"La **base** est une des deux faces parallèles et superposables (ici, le triangle grisé). La **hauteur**"
              r" est la distance entre ces deux bases.",
              r"Un prisme peut être **couché** : sa base n'est pas forcément la face posée sur la table.",
              r"Exemple : base d'aire $3~\unit{cm^2}$ et hauteur $5~\unit{cm}$ : $3 \times 5 = 15$, soit"
              r" $15~\unit{cm^3}$."],
             r"Cherche d'abord les deux faces parallèles et superposables.")],
    [], "Carte de cours : aire de la base × hauteur ; la base d'un prisme couché ; un exemple", 'course', carte=True,
    delay=30))

v, s = vf([
    (r"La base d'un prisme droit est toujours la face sur laquelle il est posé.", False,
     [r"Un prisme peut être couché, comme une tente : il est alors posé sur une face latérale, un rectangle.",
      r"Ses **bases** sont les deux faces parallèles et superposables, ici les triangles de devant et de derrière."],
     r"Sur quelle face une tente est-elle posée ?"),
    (r"Deux prismes droits ont des bases de même aire et la même hauteur. Ils ont donc le même volume, même si leurs"
     r" bases n'ont pas la même forme.", True,
     [r"Volume $=$ aire de la base $\times$ hauteur : seules ces deux grandeurs comptent, pas la forme de la base."],
     r"De quoi dépend le volume d'un prisme droit ?"),
    ("Un prisme droit de hauteur ${{h}}~\\unit{cm}$ a pour base un triangle rectangle dont les côtés de l'angle droit"
     " mesurent ${{a}}~\\unit{cm}$ et ${{b}}~\\unit{cm}$.\n\nSon volume est ${{a}} \\times {{b}} \\times {{h}}$, en"
     " $\\unit{cm^3}$.", False,
     [r"${{a}} \times {{b}}$ est l'aire d'un rectangle ; le triangle rectangle en est la **moitié**.",
      r"Le volume est donc $\dfrac{{{a}} \times {{b}}}{2} \times {{h}}$."],
     r"Quelle est l'aire de la base ?", [('a', '3..5'), ('b', '6..8'), ('h', '9..12')], {'a': 3, 'b': 6, 'h': 10})])
ajouter('19-C12-vrai-faux-volume-prisme', modele(
    "Cours : vrai ou faux sur le volume d'un prisme droit", N_PRI, '5-108', v, s,
    "Vrai ou faux : la base est la face posée (faux) ; même aire de base et même hauteur ; base triangle rectangle sans"
    " la moitié (faux)", 'course'))

ajouter('20-M5-methode-volume-prisme', modele(
    "Méthode : volume d'un prisme droit", N_PRI, '5-108',
    [ranger(r"On calcule le volume d'un prisme droit à base triangulaire. Range les étapes dans l'ordre.",
            [r"Repérer les deux bases : les triangles parallèles et superposables",
             r"Calculer l'aire d'un de ces triangles",
             r"Multiplier cette aire par la hauteur du prisme : la distance entre les deux triangles",
             r"Écrire le résultat avec une unité de volume"],
            [r"On repère d'abord la base, on calcule son aire, puis on multiplie : volume $=$ aire de la base $\times$"
             r" hauteur. Des $\unit{cm^2}$ multipliés par des $\unit{cm}$ donnent des $\unit{cm^3}$."],
            r"De quelles faces a-t-on besoin en premier ?"),
     choix("Une tente a la forme d'un prisme droit couché : le triangle de l'entrée a une base de ${{b}}~\\unit{m}$ et"
           " une hauteur de ${{h}}~\\unit{m}$, et la tente mesure ${{L}}~\\unit{m}$ de long.\n\n"
           + solide('prisme triangle {{b}} {{h}} {{L}}', 'cotes: m')
           + "\n\nDans la formule « aire de la base $\\times$ hauteur », la hauteur du prisme est…",
           r'${{L}}~\unit{m}$, la longueur de la tente',
           [r"${{h}}~\unit{m}$, la hauteur du triangle de l'entrée", r'${{b}}~\unit{m}$, la largeur de la tente',
            r'${{eval:h+L}}~\unit{m}$, la somme de la hauteur et de la longueur'],
           [r"Les bases du prisme sont les deux triangles, à l'entrée et au fond. La hauteur du prisme est la distance"
            r" entre eux : ${{L}}~\unit{m}$.",
            r"${{h}}~\unit{m}$ est la hauteur du **triangle** : elle sert à calculer l'aire de la base."],
           r"Où sont les deux bases du prisme ? Quelle distance les sépare ?",
           [('b', '3'), ('h', '2'), ('L', '4..6')])],
    specs_choix(1, 'La longueur de la tente', ['hauteur du triangle', 'largeur', 'somme'],
                {'b': 3, 'h': 2, 'L': 5}),
    "Étapes à ranger ; sur une tente couchée, choisir la longueur qui est la hauteur du prisme", 'method', delay=40))

P3 = '21-P3-tente-rampe-abreuvoir'
ajouter(P3, modele(
    'Problème : tente, rampe et abreuvoir', N_PRI, '5-108',
    [saisie("Une tente a la forme d'un prisme droit couché. Le triangle de l'entrée a une base de ${{b}}~\\unit{m}$ et une"
            " hauteur de ${{h}}~\\unit{m}$. La tente mesure ${{L}}~\\unit{m}$ de long.\n\n"
            + solide('prisme triangle {{b}} {{h}} {{L}}', 'cotes: m')
            + "\n\nLe volume de la tente est $?~\\unit{m^3}$.",
            ['b*h/2*L'],
            [REGLE_PRISME + r" La base est le triangle de l'entrée.",
             r"Aire du triangle : $\dfrac{{{b}} \times {{h}}}{2} = {{eval:b*h/2;d}}~\unit{m^2}$.",
             r"Volume : ${{eval:b*h/2;d}} \times {{L}} = " + PRIM + r"{{{eval:b*h/2*L;d}}}~\unit{m^3}$."],
            r"La base du prisme est le triangle de l'entrée : quelle est son aire ?",
            [('b', '3..4'), ('h', '2..3'), ('L', '4..7')], ['b>h']),
     saisie("On coule une rampe en béton. Vue de côté, c'est un triangle rectangle : ${{a}}~\\unit{dm}$ de long au sol,"
            " ${{h}}~\\unit{dm}$ de haut, et une pente de ${{p}}~\\unit{dm}$. La rampe mesure ${{l}}~\\unit{dm}$ de large."
            "\n\n" + solide('prisme triangle-rectangle {{a}} {{h}} {{l}}')
            + "\n\nIl faut $?~\\unit{dm^3}$ de béton.",
            ['a*h/2*l'],
            [REGLE_PRISME + r" La base est le triangle rectangle ; la hauteur du prisme est la largeur de la rampe.",
             r"Les côtés de l'angle droit mesurent ${{a}}~\unit{dm}$ et ${{h}}~\unit{dm}$ :"
             r" $\dfrac{{{a}} \times {{h}}}{2} = {{eval:a*h/2}}~\unit{dm^2}$. La pente ne sert pas.",
             r"Volume : ${{eval:a*h/2}} \times {{l}} = " + PRIM + r"{{{eval:a*h/2*l}}}~\unit{dm^3}$."],
            r"Quels sont les deux côtés de l'angle droit ? L'une des longueurs données ne sert pas.",
            [('k', '1..2'), ('a', 'eval:12*k'), ('h', 'eval:5*k'), ('p', 'eval:13*k'), ('l', '8..15')]),
     saisie("Un abreuvoir a la forme d'un prisme droit couché. Vu de face, c'est un triangle de ${{b}}~\\unit{cm}$ de large"
            " et ${{h}}~\\unit{cm}$ de profondeur. L'abreuvoir mesure ${{L}}~\\unit{m}$ de long."
            "\n\nPlein, il contient $?~\\unit{L}$ d'eau.",
            ['b*h*L/20'],
            [r"On écrit tout en $\unit{dm}$, car $1~\unit{L} = 1~\unit{dm^3}$ : ${{eval:b/10}}~\unit{dm}$,"
             r" ${{eval:h/10}}~\unit{dm}$ et ${{eval:10*L}}~\unit{dm}$.",
             r"Aire du triangle : $\dfrac{{{eval:b/10}} \times {{eval:h/10}}}{2} = {{eval:b*h/200;d}}~\unit{dm^2}$.",
             r"Volume : ${{eval:b*h/200;d}} \times {{eval:10*L}} = {{eval:b*h*L/20}}~\unit{dm^3}$, soit $" + PRIM
             + r"{{{eval:b*h*L/20}}}~\unit{L}$."],
            r"$1~\unit{L} = 1~\unit{dm^3}$ : écris d'abord les trois longueurs en $\unit{dm}$.",
            [('u', '3..6'), ('w', '2..5'), ('b', 'eval:10*u'), ('h', 'eval:10*w'), ('L', '2..4')])],
    [], "Prismes couchés en situation : volume d'une tente, béton d'une rampe (longueur de la pente en trop), contenance"
    " d'un abreuvoir en litres", delay=90))
M_MOITIE = r"Tu as oublié la moitié : l'aire d'un triangle est base $\times$ hauteur $\div 2$."
T = [{'b': b, 'h': h, 'L': L} for b in R(3, 4) for h in R(2, 3) for L in R(4, 7) if b > h]
CASES.append((P3, 0, 0, T, 'b*h/2*L', [
    ('Moitié oubliée', 'b*h*L', M_MOITIE, None),
    ('Aire de la base seule', 'b*h/2', r"C'est l'aire du triangle : multiplie-la par la longueur de la tente.", None),
    ('Somme au lieu du produit', '(b+h)/2*L', r"Tu as additionné la base et la hauteur du triangle : pour une aire, on"
     r" les multiplie.", None)]))
T = [{'k': k, 'a': 12 * k, 'h': 5 * k, 'p': 13 * k, 'l': l} for k in R(1, 2) for l in R(8, 15)]
CASES.append((P3, 1, 0, T, 'a*h/2*l', [
    ('Moitié oubliée', 'a*h*l', M_MOITIE, None),
    ('Pente utilisée', 'p*h/2*l', r"Tu as utilisé la longueur de la pente : l'aire se calcule avec les deux côtés de"
     r" l'angle droit.", None),
    ('Aire de la base seule', 'a*h/2', r"C'est l'aire du triangle : multiplie-la par la largeur de la rampe.", None)]))
T = [{'u': u, 'w': w, 'b': 10 * u, 'h': 10 * w, 'L': L} for u in R(3, 6) for w in R(2, 5) for L in R(2, 4)]
CASES.append((P3, 2, 0, T, 'b*h*L/20', [
    ('Moitié oubliée', 'b*h*L/10', M_MOITIE, None),
    ('Mètres non convertis', 'b*h*L/2000', r"Les longueurs ne sont pas dans la même unité : l'abreuvoir est long de"
     r" plusieurs mètres, le triangle est en centimètres.", None),
    ('Divisé par 100', 'b*h*L/2', r"Tu as divisé des centimètres cubes par 100 : $1~\unit{L} = 1\,000~\unit{cm^3}$.",
     None)]))

# =============================================================================================
# 6. Aire d'un disque (5-052)
# =============================================================================================

FIG_DISQUE = ("```figure\nfenetre: -4 ; 4 ; -4 ; 4\ngrille: non\ndescription: Un disque de centre O et un rayon, noté R."
              "\n---\nO = point(0, 0, etiquette=\"bas\")\ncercle(O, rayon=3, couleur=\"noir\", epaisseur=2,"
              " remplissage=\"bleu\", opacite_fond=0.2)\nB = point(3, 0, visible=faux)\nsegment(O, B, couleur=\"rouge\","
              " epaisseur=2)\ntexte(1.5, 0.5, \"R\")\n```")
ajouter('22-C13-carte-aire-disque', modele(
    "Cours : l'aire d'un disque", N_DIS, '5-052',
    [carte_v("Comment calculer l'**aire** d'un disque de rayon $R$ ?\n\n" + FIG_DISQUE,
             [r"Aire $= \pi \times R \times R$, dans une unité d'aire ($\unit{cm^2}$, $\unit{m^2}$…).",
              r"À ne pas confondre avec le **périmètre**, $2 \times \pi \times R$, qui est une longueur.",
              r"Pour $R = 5~\unit{cm}$ : $\pi \times 5 \times 5 = 25\pi$. L'aire est $25\pi~\unit{cm^2}$ (valeur"
              r" **exacte**), environ $78{,}5~\unit{cm^2}$ avec $\pi \approx 3{,}14$ (valeur **approchée**).",
              r"Si on connaît le diamètre, on commence par le diviser par $2$."],
             r"Une aire se mesure en unités carrées : combien de longueurs multiplie-t-on ?")],
    [], "Carte de cours : π × R × R, à côté du périmètre 2 × π × R ; valeur exacte et valeur approchée", 'course',
    carte=True, delay=30))

v, s = vf([
    (r"L'aire d'un disque de rayon $R$ est $2 \times \pi \times R$.", False,
     [r"$2 \times \pi \times R$ est le **périmètre** du disque, une longueur.",
      r"L'aire est $\pi \times R \times R$."],
     r"Dans la formule d'une aire, combien de longueurs multiplie-t-on ?"),
    (r"L'aire exacte d'un disque de rayon ${{r}}~\unit{cm}$ est ${{eval:r*r}}\pi~\unit{cm^2}$.", True,
     [r"$\pi \times {{r}} \times {{r}} = {{eval:r*r}}\pi$ : la valeur exacte garde $\pi$."],
     r"Calcule rayon $\times$ rayon.", [('r', '3..9')], {'r': 3}),
    (r"Si on double le rayon d'un disque, son aire double.", False,
     [r"Le rayon intervient deux fois dans $\pi \times R \times R$ : l'aire est multipliée par $2 \times 2 = 4$.",
      r"Par exemple, un rayon de $3~\unit{cm}$ donne $9\pi~\unit{cm^2}$, un rayon de $6~\unit{cm}$ donne"
      r" $36\pi~\unit{cm^2}$."],
     r"Essaie avec un rayon de $1~\unit{cm}$, puis de $2~\unit{cm}$.")])
ajouter('23-C14-vrai-faux-aire-disque', modele(
    "Cours : vrai ou faux sur l'aire d'un disque", N_DIS, '5-052', v, s,
    "Vrai ou faux : 2 × π × R (faux) ; aire exacte r²π ; rayon doublé, aire doublée (faux : × 4)", 'course'))

ajouter('24-M6-methode-quel-calcul-disque', modele(
    'Méthode : quel calcul pour un disque ?', N_DIS, '5-052',
    [choix(r"On cherche l'aire d'un disque de **diamètre** ${{d}}~\unit{cm}$. On commence par…",
           r"calculer le rayon : ${{d}} \div 2$",
           [r"calculer $\pi \times {{d}} \times {{d}}$", r"calculer $\pi \times {{d}}$",
            r"calculer le rayon : ${{d}} \times 2$"],
           [r"L'aire est $\pi \times R \times R$ : il faut le **rayon**, la moitié du diamètre.",
            r"$\pi \times {{d}}$ est le périmètre du disque ; $\pi \times {{d}} \times {{d}}$ serait l'aire d'un disque"
            r" deux fois trop large."],
           r"Quelle longueur apparaît dans la formule de l'aire ?", [('r', '3..9'), ('d', 'eval:2*r')]),
     choix(r"Un jardinier veut {{if:g==0|semer du gazon sur tout un massif rond|poser une bordure tout autour d'un"
           r" massif rond}}, de rayon $R$. Pour savoir combien il lui en faut, il calcule…",
           r"{{if:g==0|l'aire du massif : $\pi \times R \times R$|le périmètre du massif : $2 \times \pi \times R$}}",
           [r"{{if:g==0|le périmètre du massif : $2 \times \pi \times R$|l'aire du massif : $\pi \times R \times R$}}",
            r"le diamètre du massif : $2 \times R$"],
           [r"{{if:g==0|Le gazon recouvre toute la surface : on cherche une **aire**.|La bordure fait le tour : on"
            r" cherche une longueur, le **périmètre**.}}",
            r"Périmètre : $2 \times \pi \times R$, avec une seule fois le rayon. Aire : $\pi \times R \times R$, avec deux"
            r" fois le rayon."],
           r"Faut-il recouvrir la surface, ou en faire le tour ?", [('g', '0..1')]),
     choix("Un disque de rayon ${{a}}~\\unit{cm}$ est percé, en son centre, d'un trou rond de rayon ${{b}}~\\unit{cm}$."
           " Pour calculer l'aire de la partie qui reste, on…",
           r"soustrait l'aire du petit disque à celle du grand",
           [r"calcule l'aire d'un disque de rayon ${{a}} - {{b}}$",
            r"additionne les aires des deux disques", r"soustrait le périmètre du trou à l'aire du grand disque"],
           [r"On enlève une aire à une aire :"
            r" $\pi \times {{a}} \times {{a}} - \pi \times {{b}} \times {{b}}$.",
            r"Un disque de rayon ${{a}} - {{b}}$ n'a pas la même aire que la partie qui reste."],
           r"Quelle surface a-t-on enlevée ?", [('a', '7..9'), ('b', '2..4')])],
    specs_choix(0, 'Le rayon d\'abord', ['diamètre pris pour rayon', 'périmètre', 'diamètre doublé'],
                {'r': 5})
    + specs_choix(1, 'Gazon : aire', ['périmètre', 'diamètre'], {'g': 0})
    + specs_choix(1, 'Bordure : périmètre', ['aire', 'diamètre'], {'g': 1})
    + specs_choix(2, 'Grand moins petit', ['rayon a − b', 'somme', 'périmètre retiré'], {'a': 8, 'b': 3}),
    "Choisir sans calculer : passer du diamètre au rayon ; aire ou périmètre ; disque percé", 'method', delay=30))


def fig_disques(R_, r_, desc):
    return ("```figure\nfenetre: {{eval:-" + R_ + "-1}} ; {{eval:" + R_ + "+1}} ; {{eval:-" + R_ + "-1}} ; {{eval:" + R_
            + "+1}}\ngrille: non\ndescription: " + desc + "\n---\nO = point(0, 0)\ncercle(O, rayon={{" + R_
            + "}}, couleur=\"noir\", epaisseur=2, remplissage=\"orange\", opacite_fond=0.3)\ncercle(O, rayon={{" + r_
            + "}}, couleur=\"noir\", epaisseur=2, remplissage=\"bleu\", opacite_fond=0.3)\n```")


P4 = '25-P4-pizzas-allee-massif'
ajouter(P4, modele(
    'Problème : pizzas, allée et massif', N_DIS, '5-052',
    [saisie("Une petite pizza a un diamètre de ${{d}}~\\unit{cm}$, une grande un diamètre de ${{eval:k*d}}~\\unit{cm}$."
            " Elles ont la même épaisseur.\n\nLa grande contient $?$ fois plus de pizza que la petite.",
            ['k*k'],
            [r"Le diamètre est multiplié par ${{k}}$, donc le rayon aussi.",
             r"Dans $\pi \times R \times R$, le rayon intervient deux fois : l'aire est multipliée par"
             r" ${{k}} \times {{k}} = " + PRIM + r"{{{eval:k*k}}}$."],
            r"Compare les aires des deux disques, pas leurs diamètres.", [('k', '2..3'), ('d', '10|12|14|15')]),
     saisie("Un bassin rond de rayon ${{r}}~\\unit{m}$ est entouré d'une allée de ${{w}}~\\unit{m}$ de large. " + PI
            + "\n\n" + fig_disques('g', 'r', "Un bassin rond, en bleu, entouré d'une allée circulaire, en orange.")
            + "\n\nL'aire de l'allée est $?~\\unit{m^2}$.",
            ['314*(g*g-r*r)/100'],
            [r"Bassin et allée réunis forment un disque de rayon ${{r}} + {{w}} = {{g}}~\unit{m}$, d'aire"
             r" $3{,}14 \times {{g}} \times {{g}} = {{eval:314*g*g/100;d}}~\unit{m^2}$.",
             r"Aire du bassin : $3{,}14 \times {{r}} \times {{r}} = {{eval:314*r*r/100;d}}~\unit{m^2}$.",
             r"Aire de l'allée : ${{eval:314*g*g/100;d}} - {{eval:314*r*r/100;d}} = " + PRIM
             + r"{{{eval:314*(g*g-r*r)/100;d}}}~\unit{m^2}$."],
            r"Quel est le rayon du grand disque formé par le bassin et l'allée ?",
            [('r', '2..6'), ('w', '1|3'), ('g', 'eval:r+w')]),
     saisie("Un jardin carré de ${{c}}~\\unit{m}$ de côté est couvert de gazon, sauf un massif de fleurs rond de"
            " ${{r}}~\\unit{m}$ de rayon. " + PI + "\n\nL'aire du gazon est $?~\\unit{m^2}$.",
            ['c*c-314*r*r/100'],
            [r"Aire du jardin : ${{c}} \times {{c}} = {{eval:c*c}}~\unit{m^2}$.",
             r"Aire du massif : $3{,}14 \times {{r}} \times {{r}} = {{eval:314*r*r/100;d}}~\unit{m^2}$.",
             r"Aire du gazon : ${{eval:c*c}} - {{eval:314*r*r/100;d}} = " + PRIM
             + r"{{{eval:c*c-314*r*r/100;d}}}~\unit{m^2}$."],
            r"Quelle surface faut-il enlever à celle du jardin ?", [('c', '12..20'), ('r', '3..5')], ['c>=4*r'])],
    [], "Aires de disques en situation : diamètre multiplié par 2 ou 3 ; allée autour d'un bassin ; gazon autour d'un"
    " massif rond (π ≈ 3,14)", delay=90))
T = [{'k': k, 'd': d} for k in R(2, 3) for d in (10, 12, 14, 15)]
CASES.append((P4, 0, 0, T, 'k*k', [
    ('Facteur du diamètre', 'k', r"C'est le diamètre qui est multiplié par {{k}} : compare les aires,"
     r" $\pi \times R \times R$.", None),
    ('Cube', 'k*k*k', r"Tu as utilisé trois fois le facteur : l'aire n'utilise que deux fois le rayon.", None),
    ('Double', '2*k', r"Tu as multiplié le facteur par 2 : le rayon intervient deux fois dans un produit, il faut"
     r" multiplier le facteur par lui-même.", ('k==2', 'k==2', 'k'))]))
T = [{'r': r, 'w': w, 'g': r + w} for r in R(2, 6) for w in (1, 3)]
CASES.append((P4, 1, 0, T, '314*(g*g-r*r)/100', [
    ('Grand disque entier', '314*g*g/100', r"C'est l'aire du bassin et de l'allée réunis : enlève celle du bassin.",
     None),
    ("Disque de rayon la largeur", '314*w*w/100', r"Tu as calculé l'aire d'un disque dont le rayon est la largeur de"
     r" l'allée : il faut soustraire l'aire du bassin à celle du grand disque.", None),
    ('Périmètres', '628*w/100', r"Tu as soustrait les périmètres : l'aire d'un disque est $\pi \times R \times R$.",
     None)]))
T = [{'c': c, 'r': r} for c in R(12, 20) for r in R(3, 5) if c >= 4 * r]
CASES.append((P4, 2, 0, T, 'c*c-314*r*r/100', [
    ('Massif ajouté', 'c*c+314*r*r/100', r"Tu as ajouté l'aire du massif : il n'y a pas de gazon à cet endroit,"
     r" enlève-la.", None),
    ('Périmètre retiré', 'c*c-628*r/100', r"Tu as enlevé le périmètre du massif : enlève son aire,"
     r" $\pi \times R \times R$.", None),
    ('Diamètre pour rayon', 'c*c-1256*r*r/100', r"Tu as pris le diamètre pour calculer l'aire du massif : la formule"
     r" utilise le rayon.", None)]))

# =============================================================================================
# 7. Volume d'un cylindre (5-053)
# =============================================================================================

ajouter('26-C15-carte-volume-cylindre', modele(
    'Cours : le volume du cylindre', N_PRI, '5-053',
    [carte_v("Comment calculer le volume d'un **cylindre** de rayon $R$ et de hauteur $h$ ?\n\n"
             + solide('cylindre 2 4'),
             [r"Comme pour un prisme droit : volume $=$ **aire de la base** $\times$ **hauteur**.",
              r"La base est un disque : volume $= \pi \times R \times R \times h$.",
              r"Pour $R = 2~\unit{cm}$ et $h = 5~\unit{cm}$ : $\pi \times 2 \times 2 \times 5 = 20\pi$. Le volume est"
              r" $20\pi~\unit{cm^3}$, environ $62{,}8~\unit{cm^3}$ avec $\pi \approx 3{,}14$.",
              r"Si on connaît le diamètre, on commence par le diviser par $2$."],
             r"Quelle est la forme de la base ? Comment calcule-t-on son aire ?")],
    [], "Carte de cours : aire de la base × hauteur = π × R × R × h, avec un exemple", 'course', carte=True, delay=30))

v, s = vf([
    (r"Si on double la hauteur d'un cylindre, sans changer son rayon, son volume double.", True,
     [r"Volume $=$ aire de la base $\times$ hauteur : la hauteur intervient une seule fois, le volume est multiplié par"
      r" $2$."],
     r"Imagine deux cylindres identiques posés l'un sur l'autre."),
    (r"Si on double le rayon d'un cylindre, sans changer sa hauteur, son volume double.", False,
     [r"Le rayon intervient **deux fois** dans $\pi \times R \times R \times h$ : le volume est multiplié par"
      r" $2 \times 2 = 4$."],
     r"Combien de fois le rayon apparaît-il dans la formule ?"),
    (r"Pour calculer le volume d'un cylindre, on calcule $\pi \times$ diamètre $\times$ hauteur.", False,
     [r"$\pi \times$ diamètre est le **périmètre** de la base : multiplié par la hauteur, il donne l'aire de la surface"
      r" qui s'enroule.",
      r"Le volume est l'**aire** de la base multipliée par la hauteur : $\pi \times R \times R \times h$."],
     r"Que représente $\pi \times$ diamètre pour la base ?")])
ajouter('27-C16-vrai-faux-volume-cylindre', modele(
    "Cours : vrai ou faux sur le volume d'un cylindre", N_PRI, '5-053', v, s,
    "Vrai ou faux : hauteur doublée, volume doublé ; rayon doublé, volume doublé (faux : × 4) ; π × diamètre × hauteur"
    " (faux)", 'course'))

ajouter('28-M7-methode-volume-cylindre', modele(
    "Méthode : volume d'un cylindre", N_PRI, '5-053',
    [ranger(r"On connaît le diamètre et la hauteur d'un cylindre, et on cherche son volume. Range les étapes dans"
            r" l'ordre.",
            [r"Diviser le diamètre par $2$ pour obtenir le rayon",
             r"Multiplier le rayon par lui-même",
             r"Multiplier par $\pi$ : on obtient l'aire de la base",
             r"Multiplier l'aire de la base par la hauteur"],
            [r"Du diamètre au rayon, puis $\pi \times R \times R$, l'aire de la base, et enfin aire de la base $\times$"
             r" hauteur."],
            r"Quelle longueur faut-il connaître pour calculer l'aire d'un disque ?"),
     choix(r"Un cylindre a pour rayon ${{r}}~\unit{cm}$ et pour hauteur ${{h}}~\unit{cm}$. Son volume, en"
           r" $\unit{cm^3}$, se calcule par…",
           r'$\pi \times {{r}} \times {{r}} \times {{h}}$',
           [r'$2 \times \pi \times {{r}} \times {{h}}$', r'$\pi \times {{r}} \times {{h}} \times {{h}}$',
            r'$\pi \times {{r}} \times {{h}}$'],
           [r"Aire de la base : $\pi \times {{r}} \times {{r}}$. On la multiplie par la hauteur, ${{h}}$.",
            r"$2 \times \pi \times {{r}}$ est le périmètre de la base : $2 \times \pi \times {{r}} \times {{h}}$ est une"
            r" aire, pas un volume."],
           r"Écris d'abord l'aire de la base.", [('r', '3..6'), ('h', '7..12')])],
    specs_choix(1, 'Aire de la base × hauteur', ['périmètre × hauteur', 'hauteur au carré', 'un seul rayon'],
                {'r': 4, 'h': 10}),
    "Étapes à ranger à partir du diamètre ; choisir le calcul du volume", 'method', delay=40))

P5 = '29-P5-canette-citerne-verres'
ajouter(P5, modele(
    'Problème : canette, citerne et verres', N_PRI, '5-053',
    [saisie("Une canette a la forme d'un cylindre de ${{d}}~\\unit{cm}$ de diamètre et ${{h}}~\\unit{cm}$ de haut. " + PI
            + "\n\nElle peut contenir $?~\\unit{mL}$.",
            ['314*r*r*h/100'],
            [r"Rayon : ${{d}} \div 2 = {{r}}~\unit{cm}$.",
             r"Volume : $3{,}14 \times {{r}} \times {{r}} \times {{h}} = {{eval:314*r*r*h/100;d}}~\unit{cm^3}$.",
             r"$1~\unit{cm^3} = 1~\unit{mL}$ : elle peut contenir $" + PRIM
             + r"{{{eval:314*r*r*h/100;d}}}~\unit{mL}$."],
            r"Le diamètre n'est pas le rayon. Et $1~\unit{cm^3}$, c'est combien de $\unit{mL}$ ?",
            [('r', '3..4'), ('d', 'eval:2*r'), ('h', '9..15')]),
     saisie("Une citerne a la forme d'un cylindre de ${{d}}~\\unit{m}$ de diamètre et ${{h}}~\\unit{m}$ de haut. " + PI
            + "\n\nElle peut contenir $?~\\unit{L}$.",
            ['785*d*d*h'],
            [r"Rayon : ${{d}} \div 2 = {{eval:d/2;d}}~\unit{m}$.",
             r"Volume : $3{,}14 \times {{eval:d/2;d}} \times {{eval:d/2;d}} \times {{h}} ="
             r" {{eval:785*d*d*h/1000;d}}~\unit{m^3}$.",
             r"$1~\unit{m^3} = 1\,000~\unit{L}$ : elle peut contenir $" + PRIM + r"{{{eval:785*d*d*h}}}~\unit{L}$."],
            r"Calcule le volume en $\unit{m^3}$. Combien de litres dans $1~\unit{m^3}$ ?",
            [('d', '1..2'), ('h', '1..3')]),
     saisie("Deux verres ont la forme de cylindres.\n\nLe verre A a un rayon de ${{r}}~\\unit{cm}$ et une hauteur de"
            " ${{h}}~\\unit{cm}$.\n\nLe verre B a un rayon de ${{q}}~\\unit{cm}$ et une hauteur de ${{k}}~\\unit{cm}$.\n\n"
            + PI + "\n\nLe volume du verre A est $?~\\unit{cm^3}$, celui du verre B est $?~\\unit{cm^3}$.\n\nCelui qui"
            " contient le plus est…\n\n```choix\nmelanger: non\n- le verre A\n- le verre B\n```",
            ['314*r*r*h/100', '314*q*q*k/100', '{{if:r*r*h>q*q*k|0|1}}'],
            [r"Verre A : $3{,}14 \times {{r}} \times {{r}} \times {{h}} = " + PRIM
             + r"{{{eval:314*r*r*h/100;d}}}~\unit{cm^3}$.",
             r"Verre B : $3{,}14 \times {{q}} \times {{q}} \times {{k}} = " + PRIM
             + r"{{{eval:314*q*q*k/100;d}}}~\unit{cm^3}$.",
             r"C'est {{if:r*r*h>q*q*k|le verre A|le verre B}} qui contient le plus. Dans le calcul, le rayon"
             r" compte deux fois, la hauteur une seule."],
            r"Calcule les deux volumes avant de comparer : le plus haut n'est pas toujours celui qui contient le plus.",
            [('r', '3'), ('h', '12..16'), ('q', '4..5'), ('k', '5..8')], ['r*r*h!=q*q*k'])],
    [], "Cylindres en situation (π ≈ 3,14) : canette en mL, citerne en m et en litres, deux verres à comparer",
    delay=120))
M_CARRE = r"Tu n'as multiplié qu'une fois par le rayon : l'aire de la base est $\pi \times R \times R$."
M_LATERAL = (r"Tu as calculé $2 \times \pi \times R \times h$ : c'est le périmètre de la base multiplié par la hauteur. Prends"
             r" l'aire de la base.")
M_DIAM = r"Tu as pris le diamètre pour le rayon : le rayon est la moitié du diamètre."


def e_cyl(r, h, avec_diam=M_DIAM):
    return [('Diamètre pour rayon', f'1256*{r}*{r}*{h}/100', avec_diam, None),
            ('Un seul rayon', f'314*{r}*{h}/100', M_CARRE, None),
            ('Périmètre de la base', f'628*{r}*{h}/100', M_LATERAL, None)]


T = [{'r': r, 'd': 2 * r, 'h': h} for r in R(3, 4) for h in R(9, 15)]
CASES.append((P5, 0, 0, T, '314*r*r*h/100', e_cyl('r', 'h')))
T = [{'d': d, 'h': h} for d in R(1, 2) for h in R(1, 3)]
CASES.append((P5, 1, 0, T, '785*d*d*h', [
    ('m³ recopiés', '785*d*d*h/1000', r"C'est le volume en mètres cubes : écris-le en litres.", None),
    ('Multiplié par 100', '785*d*d*h/10', r"Tu as multiplié par 100, comme pour des aires : $1~\unit{m^3} = 1\,000~\unit{L}$.",
     None),
    ('Diamètre pour rayon', '3140*d*d*h', M_DIAM, None)]))
M_DIAM2 = r"Tu as utilisé le diamètre : c'est le rayon, déjà donné, qui entre dans la formule."
T = [{'r': 3, 'h': h, 'q': q, 'k': k} for h in R(12, 16) for q in R(4, 5) for k in R(5, 8) if 9 * h != q * q * k]
CASES.append((P5, 2, 0, T, '314*r*r*h/100', e_cyl('r', 'h', M_DIAM2)))
CASES.append((P5, 2, 1, T, '314*q*q*k/100', e_cyl('q', 'k', M_DIAM2)))

# Ordre affiché des étapes à ranger sous le tirage des specs (ranger-attendus.ts), par variation.
ORDRE = ['3', '0', '1', '2']
ORDRES = {'M1': {0: ORDRE}, 'M4': {2: ORDRE}, 'M5': {0: ORDRE}, 'M7': {0: ORDRE}}


# =============================================================================================
# Vérification sur tous les tirages, puis écriture des erreurs et de leurs specs
# =============================================================================================

def ev(expr, t):
    return Fr(eval(expr, {'__builtins__': {}}, {k: Fr(x) for k, x in t.items()}))


def val_err(x, t):
    """Valeur de l'erreur, et True si la garde l'a remplacée."""
    if x[3] and eval(x[3][0], {'__builtins__': {}}, dict(t)):
        return ev(x[3][2], t), True
    return ev(x[1], t), False


def verifier_cases():
    soucis = 0
    for nom, vi, ci, ts, juste, errs in CASES:
        gardes = 0
        for t in ts:
            j, vals = ev(juste, t), []
            for x in errs:
                w, garde = val_err(x, t)
                gardes += garde
                if w == j or w <= 0 or (w in vals) != garde or fini(w) is None:
                    soucis += 1
                    if soucis < 20:
                        print('SOUCI', nom, vi, ci, x[0], t, j, w, vals)
                vals.append(w)
            if j >= 10000 or fini(j) is None:
                soucis += 1
                print('SOUCI réponse', nom, vi, ci, t, j)
        print(f'  {nom} v{vi} case {ci} : {len(ts)} tirages, {gardes} gardes')
    print('soucis :', soucis)
    return soucis


def fini(q):
    """Écriture décimale à virgule, ou None si elle ne finit pas en 6 chiffres."""
    n = q * 10 ** 6
    if n.denominator != 1:
        return None
    x = f'{int(n) / 10 ** 6:.6f}'.rstrip('0').rstrip('.')
    return x.replace('.', ',')


def gabarit(x):
    if x[3]:
        return '{{if:' + x[3][1] + '|' + val(x[3][2]) + '|' + val(x[1]) + '}}'
    return val(x[1])


def poser_erreurs():
    for nom, mod in MODELES:
        specs = []
        for vi, v in enumerate(mod['variations']):
            cas = [c for c in CASES if c[0] == nom and c[1] == vi]
            if not cas:
                continue
            t = next(t for t in cas[0][3][len(cas[0][3]) // 2:] + cas[0][3]
                     if not any(val_err(x, t)[1] for c in cas for x in c[5]))
            justes = [None] * len(v['blanks'])
            for c in cas:
                justes[c[2]] = fini(ev(c[4], t))
            if justes[-1] is None:   # P5 v2 : le verre qui contient le plus
                justes[-1] = '0' if t['r'] ** 2 * t['h'] > t['q'] ** 2 * t['k'] else '1'
            var = {x['name']: t[x['name']] for x in v['variables'] if not x['expression'].startswith('eval:')}
            specs.append(spec('Juste', vi, justes, 'correct', var))
            for (_, _, ci, _, _, errs) in cas:
                v['blanks'][ci]['expectedErrors'] = [erreur(gabarit(x), x[2], x[0]) for x in errs]
                for x in errs:
                    rep = list(justes)
                    rep[ci] = fini(ev(x[1], t))
                    specs.append(spec('Erreur : ' + x[0] + f' (case {ci + 1})', vi, rep, 'incorrect', var,
                                      MESSAGES.get((nom, vi, ci, x[0]), resoudre(x[2], t))))
        if specs:
            mod['testSpecs'] = specs + mod['testSpecs']


def resoudre(message, t):
    for k, x in t.items():
        message = message.replace('{{' + k + '}}', str(x))
    return message


MESSAGES = {}   # (nom, vi, case, label) -> message « obtenu » du juge, s'il réécrit le message


def poser_specs_ranger():
    for nom, mod in MODELES:
        for vi, ordre in sorted(ORDRES.get(nom.split('-')[1], {}).items()):
            if ordre:
                mod['testSpecs'] = specs_ranger(vi, ordre) + mod['testSpecs']


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(dossier, nom, mod):
    mod = sans_barre(mod)
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.join(dossier, nom + '.json')
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            mod = {'id': ancien['id'], **mod}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(mod, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    if verifier_cases():
        sys.exit(1)
    if '--verifier' in sys.argv:
        sys.exit(0)
    poser_erreurs()
    poser_specs_ranger()
    for nom, mod in MODELES:
        ecrire(sys.argv[1], nom, mod)
    print(len(MODELES), 'modèles écrits dans', sys.argv[1])
