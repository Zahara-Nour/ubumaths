"""Écrit les 18 modèles neufs du chantier series-4e-espace (4e, « Construire en pointe : pyramides et cônes ») dans le
dossier donné (scripts/questions/4e-series-espace).

Phase 0 validée par David le 2026-12-23 : docs/archive/wip/series-4e-espace-progress.md, section « Lot des modèles : phase 0 ».

Formes (comme le lot series-5e-volumes) : Cours = cartes à retourner (`courseCard`) et vrai/faux (`melanger: non`,
Vrai = 0, Faux = 1), intention `course` ; Méthodes = choix SIMPLE sans calcul (bonne proposition écrite en premier) ou
étapes à ranger, intention `method` ; A1 à A3, P1 et P2 = saisie, trois erreurs prévues par case, vérifiées sur TOUS les
tirages. Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Usage : python3 docs/wip/questions/series-4e-espace.py scripts/questions/4e-series-espace
        python3 docs/wip/questions/series-4e-espace.py --verifier
"""
import json
import os
import sys
from fractions import Fraction as Fr
from math import pi as PI_

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_PRO = 'Géométrie > Solides > propriétés'
N_PER = 'Géométrie > Solides > perspective cavalière'
N_VOL = 'Grandeurs et mesures > Volumes > pyramide et cône'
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
         'grades': ['4'], 'level': 1, 'delay': delay, 'status': 'draft', 'options': opts,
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


# Cases à écrire : (nom du modèle, variation, index de la case, tirages, expression juste,
# erreurs [(label, expression, message)]). Expressions : voir la section « Vérification ».
CASES = []


def solide(forme, *lignes):
    return '```solide\nforme: ' + forme + ''.join('\n' + x for x in lignes) + '\n```'


def patron(forme, *lignes):
    return '```patron\nsolide: ' + forme + ''.join('\n' + x for x in lignes) + '\n```'


def val(expr):
    """Gabarit d'une réponse juste : décimale exacte, coefficient de π, ou valeur arrondie."""
    if isinstance(expr, tuple):
        return '{{eval:' + expr[1] + '}}'
    if expr.startswith('pi:'):
        return '{{eval:' + expr[3:] + r'}}\pi'
    return '{{eval:' + expr + ';d}}'


def saisie(enonce, justes, steps, hint, variables, conditions=None):
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': val(j)} for j in justes],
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


REGLE_PYR = r"**Volume d'une pyramide** : $\dfrac{\text{aire de la base} \times \text{hauteur}}{3}$."
REGLE_CONE = r"**Volume d'un cône** : $\dfrac{\pi \times r^2 \times h}{3}$, où $r$ est le rayon de la base et $h$ la hauteur."
PYR_O = ('sommets: S A B C D', 'points: O centre ABCD')
PATRON_CONE = ("```figure\nfenetre: -4.5 ; 4.5 ; -7 ; 0.8\ngrille: non\n"
               "description: Une portion de disque de centre S et, au bout de son arc, un disque.\n---\n"
               "S = point(0, 0, etiquette=\"haut\")\n"
               "A = point(-3.236, -2.351, visible=faux)\nB = point(3.236, -2.351, visible=faux)\n"
               "O = point(0, -5.2, visible=faux)\n"
               "arc(S, rayon=4, debut=216, fin=324, couleur=\"noir\", epaisseur=2)\n"
               "segment(S, A, couleur=\"noir\", epaisseur=2)\nsegment(S, B, couleur=\"noir\", epaisseur=2)\n"
               "cercle(O, rayon=1.2, couleur=\"noir\", epaisseur=2)\n```")

# =============================================================================================
# 1. Pyramide et cône (4-027)
# =============================================================================================

ajouter('01-C1-carte-pyramide-et-cone', modele(
    'Cours : la pyramide et le cône de révolution', N_PRO, '4-027',
    [carte_v("À quoi reconnaît-on une **pyramide** ? Et un **cône de révolution** ?\n\n"
             + solide('pyramide carree 3 3.5', 'sommets: S A B C D') + '\n\n' + solide('cone 1.5 3.5', 'sommets: S O'),
             [r"Une **pyramide** a une **base**, qui est un polygone, et des **faces latérales** triangulaires qui se"
              r" rejoignent en un même point, le **sommet** de la pyramide.",
              r"Un **cône de révolution** a une base, qui est un **disque**, et une surface courbe qui monte jusqu'au"
              r" **sommet** du cône.",
              r"On obtient un cône de révolution en faisant tourner un triangle rectangle autour d'un côté de son"
              r" angle droit.",
              r"Une pyramide dont la base est un triangle s'appelle un **tétraèdre**."],
             r"Regarde la forme de la base, puis ce qui monte jusqu'à la pointe.")],
    [], "Carte de cours : base polygonale et faces latérales triangulaires ; base en disque et surface courbe ; le"
    " triangle rectangle qui tourne ; tétraèdre", 'course', carte=True, delay=30))

ajouter('02-C2-carte-hauteur', modele(
    "Cours : la hauteur d'une pyramide, d'un cône", N_PRO, '4-027',
    [carte_v("Qu'est-ce que la **hauteur** d'une pyramide ? Et celle d'un cône ?\n\n"
             + solide('pyramide carree 4 4', *PYR_O, 'segments: [SO], [OA]', 'angles-droits: SOA')
             + '\n\n' + solide('cone 2 4', 'sommets: S O'),
             [r"La **hauteur** est le segment qui part du sommet et qui est **perpendiculaire** à la base. On appelle"
              r" aussi hauteur la longueur de ce segment.",
              r"Dans un cône de révolution, elle arrive au **centre** du disque : c'est $[SO]$. Dans une pyramide"
              r" **régulière**, elle arrive au centre de la base.",
              r"À ne pas confondre, dans la pyramide, avec une **arête latérale**, comme $[SA]$.",
              r"À ne pas confondre, dans le cône, avec une **génératrice** : un segment qui joint le sommet à un point"
              r" du cercle de base."],
             r"Imagine un fil à plomb accroché au sommet.")],
    [], "Carte de cours : segment issu du sommet, perpendiculaire à la base ; ni arête latérale, ni génératrice",
    'course', carte=True, delay=30))

