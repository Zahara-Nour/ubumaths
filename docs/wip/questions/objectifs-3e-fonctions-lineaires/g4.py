"""Groupe « Augmentations et diminutions en pourcentage » : O15a, O16a, O16b, O17a, O17b, O18a, O18b, O18c.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions-lineaires/g4.py scripts/questions/3e-objectifs-fonctions-lineaires-pourcentages
Un point par modèle : 3-036 (augmentation) ou 3-063 (diminution) ; un modèle qui mêle les deux a 3-036.
"""
import sys

from lineaire import *  # noqa: F403

modele = groupe(sys.argv[1], EVO)
PC = '~\\%'
SENS = choix(['une augmentation', 'une diminution'], melanger=False)
PRIX, MEMBRES, VILLE = 0, 1, 2


def hb(signe):
    return ('+', '-') if signe > 0 else ('-', '+')


# --- O15a : pourcentage à un chiffre ---------------------------------------------------------------------------------
H15 = 'Pars de $100$ : combien vaut-il après l\'évolution ? Par quel nombre l\'a-t-on multiplié ?'


def petit(texte, signe):
    s, o = hb(signe)
    return variation(texte + ' Il a été multiplié par $?$.', [var('t', '1..9')], [nombre('{{eval:1%st/100;d}}' % s, [
        err('{{eval:1%st/10;d}}' % s, 'Dixièmes au lieu de centièmes', 'Attention à la virgule : pour un pourcentage, on compte en centièmes, pas en dixièmes.'),
        err('{{eval:t/100;d}}', 'Évolution seule', 'Ce nombre donne seulement ce qui change : il faut partir de la quantité entière.'),
        err('{{eval:1%st/100;d}}' % o, 'Sens de l\'évolution', 'Relis le sens de l\'évolution : la quantité augmente-t-elle ou diminue-t-elle ?')])],
        ['${{t}}' + PC + '$, c\'est ${{eval:t/100;d}}$.', 'On calcule $1%s{{eval:t/100;d}}={{eval:1%st/100;d}}$ : c\'est le coefficient multiplicateur.' % (s, s)], H15)


modele('O15a-pourcentage-a-un-chiffre', 'Trouver un coefficient multiplicateur : petits pourcentages', 'Hausse ou baisse de moins de 10 %.', '3-036', [
    petit('Un loyer a augmenté de ${{t}}' + PC + '$.', 1), petit('Un prix a baissé de ${{t}}' + PC + '$.', -1),
    petit('Un salaire a augmenté de ${{t}}' + PC + '$.', 1), petit('Le nombre d\'élèves d\'un collège a diminué de ${{t}}' + PC + '$.', -1),
], [{'t': 4}, {'t': 3}, {'t': 2}, {'t': 6}], delay=30)

# --- O16a, O16b : du coefficient au pourcentage -----------------------------------------------------------------------
H16 = 'Compare ce nombre à $1$. Si la quantité valait $100$ au départ, combien vaudrait-elle maintenant ?'


def retour(signe, t, fin=''):
    s, o = hb(signe)
    return variation('Une quantité est multipliée par ${{eval:1%st/100;d}}$. C\'est :\n\n' % s + SENS + '\n\nElle est de $?' + PC + '$.', [var('t', t)], [
        case('0' if signe > 0 else '1', [err('1' if signe > 0 else '0', 'Sens de l\'évolution', 'Compare ce nombre à un : plus grand, la quantité augmente ; plus petit, elle diminue.')]),
        nombre('{{t}}', [err('{{eval:100%st}}' % s, 'Coefficient recopié', 'C\'est ce que devient une quantité de 100 : il reste à trouver ce qui a changé.'),
                         err('{{eval:t/100;d}}', 'Pas en pourcentage', 'Écris ce nombre en pourcentage : compte les centièmes.')])],
        ['${{eval:1%st/100;d}}$ est plus %s que $1$ : c\'est une %s.' % (s, 'grand' if signe > 0 else 'petit', 'augmentation' if signe > 0 else 'diminution'),
         ('${{eval:1+t/100;d}}-1={{eval:t/100;d}}$' if signe > 0 else '$1-{{eval:1-t/100;d}}={{eval:t/100;d}}$') + ', soit ${{t}}' + PC + '$.'], H16, ['100%st != t' % s])


