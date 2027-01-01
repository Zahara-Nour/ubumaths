"""Écrit les 7 modèles neufs du groupe « Calculer un angle » (objectifs 9 à 12).

Usage : python3 docs/wip/questions/objectifs-3e-trigonometrie/g3.py scripts/questions/3-objectifs-trigonometrie-angles
"""
import sys

from commun import *  # noqa: F403

modele = ecrire_modeles(groupe(sys.argv[1], ANGLE, G))

# --- 9 : de la valeur à l'angle ----------------------------------------------------------------------------------------
H9 = 'On connaît la valeur et on cherche l\'angle : il faut la touche inverse de la calculatrice, réglée en degrés.'


def inverse(f, noms, v, ecrit, variables, cond):
    x = f'a{f}({v}){INV}'
    autre = {'cos': 'sin', 'sin': 'cos'}.get(f)
    faux = [(f'{f}(({v}){RAD})', 'Touche directe au lieu de la touche inverse', f'Tu as utilisé la touche qui part d\'un angle. Ici, on part de la valeur et on cherche l\'angle : prends la touche inverse.')]
    if autre:
        faux.append((f'a{autre}({v}){INV}', 'Mauvaise touche inverse', f'Tu as pris la touche inverse {"du" if autre == "sin" else "du"} {NOM[autre].split()[-1]}. Ici, c\'est {NOM[f]} qui est connu.'))
    else:
        faux.append((f'atan(1/({v})){INV}', 'Quotient renversé', 'Tu as renversé la valeur avant de chercher l\'angle. Utilise la valeur donnée telle quelle.'))
    return variation(f'Dans un triangle rectangle, on sait que $\\{f}{hat(noms)}={ecrit}$ exactement.\n\nCalcule la mesure de l\'angle ${hat(noms)}$ arrondie au degré.\n\n${hat(noms)}\\approx ?^{{\\circ}}$',
                     variables, [reponse(x, faux, 0)],
                     [f'On connaît {NOM[f]} et on cherche l\'angle : on utilise la touche ${touche(f)}$ de la calculatrice, en degrés.',
                      f'$${hat(noms)}\\approx {E(f"round({x})")}^{{\\circ}}$$'], H9, [f'{x} >= 12', f'{x} <= 78', *conditions(x, faux, 0), *cond])


DEC = [var('n', '20..98')]
modele('O9a-valeur-decimale', 'Trouver un angle dont on connaît le cosinus, le sinus ou la tangente : cas 1', 'La valeur est un nombre décimal.', '3-061', [
    inverse('cos', L1, 'n/100', E('n/100'), DEC, []), inverse('sin', L2, 'n/100', E('n/100'), DEC, []), inverse('tan', L3, 'n/100', E('n/100'), [var('n', '25..350')], [])], delay=60)
QUO = [var('p', '2..11'), var('r', '3..15')]
PREM = ['p < r', 'gcd(p,r) == 1']
modele('O9b-valeur-quotient', 'Trouver un angle dont on connaît le cosinus, le sinus ou la tangente : cas 2', 'La valeur est un quotient.', '3-061', [
    inverse('cos', L4, 'p/r', q('{{p}}', '{{r}}'), QUO, PREM), inverse('sin', L5, 'p/r', q('{{p}}', '{{r}}'), QUO, PREM), inverse('tan', L6, 'p/r', q('{{p}}', '{{r}}'), QUO, ['gcd(p,r) == 1'])], delay=75)

# --- 10 : deux côtés connus --------------------------------------------------------------------------------------------
modele('O10a-angle-hypotenuse-connue', 'Calculer un angle quand on connaît deux côtés : cas 1', 'L\'hypoténuse est l\'un des deux côtés.', '3-061', [
    mesure('cos', L1, 15, -1), mesure('sin', L2, 200, 1), mesure('cos', L3, 180, -1, 'm'), mesure('sin', L4, 110, 1, 'm')], delay=120)
modele('O10b-angle-tangente', 'Calculer un angle quand on connaît deux côtés : cas 2', 'Les deux côtés de l\'angle droit.', '3-061', [
    mesure('tan', L5, 0, 1), mesure('tan', L6, 160, 1), mesure('tan', L2, -40, 1, 'm')], delay=120)

# --- 11 : les deux angles aigus ------------------------------------------------------------------------------------------


def deux_angles(f, noms, incline, g, unite='cm'):
    v = mesure(f, noms, incline, g, unite)
    a, b, c = noms
    autre = (a, c, b)
    x = f'a{f}(m/n){INV}'
    debut = v['statement'].split('\n\nCalcule la mesure')[0]
    v['statement'] = (f'{debut}\n\nCalcule les mesures des deux angles aigus arrondies au degré.\n\n${hat(noms)}\\approx ?^{{\\circ}}$\n\n${hat(autre)}\\approx ?^{{\\circ}}$')
    ech = ('Angles échangés', 'C\'est la mesure de l\'autre angle aigu. Vérifie quel côté touche cet angle et lequel est en face.')
    oubli = ('Somme des trois angles', 'Tu as retiré un seul angle de 180°. Il faut aussi retirer l\'angle droit : les deux angles aigus font 90° à eux deux.')
    v['blanks'] = [reponse(x, [(f'90-{x}', *ech)], 0), reponse(f'90-{x}', [(x, *ech), (f'180-{x}', *oubli)], 0)]
    v['correction']['steps'][-1] = f'Avec la touche ${touche(f)}$ de la calculatrice en degrés, on trouve ${hat(noms)}\\approx {E(f"round({x})")}^{{\\circ}}$ au degré près.'
    v['correction']['steps'].append(f'Les deux angles aigus d\'un triangle rectangle font $90^{{\\circ}}$ à eux deux. Donc ${hat(autre)}\\approx 90-{E(f"round({x})")}={E(f"90-round({x})")}$ degrés.')
    v['hint'] = 'Calcule un premier angle avec les deux côtés connus. Pour le second, pense à la somme des angles d\'un triangle.'
    return v