v, s = vf([
    (r"Quand un triangle rectangle tourne autour d'un côté de son angle droit, il décrit un cône de révolution.", True,
     [r"Le côté autour duquel il tourne devient la hauteur du cône, l'autre côté de l'angle droit devient le rayon de"
      r" la base."],
     r"Que dessine, en tournant, l'autre côté de l'angle droit ?"),
    (r"Une pyramide dont la base est un triangle s'appelle un tétraèdre.", True,
     [r"Elle a $4$ faces, toutes triangulaires : la base et les trois faces latérales."],
     r"Combien cette pyramide a-t-elle de faces ?"),
    ("$SABCD$ est une pyramide régulière de base $ABCD$.\n\n"
     + solide('pyramide carree 4 4', *PYR_O, 'segments: [SO]')
     + "\n\nL'arête $[SA]$ est la hauteur de cette pyramide.", False,
     [r"La hauteur part du sommet et est **perpendiculaire** à la base : ici, c'est $[SO]$.",
      r"$[SA]$ est une arête latérale : elle est penchée, donc plus longue que la hauteur."],
     r"Quel segment est perpendiculaire à la base ?"),
    (r"Une pyramide et un prisme droit qui ont la même base ont le même nombre de sommets.", False,
     [r"Le prisme a **deux** bases : avec une base carrée, il a $4 + 4 = 8$ sommets.",
      r"La pyramide n'a qu'une base et une pointe : avec une base carrée, elle a $4 + 1 = 5$ sommets."],
     r"Compare un cube et une pyramide à base carrée.")])
ajouter('03-C3-vrai-faux-pyramide-et-cone', modele(
    'Cours : vrai ou faux sur la pyramide et le cône', N_PRO, '4-027', v, s,
    "Vrai ou faux : triangle rectangle qui tourne ; tétraèdre ; arête latérale prise pour la hauteur (faux) ; autant de"
    " sommets que le prisme (faux)", 'course'))

# =============================================================================================
# 2. Dessins et patrons (4-028)
# =============================================================================================

ajouter('04-C4-carte-perspective', modele(
    'Cours : dessiner une pyramide, un cône en perspective cavalière', N_PER, '4-028',
    [carte_v("Comment dessine-t-on une **pyramide** ou un **cône** en perspective cavalière ?\n\n"
             + solide('pyramide carree 4 4', *PYR_O, 'segments: [SO]') + '\n\n' + solide('cone 2 4', 'sommets: S O'),
             [r"Une base **carrée ou rectangulaire**, posée à plat, se dessine comme un **parallélogramme**.",
              r"Un **disque** posé à plat se dessine comme un **ovale**.",
              r"La hauteur se dessine **verticale**, à partir du centre de la base si le solide est régulier.",
              r"On relie le sommet à la base ; ce que le solide cache est en **pointillés**."],
             r"Regarde comment la base est déformée, puis où se place le sommet.")],
    [], "Carte de cours : base carrée en parallélogramme, disque en ovale, hauteur verticale, arêtes cachées en"
    " pointillés", 'course', carte=True, delay=30))

ajouter('05-C5-carte-patron', modele(
    "Cours : le patron d'une pyramide, d'un cône", N_PER, '4-028',
    [carte_v("De quoi est formé le **patron** d'une pyramide ? Et celui d'un cône ?\n\n"
             + patron('pyramide carree 3 3') + '\n\n' + PATRON_CONE,
             [r"**Pyramide** : la base, et un **triangle** pour chaque côté de la base.",
              r"Deux côtés qui se collent quand on plie ont la même longueur : celle d'une arête latérale.",
              r"**Cône** : un **disque**, la base, et une **portion de disque**.",
              r"Le rayon de cette portion est la **génératrice** du cône. Son arc s'enroule autour de la base : il a la"
              r" même longueur que le cercle de base, $2 \times \pi \times r$."],
             r"Imagine que tu déplies chaque solide.")],
    [], "Carte de cours : la base et un triangle par côté ; un disque et une portion de disque (rayon : génératrice ;"
    " arc : cercle de base)", 'course', carte=True, delay=30))

v, s = vf([
    (r"En perspective cavalière, la base carrée d'une pyramide, posée à plat, est dessinée comme un parallélogramme.", True,
     [r"Deux de ses côtés partent vers l'arrière : ils sont dessinés en biais et plus courts. Les côtés opposés restent"
      r" parallèles."],
     r"Quelle forme prend, sur un dessin de cube, la face du dessous ?"),
    (r"Le patron d'une pyramide dont la base est un pentagone est formé d'un pentagone et de $5$ triangles.", True,
     [r"Il y a un triangle pour chaque côté de la base, et un pentagone a $5$ côtés."],
     r"Combien de faces latérales touchent la base ?"),
    (r"Le patron d'un cône est formé d'un disque et d'un triangle.", False,
     [r"La surface qui s'enroule autour du cône n'est pas un triangle : tous les points du cercle de base sont à la même"
      r" distance du sommet.",
      r"Une fois dépliée, c'est une **portion de disque**, dont le bord est un arc."],
     r"Tous les points du cercle de base sont-ils à la même distance du sommet ?"),
    (r"Sur le patron d'une pyramide régulière, la hauteur des triangles est égale à la hauteur de la pyramide.", False,
     [r"Une fois le patron plié, les triangles sont **penchés** : leur hauteur est plus longue que celle de la pyramide.",
      r"La hauteur de la pyramide est à l'intérieur du solide : elle ne se voit pas sur le patron."],
     r"Une fois le patron plié, les triangles sont-ils droits ou penchés ?")])
ajouter('06-C6-vrai-faux-dessins', modele(
    'Cours : vrai ou faux sur les dessins de pyramides et de cônes', N_PER, '4-028', v, s,
    "Vrai ou faux : base carrée en parallélogramme ; pentagone et 5 triangles ; un disque et un triangle pour le cône"
    " (faux) ; hauteur des triangles du patron (faux)", 'course'))