modele('O16a-coefficient-plus-grand-que-1', 'Retrouver le pourcentage d\'une évolution : cas 1', 'Coefficient plus grand que 1.', '3-036',
       [retour(1, '11..19|21..29|31..39|45|55|75'), retour(1, '10|20|30|40|50|60'), retour(1, '2..9')], [{'t': 35}, {'t': 20}, {'t': 5}], delay=40)
modele('O16b-coefficient-plus-petit-que-1', 'Retrouver le pourcentage d\'une évolution : cas 2', 'Coefficient plus petit que 1.', '3-063',
       [retour(-1, '11..19|21..29|31..39|45|55|65'), retour(-1, '10|20|30|40|60|70'), retour(-1, '2..9')], [{'t': 15}, {'t': 30}, {'t': 4}], delay=40)

# --- O17a, O17b : de quel pourcentage ? --------------------------------------------------------------------------------
H17 = 'Par quel nombre a-t-on multiplié la quantité de départ ? Divise la nouvelle valeur par l\'ancienne.'


def taux(texte, signe):
    s, o = hb(signe)
    return variation(texte + ' C\'est :\n\n' + SENS + '\n\nElle est de $?' + PC + '$.', [var('m', '2..15'), var('a', 'eval:20*m'), var('t', '5|10|15|20|25|30|35|40|45'), var('b', 'eval:a%sa*t/100' % s)], [
        case('0' if signe > 0 else '1', [err('1' if signe > 0 else '0', 'Sens de l\'évolution', 'Compare la valeur de départ et la nouvelle valeur.')]),
        nombre('{{t}}', [err('{{eval:%s}}' % ('b-a' if signe > 0 else 'a-b'), 'Différence', 'C\'est la différence entre les deux valeurs : compare-la à la valeur de départ.'),
                         err('{{eval:100%st}}' % s, 'Quotient seul', 'Tu as comparé la nouvelle valeur à l\'ancienne : il reste à trouver ce qui a changé.'),
                         err('{{eval:t/100;d}}', 'Pas en pourcentage', 'Écris ce nombre en pourcentage : compte les centièmes.')])],
        ['On divise la nouvelle valeur par l\'ancienne : ${{b}}\\div{{a}}={{eval:1%st/100;d}}$.' % s,
         ('${{eval:1+t/100;d}}-1={{eval:t/100;d}}$' if signe > 0 else '$1-{{eval:1-t/100;d}}={{eval:t/100;d}}$') + ' : c\'est une %s de ${{t}}' % ('augmentation' if signe > 0 else 'diminution') + PC + '$.'],
        H17, differents('t', 'b-a' if signe > 0 else 'a-b', '100%st' % s))


TEXTES = ['Le prix d\'un article passe de ${{a}}$ euros à ${{b}}$ euros.', 'Le nombre de membres d\'un club passe de ${{a}}$ à ${{b}}$.', 'La population d\'un village passe de ${{a}}$ à ${{b}}$ habitants.']
modele('O17a-de-quel-pourcentage-hausse', 'Calculer de quel pourcentage une quantité a changé : cas 1', 'La quantité augmente.', '3-036', [taux(x, 1) for x in TEXTES],
       [{'m': 4, 't': 15}, {'m': 3, 't': 5}, {'m': 8, 't': 25}], delay=60)
modele('O17b-de-quel-pourcentage-baisse', 'Calculer de quel pourcentage une quantité a changé : cas 2', 'La quantité diminue.', '3-063', [taux(x, -1) for x in TEXTES],
       [{'m': 4, 't': 15}, {'m': 3, 't': 5}, {'m': 8, 't': 25}], delay=60)

# --- O18a, O18b, O18c : l'évolution est une fonction linéaire --------------------------------------------------------------
H18 = 'Par quel nombre multiplie-t-on la quantité de départ $x$ ?'