modele('O11a-deux-angles-aigus', 'Calculer les deux angles aigus d\'un triangle rectangle', 'Deux côtés connus, deux réponses.', '3-061', [
    deux_angles('cos', L1, 20, -1), deux_angles('sin', L2, 180, 1), deux_angles('tan', L3, 110, 1, 'm')], delay=150)

# --- 12 : choisir la méthode ----------------------------------------------------------------------------------------------
METHODES = ['la trigonométrie', 'le théorème de Pythagore', 'la somme des angles du triangle']
TRI, PYT, SOM = 0, 1, 2
H12 = 'Fais la liste de ce que tu connais : deux côtés, un côté et un angle, ou un angle aigu ? Puis regarde ce que tu cherches.'


def methode(noms, connus, cherche, juste, raison, incline, g, al, variables, cond):
    a, b, c = noms
    messages = {TRI: ('Trigonométrie à tort', 'La trigonométrie relie un angle et deux côtés. ' + ('Ici, aucun angle aigu n\'entre en jeu : on connaît deux côtés et on cherche le troisième.' if juste == PYT
                                                                                                 else 'Ici, un angle aigu est connu et on cherche l\'autre : il y a plus simple.')),
                PYT: ('Pythagore à tort', 'Le théorème de Pythagore relie les trois côtés. ' + ('Ici, on cherche un angle.' if 'angle' in cherche else 'Ici, on ne connaît qu\'un seul côté.')),
                SOM: ('Somme des angles à tort', 'La somme des angles donne un angle quand on connaît les deux autres. ' + ('Ici, on ne connaît que l\'angle droit.' if 'angle' in cherche else 'Ici, on cherche une longueur.'))}
    return qcm(f'{rect(noms)} On connaît {connus} dans ce triangle. On cherche {cherche} en un seul calcul.\n\n{triangle(noms, al, incline, g)}\n\nPour cela, on utilise :',
               METHODES, juste, {i: t for i, t in messages.items() if i != juste}, variables, [raison], H12, cond)


ANG = [var('b', '25..65'), var('k', '4..15')]
COT = [var('m', '4..12'), var('n', '6..16')]
DANS = ['m+1 <= n', 'm/n >= 0.45', 'm/n <= 0.88']
R_ANGLE = 'On connaît un angle aigu et un côté, et on cherche un autre côté : on utilise la trigonométrie.'
R_COTES = 'On connaît deux côtés d\'un triangle rectangle et on cherche le troisième : on utilise le théorème de Pythagore.'
R_MESURE = 'On connaît deux côtés d\'un triangle rectangle et on cherche un angle : on utilise la trigonométrie.'
R_SOMME = 'On connaît l\'angle droit et un angle aigu : la somme des angles d\'un triangle vaut 180°, ce qui donne tout de suite le troisième.'


def co(noms):
    return cotes(noms)


def angle_de(noms):
    return f'la mesure de l\'angle ${hat(noms)}$'


modele('O12a-methode-pour-une-longueur', 'Choisir entre trigonométrie, Pythagore et somme des angles : cas 1', 'On cherche une longueur.', '3-061', [
    methode(L1, f'{long("BC", "{{k}}")} et ${hat(L1)}={deg("{{b}}")}$', 'la longueur $AB$', TRI, R_ANGLE, 15, -1, 'b', ANG, []),
    methode(L2, f'{long("RS", "{{m}}")} et {long("RT", "{{n}}")}', 'la longueur $ST$', PYT, R_COTES, 180, -1, 'atan(n/m)*180/\\pi', COT, DANS),
    methode(L3, f'{long("EF", "{{m}}")} et {long("FG", "{{n}}")}', 'la longueur $EG$', PYT, R_COTES, 110, 1, 'acos(m/n)*180/\\pi', COT, DANS),
    methode(L4, f'{long("KL", "{{k}}")} et ${hat(L4)}={deg("{{b}}")}$', 'la longueur $KM$', TRI, R_ANGLE, 0, 1, 'b', ANG, [])], noeud=LONG, delay=45)
modele('O12b-methode-pour-un-angle', 'Choisir entre trigonométrie, Pythagore et somme des angles : cas 2', 'On cherche un angle.', '3-061', [
    methode(L5, f'{long("DI", "{{m}}")} et {long("IJ", "{{n}}")}', angle_de(L5), TRI, R_MESURE, 20, 1, 'acos(m/n)*180/\\pi', COT, DANS),
    methode(L6, f'{long("UV", "{{k}}")} et ${hat(L6)}={deg("{{b}}")}$', angle_de(('P', 'V', 'U')), SOM, R_SOMME, 200, 1, 'b', ANG, []),
    methode(L1, f'{long("AB", "{{n}}")} et {long("AC", "{{m}}")}', angle_de(L1), TRI, R_MESURE, 180, -1, 'atan(m/n)*180/\\pi', COT, DANS),
    methode(L2, f'${hat(L2)}={deg("{{b}}")}$', angle_de(('R', 'T', 'S')), SOM, R_SOMME, -35, 1, 'b', [var('b', '25..65')], [])], delay=45)