ajouter('07-M1-methode-dessin-et-patron', modele(
    'Méthode : dessiner une pyramide, préparer un patron', N_PER, '4-028',
    [ranger(r"On dessine en perspective cavalière une pyramide régulière à base carrée. Range les étapes dans l'ordre.",
            [r"Dessiner la base : un parallélogramme",
             r"Placer le centre de cette base, où ses diagonales se croisent",
             r"Tracer la hauteur, verticale, à partir de ce centre",
             r"Relier le haut de cette hauteur aux quatre sommets de la base"],
            [r"Le sommet se place au bout de la hauteur, la hauteur part du centre, et le centre se trouve grâce à la"
             r" base : on commence donc par la base."],
            r"De quoi a-t-on besoin pour savoir où placer le sommet ?"),
     choix("$SABCD$ est une pyramide régulière à base carrée, de hauteur $[SO]$.\n\n"
           + solide('pyramide carree 4 4', *PYR_O, 'segments: [SO], [OA]', 'angles-droits: SOA')
           + "\n\nSur son patron, deux côtés de chaque triangle se rejoignent au sommet. Ils ont pour longueur…",
           r"$SA$", [r"$SO$", r"$OA$", r"$AB$"],
           [r"Les triangles du patron sont les faces latérales, comme $SAB$ : leurs côtés sont $[SA]$, $[SB]$ et $[AB]$.",
            r"$[SA]$ et $[SB]$ se rejoignent au sommet $S$. $[SO]$ et $[OA]$ sont à l'intérieur du solide, et $[AB]$ est"
            r" un côté de la base."],
           r"Nomme une face latérale : quels sont ses trois côtés ?"),
     choix("Un cône de révolution a pour sommet $S$ ; $O$ est le centre de sa base et $M$ un point du cercle de"
           " base.\n\n" + solide('cone 2 4', 'sommets: S O')
           + "\n\nSur son patron, la portion de disque a pour rayon…",
           r"$SM$, la génératrice", [r"$SO$, la hauteur", r"$OM$, le rayon de la base", r"$2 \times OM$, le diamètre de la base"],
           [r"La portion de disque a pour centre $S$, et son arc vient se coller sur le cercle de base : son rayon est la"
            r" distance de $S$ à un point de ce cercle, $SM$.",
            r"$[SO]$ est à l'intérieur du cône : on ne le voit pas sur le patron."],
           r"Quelle distance sépare le sommet du bord de la base ?")],
    specs_choix(1, 'Arête latérale', ['hauteur', 'demi-diagonale', 'côté de la base'])
    + specs_choix(2, 'Génératrice', ['hauteur', 'rayon de la base', 'diamètre']),
    "Étapes à ranger pour dessiner une pyramide ; choisir la longueur utile à son patron, à celui d'un cône", 'method',
    delay=40))

A1 = '08-A1-patron-pyramide-ou-cone'
ajouter(A1, modele(
    "Patron d'une pyramide ou d'un cône", N_PER, '4-028',
    [saisie("Une pyramide régulière a pour base un carré de ${{a}}~\\unit{cm}$ de côté. Ses arêtes latérales mesurent"
            " ${{b}}~\\unit{cm}$. Voici son patron (le dessin n'est pas à l'échelle).\n\n" + patron('pyramide carree 3 3')
            + "\n\nLe contour de ce patron mesure $?~\\unit{cm}$.",
            ['8*b'],
            [r"Le contour passe par deux côtés de chacun des $4$ triangles : $8$ arêtes latérales.",
             r"$8 \times {{b}} = " + PRIM + r"{{{eval:8*b}}}~\unit{cm}$.",
             r"Les côtés du carré sont des plis : ils ne sont pas sur le contour."],
            r"Suis le bord du dessin avec le doigt : quels segments rencontres-tu ?",
            [('a', '3..8'), ('b', '6..12')], ['b>a']),
     saisie("Un cône de révolution a une base de rayon ${{r}}~\\unit{cm}$ et une génératrice de ${{g}}~\\unit{cm}$. Voici"
            " son patron (le dessin n'est pas à l'échelle).\n\n" + PATRON_CONE
            + "\n\nLa longueur exacte de l'arc de la portion de disque est $?~\\unit{cm}$.",
            ['pi:2*r'],
            [r"L'arc s'enroule autour de la base : il a la longueur du **cercle de base**.",
             r"$2 \times \pi \times {{r}} = " + PRIM + r"{{{eval:2*r}}\pi}~\unit{cm}$."],
            r"Quand on forme le cône, sur quoi l'arc vient-il se coller ?",
            [('r', '3..9'), ('g', '10..15')]),
     choix("Voici un patron.\n\n" + PATRON_CONE + "\n\nC'est le patron…",
           r"d'un cône", [r"d'un cylindre", r"d'une pyramide", r"d'un prisme droit"],
           [r"Un disque, la base, et une portion de disque qui s'enroule jusqu'au sommet : c'est un **cône**.",
            r"Un cylindre a **deux** disques et un rectangle ; une pyramide et un prisme n'ont que des polygones."],
           r"Combien de disques entiers ? Quelle forme a l'autre morceau ?")],
    specs_choix(2, 'Cône', ['cylindre', 'pyramide', 'prisme droit']),
    "Contour du patron en étoile d'une pyramide à base carrée ; longueur exacte de l'arc du patron d'un cône ;"
    " reconnaître le patron d'un cône", delay=60))
T = [{'a': a, 'b': b} for a in R(3, 8) for b in R(6, 12) if b > a]
CASES.append((A1, 0, 0, T, '8*b', [
    ('Tour de la base', '4*a', r"C'est le tour du carré : ses côtés sont des plis, à l'intérieur du patron."),
    ('Un côté par triangle', '4*b', r"Tu n'as compté qu'un côté par triangle : chacun en a deux sur le contour."),
    ('Plis comptés', '4*a+8*b', r"Tu as aussi compté les côtés du carré : ce sont des plis, pas le contour.")]))
T = [{'r': r, 'g': g} for r in R(3, 9) for g in R(10, 15)]
CASES.append((A1, 1, 0, T, 'pi:2*r', [
    ('Aire du disque', 'pi:r*r', r"C'est l'aire du disque de base : on cherche une longueur, celle de son cercle."),
    ('Génératrice', 'pi:2*g', r"C'est le tour du disque entier qui a pour rayon la génératrice : l'arc n'en est qu'une"
     r" partie, longue comme le cercle de base."),
    ('Moitié du cercle', 'pi:r', r"C'est la moitié du cercle de base : sa longueur est $2 \times \pi \times r$.")]))

# =============================================================================================
# 3. Volume d'une pyramide (4-029)
# =============================================================================================

ajouter('09-C7-carte-volume-pyramide', modele(
    "Cours : le volume d'une pyramide", N_VOL, '4-029',
    [carte_v("Comment calculer le volume d'une **pyramide** ?\n\n"
             + solide('pyramide carree 4 6', *PYR_O, 'segments: [SO]', 'marquer: face ABCD'),
             [r"$\mathcal{V} = \dfrac{\text{aire de la base} \times \text{hauteur}}{3}$",
              r"C'est le **tiers** du volume du prisme droit de même base et de même hauteur.",
              r"Exemple : base carrée de $4~\unit{cm}$ de côté, hauteur $6~\unit{cm}$. Aire de la base :"
              r" $4 \times 4 = 16$, en $\unit{cm^2}$. Volume : $\dfrac{16 \times 6}{3} = 32$, en $\unit{cm^3}$.",
              r"Toutes les longueurs doivent être dans la **même unité**."],
             r"Compare avec le volume du pavé de même base et de même hauteur.")],
    [], "Carte de cours : aire de la base × hauteur ÷ 3 ; le tiers du prisme ; un exemple ; mêmes unités", 'course',
    carte=True, delay=30))