def fonction(texte, signe, t):
    s, o = hb(signe)
    return variation(texte + '\n\n$f(x)=?$', [var('t', t)], [expression('{{eval:1%st/100;d}}x' % s, [
        err('{{eval:t/100;d}}x', 'Évolution seule', 'C\'est seulement ce qui change : il faut partir de la quantité entière.'),
        err('x%s{{t}}' % s, 'Pourcentage pris comme un nombre', 'Un pourcentage dépend de la quantité de départ : on ne l\'ajoute pas et on ne le retire pas comme un nombre.'),
        err('{{eval:1%st/100;d}}x' % o, 'Sens de l\'évolution', 'Relis le sens de l\'évolution : la quantité augmente-t-elle ou diminue-t-elle ?')])],
        ['Le coefficient multiplicateur est $1%s{{eval:t/100;d}}={{eval:1%st/100;d}}$.' % (s, s), 'Donc $f(x)={{eval:1%st/100;d}}x$.' % s], H18)


GRANDS, PETITS = '12|15|18|20|25|30|35|40', '2..9'
A18 = ['Un magasin @ tous ses prix de ${{t}}' + PC + '$. Un article coûtait $x$ euros ; il coûte maintenant $f(x)$ euros.',
       'Un club comptait $x$ membres. Leur nombre a @ de ${{t}}' + PC + '$ : il y en a maintenant $f(x)$.',
       'Un loyer de $x$ euros @ de ${{t}}' + PC + '$. Le nouveau loyer est de $f(x)$ euros.']
modele('O18a-fonction-d-une-hausse', 'Écrire la fonction linéaire d\'une évolution en pourcentage : cas 1', 'La quantité augmente.', '3-036',
       [fonction(t.replace('@', v), 1, d) for t, v, d in zip(A18, ['augmente', 'augmenté', 'augmente'], [GRANDS, GRANDS, PETITS])], [{'t': 15}, {'t': 20}, {'t': 3}], delay=45)
modele('O18b-fonction-d-une-baisse', 'Écrire la fonction linéaire d\'une évolution en pourcentage : cas 2', 'La quantité diminue.', '3-063',
       [fonction(t.replace('@', v), -1, d) for t, v, d in zip(A18, ['baisse', 'diminué', 'baisse'], [GRANDS, GRANDS, PETITS])], [{'t': 15}, {'t': 20}, {'t': 3}], delay=45)


def envers(signe):
    s, o = hb(signe)
    bon, autre = ('augmentation', 'diminution') if signe > 0 else ('diminution', 'augmentation')
    RECOPIE = ('Coefficient recopié', 'Tu as lu le coefficient comme un pourcentage : compare-le d\'abord à un.')
    return variation('La fonction $f$ est définie par $f(x)={{eval:1%st/100;d}}x$. Quelle évolution traduit-elle ?\n\n' % s
                     + choix(['une %s de ${{t}}' % bon + PC + '$', 'une %s de ${{t}}' % autre + PC + '$', 'une augmentation de ${{eval:100%st}}' % s + PC + '$', 'une diminution de ${{eval:100%st}}' % s + PC + '$']), [var('t', '5..9|12|15|20|25|30|35|40')],
                     [case('0', [err('1', 'Sens de l\'évolution', 'Compare le coefficient à un : plus grand, la quantité augmente ; plus petit, elle diminue.'), err('2', *RECOPIE), err('3', *RECOPIE)])],
                     ['${{eval:1%st/100;d}}=1%s{{eval:t/100;d}}$ : la fonction traduit une %s de ${{t}}' % (s, s, bon) + PC + '$.'], 'Calcule l\'image de $100$ : que devient une quantité de $100$ ?')


modele('O18c-evolution-d-une-fonction', 'Trouver l\'évolution traduite par une fonction linéaire', 'De la formule au pourcentage.', '3-036', [envers(1), envers(-1)], [{'t': 15}, {'t': 15}], delay=40)