v, s = vf([
    (r"Deux pyramides ont des bases de même aire et la même hauteur. Elles ont donc le même volume, même si leurs bases"
     r" n'ont pas la même forme.", True,
     [r"Le volume ne dépend que de l'**aire** de la base et de la hauteur, pas de la forme de la base."],
     r"Quelles grandeurs faut-il connaître pour appliquer la formule ?"),
    (r"Si on double la hauteur d'une pyramide sans changer sa base, son volume double.", True,
     [r"Le produit aire de la base $\times$ hauteur double, et son tiers aussi."],
     r"Essaie avec une base d'aire $6~\unit{cm^2}$ et une hauteur de $2~\unit{cm}$, puis de $4~\unit{cm}$."),
    (r"Si on double le côté de la base carrée d'une pyramide sans changer sa hauteur, son volume double.", False,
     [r"Quand le côté double, l'**aire** du carré est multipliée par $2 \times 2 = 4$.",
      r"Le volume est donc multiplié par $4$."],
     r"Compare l'aire d'un carré de $3~\unit{cm}$ de côté et celle d'un carré de $6~\unit{cm}$ de côté."),
    (r"Dans la formule du volume d'une pyramide, la hauteur est celle d'une des faces latérales.", False,
     [r"C'est la hauteur **de la pyramide** : le segment qui part du sommet, perpendiculaire à la base.",
      r"Les faces latérales sont penchées : leur hauteur est plus longue."],
     r"À quoi la hauteur d'une pyramide est-elle perpendiculaire ?")])
ajouter('10-C8-vrai-faux-volume-pyramide', modele(
    "Cours : vrai ou faux sur le volume d'une pyramide", N_VOL, '4-029', v, s,
    "Vrai ou faux : même aire de base et même hauteur ; hauteur doublée ; côté de la base doublé (faux : × 4) ; hauteur"
    " d'une face latérale (faux)", 'course'))

ajouter('11-M2-methode-volume-pyramide', modele(
    "Méthode : volume d'une pyramide", N_VOL, '4-029',
    [ranger(r"Une pyramide a une base carrée dont le côté est donné en $\unit{mm}$ et une hauteur donnée en"
            r" $\unit{cm}$. On cherche son volume en $\unit{cm^3}$. Range les étapes dans l'ordre.",
            [r"Écrire le côté de la base en $\unit{cm}$",
             r"Calculer l'aire de la base, en $\unit{cm^2}$",
             r"Multiplier cette aire par la hauteur",
             r"Diviser ce produit par $3$"],
            [r"Pour obtenir l'aire de la base en $\unit{cm^2}$, il faut son côté en $\unit{cm}$. On multiplie ensuite"
             r" l'aire par la hauteur, puis on prend le tiers du produit."],
            r"Dans quelle unité faut-il le côté pour avoir une aire en $\unit{cm^2}$ ?"),
     choix("$SABCD$ est une pyramide régulière à base carrée ; $O$ est le centre de la base et $I$ le milieu de"
           " $[AB]$.\n\n"
           + solide('pyramide carree 4 4', 'sommets: S A B C D', 'points: O centre ABCD, I milieu AB',
                    'segments: [SO], [SI]')
           + "\n\nDans la formule du volume, la hauteur est…",
           r"$SO$", [r"$SA$", r"$SI$", r"$OI$"],
           [r"La hauteur part du sommet $S$ et est perpendiculaire à la base : dans une pyramide régulière, elle arrive"
            r" au centre $O$.",
            r"$[SA]$ est une arête latérale, et $[SI]$ la hauteur du **triangle** $SAB$ : ils sont penchés."],
           r"Quel segment est perpendiculaire à la base ?"),
     choix(r"On connaît le volume $\mathcal{V}$ d'une pyramide et l'aire $\mathcal{B}$ de sa base. Sa hauteur se calcule"
           r" par…",
           r"$3 \times \mathcal{V} \div \mathcal{B}$",
           [r"$\mathcal{V} \div \mathcal{B}$", r"$\mathcal{V} \div 3 \div \mathcal{B}$",
            r"$\mathcal{V} \times \mathcal{B} \div 3$"],
           [r"$\mathcal{V}$ est le tiers de $\mathcal{B} \times h$, donc $\mathcal{B} \times h = 3 \times \mathcal{V}$.",
            r"On divise par $\mathcal{B}$ pour trouver $h$."],
           r"$\mathcal{V}$ est le tiers de $\mathcal{B} \times h$ : que vaut $\mathcal{B} \times h$ ?")],
    specs_choix(1, 'Hauteur de la pyramide', ['arête latérale', 'hauteur d\'une face', 'dans la base'])
    + specs_choix(2, '3 × V ÷ B', ['tiers oublié', 'tiers pris deux fois', 'produit']),
    "Étapes à ranger ; choisir la hauteur sur un dessin ; choisir le calcul de la hauteur quand le volume est connu",
    'method', delay=40))

A2 = '12-A2-retrouver-longueur-pyramide'
ajouter(A2, modele(
    "Retrouver une longueur d'une pyramide", N_VOL, '4-029',
    [saisie("Une pyramide a un volume de ${{V}}~\\unit{cm^3}$ et une base d'aire ${{B}}~\\unit{cm^2}$.\n\nSa hauteur"
            " mesure $?~\\unit{cm}$.",
            ['h'],
            [REGLE_PYR + r" Donc aire de la base $\times$ hauteur $= 3 \times {{V}} = {{eval:3*V}}$.",
             r"Hauteur : ${{eval:3*V}} \div {{B}} = " + PRIM + r"{{{h}}}~\unit{cm}$."],
            r"Que vaut le produit aire de la base $\times$ hauteur, sans la division par $3$ ?",
            [('B', '10..60'), ('m', '1..5'), ('h', 'eval:3*m'), ('V', 'eval:B*m')]),
     saisie("Une pyramide à base carrée a un volume de ${{V}}~\\unit{cm^3}$ et une hauteur de ${{h}}~\\unit{cm}$.\n\nLe"
            " côté de sa base mesure $?~\\unit{cm}$.",
            ['a'],
            [REGLE_PYR + r" Donc aire de la base $\times {{h}} = 3 \times {{V}} = {{eval:3*V}}$.",
             r"Aire de la base : ${{eval:3*V}} \div {{h}} = {{eval:a*a}}~\unit{cm^2}$.",
             r"Côté du carré : $\sqrt{{{eval:a*a}}} = " + PRIM + r"{{{a}}}~\unit{cm}$."],
            r"Trouve d'abord l'aire de la base. Quel carré a cette aire ?",
            [('a', '3|5|6|7|8|9|10|11|12'), ('m', '1..5'), ('h', 'eval:3*m'), ('V', 'eval:a*a*m')])],
    [], "La formule à l'envers : la hauteur, connaissant le volume et l'aire de la base ; le côté de la base carrée,"
    " connaissant le volume et la hauteur", delay=90))
T = [{'B': B, 'm': m, 'h': 3 * m, 'V': B * m} for B in R(10, 60) for m in R(1, 5)]
CASES.append((A2, 0, 0, T, 'h', [
    ('Tiers oublié', 'V/B', r"Tu as oublié la division par $3$ de la formule : multiplie d'abord le volume par $3$."),
    ('Divisé par 3', 'V/(3*B)', r"Tu as divisé par $3$ : le volume est déjà un tiers, il faut le multiplier par $3$."),
    ('Triple du volume', '3*V', r"C'est le produit aire de la base $\times$ hauteur : divise-le par l'aire de la"
     r" base.")]))
T = [{'a': a, 'm': m, 'h': 3 * m, 'V': a * a * m} for a in (3, 5, 6, 7, 8, 9, 10, 11, 12) for m in R(1, 5)]
CASES.append((A2, 1, 0, T, 'a', [
    ('Aire de la base', 'a*a', r"C'est l'aire de la base : le côté du carré en est la racine carrée."),
    ('Moitié de l’aire', 'a*a/2', r"Tu as divisé l'aire du carré par $2$ : le côté en est la racine carrée, pas la"
     r" moitié."),
    ('Quart de l’aire', 'a*a/4', r"Tu as divisé l'aire du carré par $4$, comme un périmètre : le côté en est la racine"
     r" carrée.")]))

P1 = '13-P1-louvre-tour-tente'
ajouter(P1, modele(
    'Problème : pyramide du Louvre, tour et tente', N_VOL, '4-029',
    [saisie("La pyramide du Louvre, à Paris, a une base carrée d'environ $35~\\unit{m}$ de côté et une hauteur d'environ"
            " $21{,}6~\\unit{m}$.\n\nAvec ces mesures, son volume est $?~\\unit{m^3}$.",
            ['8820'],
            [r"Aire de la base : $35 \times 35 = 1\,225~\unit{m^2}$.",
             r"Volume : $\dfrac{1\,225 \times 21{,}6}{3} = " + PRIM + r"{8\,820}~\unit{m^3}$."],
            r"Commence par l'aire de la base.", []),
     saisie("Une tour est formée d'un pavé droit surmonté d'un toit en forme de pyramide. La base est un carré de"
            " ${{a}}~\\unit{m}$ de côté. Le pavé mesure ${{p}}~\\unit{m}$ de haut, et la hauteur du toit est"
            " ${{h}}~\\unit{m}$.\n\n" + solide('assemblage carre {{a}}', 'etages: prisme {{p}}, pyramide {{h}}')
            + "\n\nLe volume de la tour est $?~\\unit{m^3}$.",
            ['a*a*p+a*a*h/3'],
            [r"Aire de la base : ${{a}} \times {{a}} = {{eval:a*a}}~\unit{m^2}$.",
             r"Pavé : ${{eval:a*a}} \times {{p}} = {{eval:a*a*p}}~\unit{m^3}$. Toit :"
             r" $\dfrac{{{eval:a*a}} \times {{h}}}{3} = {{eval:a*a*h/3}}~\unit{m^3}$.",
             r"En tout : ${{eval:a*a*p}} + {{eval:a*a*h/3}} = " + PRIM + r"{{{eval:a*a*p+a*a*h/3}}}~\unit{m^3}$."],
            r"Calcule séparément le volume du pavé et celui du toit.",
            [('a', '4..6'), ('p', '7..12'), ('h', '3..6')], ['(a*a*h) % 3 == 0']),
     saisie("Une tente a la forme d'une pyramide régulière $SABCD$, de hauteur $[SO]$. Sa base est un carré d'aire"
            " ${{B}}~\\unit{dm^2}$. On sait que $SA = {{c}}~\\unit{dm}$ et $OA = {{d}}~\\unit{dm}$.\n\n"
            + solide('pyramide carree 4.2 4', *PYR_O, 'segments: [SO], [OA]', 'angles-droits: SOA')
            + "\n\nLa hauteur $SO$ mesure $?~\\unit{dm}$.\n\nLe volume de la tente est $?~\\unit{dm^3}$.",
            ['h', 'B*h/3'],
            [r"Le triangle $SOA$ est rectangle en $O$, d'hypoténuse $[SA]$. D'après le théorème de Pythagore :"
             r" $SO^2 = SA^2 - OA^2 = {{eval:c*c}} - {{eval:d*d}} = {{eval:h*h}}$, donc $SO = " + PRIM
             + r"{{{h}}}~\unit{dm}$.",
             r"Volume : $\dfrac{{{B}} \times {{h}}}{3} = " + PRIM + r"{{{eval:B*h/3}}}~\unit{dm^3}$."],
            r"Le triangle $SOA$ est rectangle en $O$ : quel théorème donne $SO$ ?",
            [('k', '2..4'), ('d', 'eval:3*k'), ('h', 'eval:4*k'), ('c', 'eval:5*k'), ('B', 'eval:18*k*k')])],
    [], "Volumes en situation : la pyramide du Louvre, une tour formée d'un pavé et d'un toit en pyramide, une tente"
    " dont la hauteur se trouve par Pythagore", delay=120))
CASES.append((P1, 0, 0, [{}], '8820', [
    ('Tiers oublié', '26460', r"Tu as oublié de diviser par $3$ : c'est le volume du pavé de même base et de même"
     r" hauteur."),
    ('Divisé par 2', '13230', r"On divise par $3$, pas par $2$ : la pyramide est le tiers du pavé."),
    ('Périmètre de la base', '1008', r"Tu as pris le périmètre de la base : la formule utilise son aire,"
     r" $35 \times 35$.")]))
T = [{'a': a, 'p': p, 'h': h} for a in R(4, 6) for p in R(7, 12) for h in R(3, 6) if a * a * h % 3 == 0]
CASES.append((P1, 1, 0, T, 'a*a*p+a*a*h/3', [
    ('Tiers oublié', 'a*a*(p+h)', r"Tu as compté le toit comme un pavé : son volume est à diviser par $3$."),
    ('Pavé seul', 'a*a*p', r"C'est le volume du pavé : ajoute celui du toit."),
    ('Toit seul', 'a*a*h/3', r"C'est le volume du toit : ajoute celui du pavé.")]))
T = [{'k': k, 'd': 3 * k, 'h': 4 * k, 'c': 5 * k, 'B': 18 * k * k} for k in R(2, 4)]
CASES.append((P1, 2, 0, T, 'h', [
    ('Différence des longueurs', 'c-d', r"Tu as soustrait les longueurs : avec Pythagore, on soustrait leurs **carrés**."),
    ('Racine oubliée', 'c*c-d*d', r"C'est le **carré** de la hauteur : il reste à prendre sa racine carrée."),
    ('Carrés ajoutés', 'c*c+d*d', r"Tu as ajouté les carrés : l'arête latérale est l'hypoténuse, on soustrait. Et il"
     r" reste à prendre la racine carrée.")]))
CASES.append((P1, 2, 1, T, 'B*h/3', [
    ('Tiers oublié', 'B*h', r"Tu as oublié de diviser par $3$."),
    ('Arête prise pour la hauteur', 'B*c/3', r"Tu as utilisé l'arête latérale : la formule demande la hauteur de la"
     r" pyramide."),
    ('Divisé par 2', 'B*h/2', r"On divise par $3$, pas par $2$ : la pyramide est le tiers du prisme.")]))

# =============================================================================================
# 4. Volume d'un cône (4-076)
# =============================================================================================

ajouter('14-C9-carte-volume-cone', modele(
    "Cours : le volume d'un cône", N_VOL, '4-076',
    [carte_v("Comment calculer le volume d'un **cône de révolution** de rayon $r$ et de hauteur $h$ ?\n\n"
             + solide('cone 3 5', 'sommets: S O', 'cotes: cm'),
             [r"$\mathcal{V} = \dfrac{\pi \times r^2 \times h}{3}$ : l'aire du disque de base, multipliée par la hauteur,"
              r" divisée par $3$.",
              r"C'est le **tiers** du volume du cylindre de même base et de même hauteur.",
              r"Exemple : rayon $3~\unit{cm}$, hauteur $5~\unit{cm}$. Valeur exacte :"
              r" $\dfrac{\pi \times 9 \times 5}{3} = 15\pi$, en $\unit{cm^3}$. Valeur approchée : environ"
              r" $47~\unit{cm^3}$.",
              r"$h$ est la **hauteur**, de $S$ à $O$, pas la génératrice."],
             r"Compare avec le volume du cylindre de même base et de même hauteur.")],
    [], "Carte de cours : π × r² × h ÷ 3 ; le tiers du cylindre ; valeur exacte et valeur approchée ; hauteur, pas"
    " génératrice", 'course', carte=True, delay=30))

v, s = vf([
    (r"Avec l'eau de trois cônes pleins, on remplit exactement le cylindre de même base et de même hauteur.", True,
     [r"Le volume du cône est le **tiers** de celui du cylindre : il en faut trois."],
     r"Quelle fraction du cylindre le cône représente-t-il ?"),
    (r"Si on double le rayon de la base d'un cône sans changer sa hauteur, son volume est multiplié par $4$.", True,
     [r"Le rayon est au **carré** dans la formule : quand il double, $r^2$ est multiplié par $2 \times 2 = 4$."],
     r"Compare $3^2$ et $6^2$."),
    (r"Dans la formule du volume d'un cône, $h$ est la longueur de la génératrice.", False,
     [r"$h$ est la **hauteur** : la distance du sommet au centre de la base.",
      r"La génératrice joint le sommet au bord de la base : elle est plus longue."],
     r"Quel segment est perpendiculaire à la base ?"),
    (r"Un cône de rayon $3~\unit{cm}$ et de hauteur ${{h}}~\unit{cm}$ a un volume de ${{eval:9*h}}\pi~\unit{cm^3}$.", False,
     [r"$\pi \times 3^2 \times {{h}} = {{eval:9*h}}\pi$ est le volume du **cylindre** de même base et de même hauteur.",
      r"Le cône en est le tiers : ${{eval:3*h}}\pi~\unit{cm^3}$."],
     r"Refais le calcul : toutes les opérations de la formule y sont-elles ?", [('h', '4..10')], {'h': 5})])
ajouter('15-C10-vrai-faux-volume-cone', modele(
    "Cours : vrai ou faux sur le volume d'un cône", N_VOL, '4-076', v, s,
    "Vrai ou faux : trois cônes dans un cylindre ; rayon doublé, volume × 4 ; h et la génératrice (faux) ; tiers oublié"
    " (faux)", 'course'))

ajouter('16-M3-methode-volume-cone', modele(
    "Méthode : volume d'un cône", N_VOL, '4-076',
    [ranger(r"On connaît le **diamètre** de la base d'un cône et sa hauteur. Pour calculer son volume, range les étapes"
            r" dans l'ordre.",
            [r"Calculer le rayon : la moitié du diamètre",
             r"Calculer l'aire du disque de base avec ce rayon",
             r"Multiplier cette aire par la hauteur",
             r"Diviser ce produit par $3$"],
            [r"L'aire du disque demande le **rayon**. On multiplie ensuite cette aire par la hauteur, puis on prend le"
             r" tiers du produit."],
            r"Quelle longueur faut-il pour calculer l'aire d'un disque ?"),
     choix(r"On connaît le rayon de la base d'un cône de révolution et la longueur de sa génératrice. Pour calculer son"
           r" volume, on cherche d'abord…",
           r"sa hauteur, avec le théorème de Pythagore",
           [r"le périmètre de sa base", r"le tiers de sa génératrice", r"son diamètre, en doublant le rayon"],
           [r"La formule demande le rayon et la **hauteur** : il manque la hauteur.",
            r"Hauteur, rayon et génératrice sont les côtés d'un triangle rectangle dont la génératrice est"
            r" l'hypoténuse."],
           r"Quelle longueur de la formule n'est pas donnée ?"),
     choix(r"On connaît le volume $\mathcal{V}$ d'un cône et le rayon $r$ de sa base. Sa hauteur se calcule par…",
           r"$\dfrac{3 \times \mathcal{V}}{\pi \times r^2}$",
           [r"$\dfrac{\mathcal{V}}{\pi \times r^2}$", r"$\dfrac{3 \times \mathcal{V}}{\pi \times r}$",
            r"$\dfrac{\mathcal{V} \times \pi \times r^2}{3}$"],
           [r"$\mathcal{V}$ est le tiers de $\pi \times r^2 \times h$, donc $\pi \times r^2 \times h = 3 \times"
            r" \mathcal{V}$.",
            r"On divise par $\pi \times r^2$, l'aire de la base, pour trouver $h$."],
           r"$\mathcal{V}$ est le tiers de $\pi \times r^2 \times h$ : que vaut ce produit ?")],
    specs_choix(1, 'La hauteur par Pythagore', ['périmètre', 'tiers de la génératrice', 'diamètre'])
    + specs_choix(2, '3 V sur l\'aire de la base', ['tiers oublié', 'carré oublié', 'produit']),
    "Étapes à ranger à partir du diamètre ; que chercher d'abord avec la génératrice ; calcul de la hauteur quand le"
    " volume est connu", 'method', delay=40))

A3 = '17-A3-retrouver-longueur-cone'
ajouter(A3, modele(
    "Retrouver une longueur d'un cône", N_VOL, '4-076',
    [saisie("Un cône de révolution a un volume de ${{k}}\\pi~\\unit{cm^3}$ ; le rayon de sa base est"
            " ${{r}}~\\unit{cm}$.\n\nSa hauteur mesure $?~\\unit{cm}$.",
            ['h'],
            [REGLE_CONE + r" Donc $\pi \times {{r}}^2 \times h = 3 \times {{k}}\pi = {{eval:3*k}}\pi$.",
             r"On divise par $\pi \times {{r}}^2 = {{eval:r*r}}\pi$ : $h = {{eval:3*k}} \div {{eval:r*r}} = " + PRIM
             + r"{{{h}}}~\unit{cm}$."],
            r"Écris la formule avec les nombres connus : que vaut $\pi \times r^2 \times h$ ?",
            [('r', '2..9'), ('m', '1..5'), ('h', 'eval:3*m'), ('k', 'eval:r*r*m')]),
     saisie("Un cône de révolution a un volume de ${{k}}\\pi~\\unit{cm^3}$ et une hauteur de ${{h}}~\\unit{cm}$.\n\nLe"
            " rayon de sa base mesure $?~\\unit{cm}$.",
            ['r'],
            [REGLE_CONE + r" Donc $\pi \times r^2 \times {{h}} = 3 \times {{k}}\pi = {{eval:3*k}}\pi$.",
             r"On divise par ${{h}}$ et par $\pi$ : $r^2 = {{eval:3*k}} \div {{h}} = {{eval:r*r}}$.",
             r"$r$ est positif : $r = \sqrt{{{eval:r*r}}} = " + PRIM + r"{{{r}}}~\unit{cm}$."],
            r"Trouve d'abord $r^2$.",
            [('r', '4..10'), ('m', '1..5'), ('h', 'eval:3*m'), ('k', 'eval:r*r*m')])],
    [], "La formule à l'envers : la hauteur, connaissant le volume exact et le rayon ; le rayon, connaissant le volume"
    " exact et la hauteur", delay=90))
T = [{'r': r, 'm': m, 'h': 3 * m, 'k': r * r * m} for r in R(2, 9) for m in R(1, 5)]
CASES.append((A3, 0, 0, T, 'h', [
    ('Tiers oublié', 'k/(r*r)', r"Tu as oublié la division par $3$ de la formule : multiplie d'abord le volume par $3$."),
    ('Carré oublié', '3*k/r', r"Tu as divisé par le rayon : il faut diviser par son **carré**."),
    ('Triple du volume', '3*k', r"Il reste à diviser par le carré du rayon.")]))
T = [{'r': r, 'm': m, 'h': 3 * m, 'k': r * r * m} for r in R(4, 10) for m in R(1, 5)]
CASES.append((A3, 1, 0, T, 'r', [
    ('Racine oubliée', 'r*r', r"C'est le **carré** du rayon : il reste à prendre sa racine carrée."),
    ('Moitié du carré', 'r*r/2', r"Tu as divisé le carré du rayon par $2$ : il faut prendre sa racine carrée."),
    ('Tiers et racine oubliés', 'k/h', r"Tu as divisé le volume par la hauteur : multiplie d'abord le volume par $3$,"
     r" puis prends la racine carrée à la fin.")]))

P2 = '18-P2-cornet-verre-tas-de-sable'
ajouter(P2, modele(
    'Problème : cornet, verre et tas de sable', N_VOL, '4-076',
    [saisie("Un cornet a la forme d'un cône de ${{d}}~\\unit{cm}$ de **diamètre** et de ${{h}}~\\unit{cm}$ de haut.\n\nRempli"
            " à ras bord, il contient environ $?~\\unit{mL}$ (arrondis à l'unité).",
            [('round(PI*r*r*h/3)', r'round(\pi*r^2*h/3)')],
            [r"Rayon : ${{d}} \div 2 = {{r}}~\unit{cm}$.",
             r"Volume : $\dfrac{\pi \times {{r}}^2 \times {{h}}}{3} \approx {{eval:round(\pi*r^2*h/3)}}~\unit{cm^3}$.",
             r"$1~\unit{cm^3} = 1~\unit{mL}$ : le cornet contient environ $" + PRIM
             + r"{{{eval:round(\pi*r^2*h/3)}}}~\unit{mL}$."],
            r"Le diamètre n'est pas le rayon. Et $1~\unit{cm^3}$, c'est combien de $\unit{mL}$ ?",
            [('r', '2..4'), ('d', 'eval:2*r'), ('h', '9..14')], [r'abs(\pi*r^2*h/3 - round(\pi*r^2*h/3)) < 0.4']),
     saisie("On remplit d'eau un cône de ${{h}}~\\unit{cm}$ de haut, puis on verse toute cette eau dans un verre vide, en"
            " forme de cylindre de même rayon.\n\nDans le verre, l'eau monte à $?~\\unit{cm}$.",
            ['h/3'],
            [r"Le cône contient le **tiers** du cylindre de même rayon et de même hauteur.",
             r"Dans le verre, l'eau monte donc au tiers de ${{h}}~\unit{cm}$ : ${{h}} \div 3 = " + PRIM
             + r"{{{eval:h/3}}}~\unit{cm}$."],
            r"Compare le cône au cylindre de même rayon et de même hauteur.",
            [('m', '3..8'), ('h', 'eval:3*m')]),
     saisie("Un tas de sable a la forme d'un cône de révolution de sommet $S$ ; $O$ est le centre de sa base et $M$ un"
            " point du bord. On mesure $OM = {{r}}~\\unit{dm}$ et $SM = {{g}}~\\unit{dm}$.\n\n"
            + solide('cone {{r}} {{h}}', 'sommets: S O')
            + "\n\nLa hauteur $SO$ mesure $?~\\unit{dm}$.\n\nLe volume exact du tas de sable est $?~\\unit{dm^3}$.",
            ['h', 'pi:r*r*h/3'],
            [r"Le triangle $SOM$ est rectangle en $O$, d'hypoténuse $[SM]$. D'après le théorème de Pythagore :"
             r" $SO^2 = SM^2 - OM^2 = {{eval:g*g}} - {{eval:r*r}} = {{eval:h*h}}$, donc $SO = " + PRIM
             + r"{{{h}}}~\unit{dm}$.",
             r"Volume : $\dfrac{\pi \times {{r}}^2 \times {{h}}}{3} = " + PRIM + r"{{{eval:r*r*h/3}}\pi}~\unit{dm^3}$."],
            r"Le triangle $SOM$ est rectangle en $O$ : quel théorème donne $SO$ ?",
            [('k', '1..2'), ('r', 'eval:12*k'), ('h', 'eval:9*k'), ('g', 'eval:15*k')])],
    [], "Cônes en situation : contenance d'un cornet, eau versée dans un cylindre de même rayon, tas de sable dont la"
    " hauteur se trouve par Pythagore", delay=120))
T = [{'r': r, 'd': 2 * r, 'h': h} for r in R(2, 4) for h in R(9, 14)
     if abs(PI_ * r * r * h / 3 - round(PI_ * r * r * h / 3)) < 0.4]
CASES.append((P2, 0, 0, T, ('round(PI*r*r*h/3)', r'round(\pi*r^2*h/3)'), [
    ('Tiers oublié', ('round(PI*r*r*h)', r'round(\pi*r^2*h)'), r"Tu as oublié de diviser par $3$ : c'est le volume du"
     r" cylindre."),
    ('Diamètre pour rayon', ('round(4*PI*r*r*h/3)', r'round(4*\pi*r^2*h/3)'), r"Tu as pris le diamètre pour le rayon :"
     r" le rayon en est la moitié."),
    ('Carré oublié', ('round(PI*r*h/3)', r'round(\pi*r*h/3)'), r"Tu n'as pas mis le rayon au **carré**.")]))
T = [{'m': m, 'h': 3 * m} for m in R(3, 8)]
CASES.append((P2, 1, 0, T, 'h/3', [
    ('Hauteur du cône', 'h', r"L'eau ne monte pas aussi haut : le cône contient moins d'eau que le cylindre de même"
     r" hauteur."),
    ('Moitié', 'h/2', r"Le cône n'est pas la moitié du cylindre : il en est le tiers."),
    ('Triple', '3*h', r"Tu as multiplié par $3$ : l'eau du cône ne remplit que le tiers du cylindre de même hauteur.")]))
T = [{'k': k, 'r': 12 * k, 'h': 9 * k, 'g': 15 * k} for k in R(1, 2)]
CASES.append((P2, 2, 0, T, 'h', [
    ('Différence des longueurs', 'g-r', r"Tu as soustrait les longueurs : avec Pythagore, on soustrait leurs **carrés**."),
    ('Racine oubliée', 'g*g-r*r', r"C'est le **carré** de la hauteur : il reste à prendre sa racine carrée."),
    ('Carrés ajoutés', 'g*g+r*r', r"Tu as ajouté les carrés : la génératrice est l'hypoténuse, on soustrait. Et il reste"
     r" à prendre la racine carrée.")]))
CASES.append((P2, 2, 1, T, 'pi:r*r*h/3', [
    ('Tiers oublié', 'pi:r*r*h', r"Tu as oublié de diviser par $3$ : c'est le volume du cylindre."),
    ('Génératrice pour hauteur', 'pi:r*r*g/3', r"Tu as utilisé la génératrice : la formule demande la hauteur."),
    ('Sans π', 'r*r*h/3', r"On demande la valeur exacte : garde $\pi$ dans le résultat.")]))

# Ordre affiché des étapes à ranger sous le tirage des specs (ranger-attendus.ts), par variation.
ORDRE = ['3', '0', '1', '2']
ORDRES = {'M1': {0: ORDRE}, 'M2': {0: ORDRE}, 'M3': {0: ORDRE}}


# =============================================================================================
# Vérification sur tous les tirages, puis écriture des erreurs et de leurs specs
# =============================================================================================
# Une expression : 'a*b' (même écriture en Python et dans le gabarit), 'pi:a*b' (coefficient de π), ou un couple
# (Python, gabarit) pour une valeur arrondie. Une valeur : (nombre, porte π).

def ev(expr, t):
    if isinstance(expr, tuple):
        return Fr(eval(expr[0], {'__builtins__': {}, 'round': round, 'PI': PI_}, dict(t))), False
    pi = expr.startswith('pi:')
    return Fr(eval(expr[3:] if pi else expr, {'__builtins__': {}}, {k: Fr(x) for k, x in t.items()})), pi


def fini(q):
    n = q * 10 ** 6
    return n.denominator == 1


def tape(w):
    """La réponse, comme l'élève la tape."""
    q, pi = w
    if fini(q):
        x = f'{int(q * 10 ** 6) / 10 ** 6:.6f}'.rstrip('0').rstrip('.').replace('.', '{,}')
    else:
        x = r'\frac{' + str(q.numerator) + '}{' + str(q.denominator) + '}'
    return x + (r'\pi' if pi else '')


def gabarit(expr, ts):
    """Décimale quand elle est finie sur tous les tirages, fraction sinon."""
    if isinstance(expr, tuple):
        return '{{eval:' + expr[1] + '}}'
    pi = expr.startswith('pi:')
    brut = expr[3:] if pi else expr
    dec = all(fini(ev(expr, t)[0]) for t in ts)
    return '{{eval:' + brut + (';d' if dec else '') + '}}' + (r'\pi' if pi else '')


def verifier_cases():
    soucis = 0
    for nom, vi, ci, ts, juste, errs in CASES:
        for t in ts:
            j, vals = ev(juste, t), []
            for x in errs:
                w = ev(x[1], t)
                if w == j or w[0] <= 0 or w in vals:
                    soucis += 1
                    print('SOUCI', nom, vi, ci, x[0], t, j, w, vals)
                vals.append(w)
            if j[0] >= 10000 or not fini(j[0]):
                soucis += 1
                print('SOUCI réponse', nom, vi, ci, t, j)
        print(f'  {nom} v{vi} case {ci} : {len(ts)} tirages')
    print('soucis :', soucis)
    return soucis


def poser_erreurs():
    for nom, mod in MODELES:
        specs = []
        for vi, v in enumerate(mod['variations']):
            cas = [c for c in CASES if c[0] == nom and c[1] == vi]
            if not cas:
                continue
            t = cas[0][3][len(cas[0][3]) // 2]
            justes = [tape(ev(c[4], t)) for c in cas]
            var = {x['name']: t[x['name']] for x in v['variables'] if not x['expression'].startswith('eval:')}
            specs.append(spec('Juste', vi, justes, 'correct', var))
            for (_, _, ci, ts, _, errs) in cas:
                v['blanks'][ci]['expectedErrors'] = [erreur(gabarit(x[1], ts), x[2], x[0]) for x in errs]
                for x in errs:
                    rep = list(justes)
                    rep[ci] = tape(ev(x[1], t))
                    specs.append(spec('Erreur : ' + x[0] + f' (case {ci + 1})', vi, rep, 'incorrect', var, x[2]))
        if specs:
            mod['testSpecs'] = specs + mod['testSpecs']


def poser_specs_ranger():
    for nom, mod in MODELES:
        for vi, ordre in sorted(ORDRES.get(nom.split('-')[1], {}).items()):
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
