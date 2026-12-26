"""Ajoute les erreurs prévues à 9 modèles publiés repris dans les séries du chapitre de l'ajustement (Tle compl.).

Chantier series-tcomp-ajustement, lot p13 (nuage de points, point moyen, déciles, modèles de 2de de la
Préparation). Source : l'instantané de prod `scripts/questions/tcomp-series-ajustement-publies/` ; sortie :
`scripts/questions/tcomp-series-ajustement-erreurs/` (dossier partagé avec un autre lot : ce script n'écrit que ses
9 ids).

Seuls changent : `expectedErrors` des cases signalées par `question:specs` (« aucune erreur prévue ») sur les
variations RETENUES dans les séries, et les `testSpecs` (une spec `incorrect` par erreur, avec son message, ajoutée à
la fin). Rien d'autre.

Messages sans formule, pour qu'ils ne soient pas réécrits à la résolution. Une erreur n'est retenue que si elle ne
peut égaler la bonne réponse sur aucun tirage (plages et conditions des variables). Cases à moins de trois erreurs :
la raison est écrite en commentaire au-dessus de la case.

Variations laissées sans erreur (non retenues dans les séries) : 7d6cf480 v2, 7f308eb4 v3 et v4, a4de4154 v2,
ba0925ce v2 et v3 (numérotées depuis 1, comme `question:specs`).

Usage : python3 docs/wip/questions/series-tcomp-ajustement-erreurs-p13.py
"""
import copy
import json
import os

SOURCE = 'scripts/questions/tcomp-series-ajustement-publies'
SORTIE = 'scripts/questions/tcomp-series-ajustement-erreurs'


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


# ---------------------------------------------------------------------------------------------
# Messages
# ---------------------------------------------------------------------------------------------

M_ECHANGE = "Tu as échangé les deux coordonnées : l'abscisse du point moyen est la moyenne des x, son ordonnée la" \
            ' moyenne des y.'
M_SOMME = 'Tu as donné la somme des valeurs : pour la moyenne, il reste à la diviser par le nombre de valeurs.'
M_N_MOINS_UN = 'On divise la somme par le nombre de valeurs : compte-les à nouveau, sans en oublier.'

M_GRADUATION = "Ta lecture est décalée d'une graduation : pars d'une graduation de l'axe des notes et compte les" \
               ' carreaux jusqu\'au point.'

M_D9_LU_A_10 = 'Tu as lu le premier décile : D9 se lit en abscisse, sous le point d\'ordonnée 90 %.'
M_D9_FREQUENCE = 'Tu as donné une fréquence : le décile se lit en abscisse, sous le point d\'ordonnée 90 %.'
M_D9_FIN = 'Tu as lu la fin du polygone, à 100 % : D9 se lit sous le point d\'ordonnée 90 %.'

M_ORDRE_DIFFERENCES = 'Les deux différences se font dans le même ordre : ordonnée de B moins ordonnée de A, sur' \
                      ' abscisse de B moins abscisse de A.'
M_INVERSE_ET_ORDRE = 'La pente, c\'est le déplacement vertical sur le déplacement horizontal, avec les deux' \
                     ' différences dans le même ordre.'

M_SIGNE_PENTE = 'Regarde le sens de la droite : si elle monte de gauche à droite, la pente est positive ; si elle' \
                ' descend, elle est négative.'
M_ORDONNEE_EN_A = "L'ordonnée à l'origine se lit là où la droite coupe l'axe des ordonnées, pour x égal à 0, pas au" \
                  ' point A.'
M_PENTE_INVERSEE = 'La pente, c\'est le déplacement vertical divisé par le déplacement horizontal, pas l\'inverse.'
M_DEPLACEMENT_VERTICAL = 'Il reste à diviser le déplacement vertical par le déplacement horizontal entre A et B.'

M_SIGNE_PRODUIT = 'Vérifie le signe du produit du coefficient de x par l\'abscisse : règle des signes.'
M_CONSTANTE_OUBLIEE = 'Il manque le terme constant de l\'équation : ajoute-le après le produit.'
M_SIGNE_CONSTANTE = 'Le terme constant garde son signe : recopie-le tel qu\'il est dans l\'équation.'

M_QUARTILE_INVERSE = 'Au moins 25 % des valeurs sont inférieures ou égales au premier quartile, au moins 75 % au' \
                     ' troisième : vérifie quel quartile est donné.'
M_MEDIANE = 'La moitié des valeurs, c\'est pour la médiane : un quartile correspond à 25 % ou à 75 %.'

M_MOYENNE_DES_DEUX = "Tu as fait la moyenne de l'ancienne moyenne et de la valeur ajoutée : elles ne pèsent pas" \
                     ' autant. Repars de la somme des valeurs.'
M_ANCIEN_EFFECTIF = 'Après l\'ajout, la série compte une valeur de plus : divise par le nouvel effectif.'
M_MOYENNE_POUR_SOMME = 'La moyenne ne remplace pas la somme : multiplie d\'abord la moyenne par le nombre de valeurs' \
                       ' pour retrouver leur somme.'

M_INCHANGEE = 'Chaque note augmente : la moyenne augmente du même nombre de points.'
M_MULTIPLIEE = 'On ajoute des points à chaque note, on ne la multiplie pas : la moyenne augmente du nombre de points' \
               ' ajoutés.'
M_DIXIEMES = 'Tu as ajouté les points aux dixièmes : ce sont des points entiers, ajoute-les aux unités.'

# ---------------------------------------------------------------------------------------------
# Erreurs : id8 → [(variation, case, [erreurs])], variation et case comptées depuis 0
# ---------------------------------------------------------------------------------------------

Y5 = '{{eval:(y1+y2+y3+y4+y5)/5}}'
Y6 = '{{eval:(y1+y2+y3+y4+y5+y6)/6}}'
P_SI = '{{if:p!=0|{{p;+}}}}'

ERREURS = {
    '1c65d58e': [
        # v1 : x̄ = 3, ȳ entre 15 et 30 : l'échange, la somme (15) et la division par 4 ne tombent jamais juste.
        (0, 0, [E(Y5, M_ECHANGE, 'x̄ et ȳ échangés'), E('15', M_SOMME, 'Somme non divisée'),
                E('\\dfrac{15}{4}', M_N_MOINS_UN, 'Divisé par n − 1')]),
        (0, 1, [E('3', M_ECHANGE, 'x̄ et ȳ échangés'), E('{{eval:y1+y2+y3+y4+y5}}', M_SOMME, 'Somme non divisée'),
                E('{{eval:(y1+y2+y3+y4+y5)/4}}', M_N_MOINS_UN, 'Divisé par n − 1')]),
        # v2 : deux erreurs par case. « x̄ et ȳ échangés » est écarté : les x et les y sont tirés sans lien, leurs
        # sommes peuvent être égales (x = 1, 2, 3, 4 et y de somme 10), et l'échange donnerait alors la bonne réponse.
        (1, 0, [E('{{eval:x1+x2+x3+x4}}', M_SOMME, 'Somme non divisée'),
                E('{{eval:(x1+x2+x3+x4)/3}}', M_N_MOINS_UN, 'Divisé par n − 1')]),
        (1, 1, [E('{{eval:y1+y2+y3+y4}}', M_SOMME, 'Somme non divisée'),
                E('{{eval:(y1+y2+y3+y4)/3}}', M_N_MOINS_UN, 'Divisé par n − 1')]),
        # v3 : x̄ = 3,5, ȳ entre 52,5 et 62,5.
        (2, 0, [E(Y6, M_ECHANGE, 'x̄ et ȳ échangés'), E('21', M_SOMME, 'Somme non divisée'),
                E('\\dfrac{21}{5}', M_N_MOINS_UN, 'Divisé par n − 1')]),
        (2, 1, [E('\\dfrac{7}{2}', M_ECHANGE, 'x̄ et ȳ échangés'),
                E('{{eval:y1+y2+y3+y4+y5+y6}}', M_SOMME, 'Somme non divisée'),
                E('{{eval:(y1+y2+y3+y4+y5+y6)/5}}', M_N_MOINS_UN, 'Divisé par n − 1')]),
    ],
    '7461bb44': [
        # v1 : deux erreurs (lecture décalée d'une graduation, au-dessus et au-dessous). Écartées : la note de
        # l'abscisse voisine (les six notes sont tirées sans lien, deux voisines peuvent être égales) et l'abscisse
        # rendue au lieu de l'ordonnée (k va de 2 à 6, les notes de 4 à 19 : égales pour k = 4, 5 ou 6).
        (0, 0, [E('{{eval:y1*(1-min(abs(k-1),1))+y2*(1-min(abs(k-2),1))+y3*(1-min(abs(k-3),1))'
                  '+y4*(1-min(abs(k-4),1))+y5*(1-min(abs(k-5),1))+y6*(1-min(abs(k-6),1))+1}}',
                  M_GRADUATION, 'Une graduation au-dessus'),
                E('{{eval:y1*(1-min(abs(k-1),1))+y2*(1-min(abs(k-2),1))+y3*(1-min(abs(k-3),1))'
                  '+y4*(1-min(abs(k-4),1))+y5*(1-min(abs(k-5),1))+y6*(1-min(abs(k-6),1))-1}}',
                  M_GRADUATION, 'Une graduation au-dessous')]),
    ],
    'd0970fef': [
        # v5, case 2 (D9) : D9 = x0 + (6 − q)h, D1 = x0 + ph avec p, q ⩽ 2 ; la fin du polygone est x0 + 6h ;
        # D9 ⩽ 39 < 90.
        (4, 1, [E('{{dun}}', M_D9_LU_A_10, 'Lu à 10 %'), E('90', M_D9_FREQUENCE, 'Fréquence'),
                E('{{eval:x0+6*h}}', M_D9_FIN, 'Fin du polygone')]),
    ],
    '7d6cf480': [
        # v1 : deux erreurs. Δx / Δy (1/k) est écarté : k = ±1 donne la bonne réponse. « Signe » et « yB − yA sur
        # xA − xB » donnent la même valeur (−k) : une seule erreur.
        (0, 0, [E('{{eval:-(k)}}', M_ORDRE_DIFFERENCES, 'Différences croisées'),
                E('{{eval:-1/(k)}}', M_INVERSE_ET_ORDRE, 'Δx / Δy, différences croisées')]),
    ],
    'f5585668': [
        # v1 : deux erreurs. Écartées : la pente inversée (m = ±1 donne la bonne réponse), le signe de p (p = 0),
        # m et p échangés (m = p = 1 est un tirage permis).
        (0, 0, [E('y={{eval:-(m)}}x{{p;+}}', M_SIGNE_PENTE, 'Signe de la pente'),
                E('y={{m}}x{{eval:(m)+(p);+}}', M_ORDONNEE_EN_A, 'Ordonnée à l\'origine lue en A (x = 1)')]),
        # v2 : pente n/q avec |n| < q, jamais ±1 ; l'ordonnée « lue à x = 1 » n'a pas de sens ici (A et B sont en
        # ±q), remplacée par le déplacement vertical non divisé (2n).
        (1, 0, [E('y={{if:n<0|-}}\\frac{ {{q}} }{ {{eval:abs(n)}} }x' + P_SI, M_PENTE_INVERSEE, 'Pente inversée'),
                E('y={{if:n>0|-}}\\frac{ {{eval:abs(n)}} }{ {{q}} }x' + P_SI, M_SIGNE_PENTE, 'Signe de la pente'),
                E('y={{eval:2*(n)}}x' + P_SI, M_DEPLACEMENT_VERTICAL, 'Déplacement vertical seul')]),
    ],
    '7f308eb4': [
        # v2 : m x_A ≠ 0 et p ≠ 0 sur tous les tirages.
        (1, 0, [E('{{eval:-(m)*(xa)+(p)}}', M_SIGNE_PRODUIT, 'Signe du produit'),
                E('{{eval:(m)*(xa)}}', M_CONSTANTE_OUBLIEE, 'Terme constant oublié'),
                E('{{eval:(m)*(xa)-(p)}}', M_SIGNE_CONSTANTE, 'Signe du terme constant')]),
    ],
    '82ba1365': [
        # v2 : deux erreurs. n est toujours un multiple de 4 : « n/4 sans arrondi » n'a pas de tirage où il diffère
        # de l'erreur 25 % ↔ 75 %. Écartées : le pourcentage lui-même (n = 100 donne 25 ou 75, la bonne réponse), la
        # valeur du quartile (q de 8 à 40 peut valoir n/4 ou 3n/4), le complément (même valeur que 25 % ↔ 75 %).
        (1, 0, [E('{{eval:(n)*(3-2*(g))/4}}', M_QUARTILE_INVERSE, '25 % et 75 % confondus'),
                E('{{eval:(n)/2}}', M_MEDIANE, 'Médiane')]),
    ],
    'a4de4154': [
        # v1 : (m + v)/2 n'égale la bonne réponse que si n = 1 ou v = m (exclus) ; les deux autres, jamais
        # (n ⩾ 4, somme positive).
        (0, 0, [E('{{eval:((m)+(v))/2}}', M_MOYENNE_DES_DEUX, 'Moyenne des deux'),
                E('{{eval:((n)*(m)+(v))/(n)}}', M_ANCIEN_EFFECTIF, 'Ancien effectif'),
                E('{{eval:((m)+(v))/((n)+1)}}', M_MOYENNE_POUR_SOMME, 'Moyenne prise pour la somme')]),
    ],
    'ba0925ce': [
        # v1 : b ⩾ 1 ; m/10 × b = m/10 + b n'a pas de solution pour m de 80 à 140.
        (0, 0, [E('{{eval:(m)/10;d}}', M_INCHANGEE, 'Moyenne inchangée'),
                E('{{eval:(m)*(b)/10;d}}', M_MULTIPLIEE, 'Moyenne multipliée'),
                E('{{eval:((m)+(b))/10;d}}', M_DIXIEMES, 'Ajouté aux dixièmes')]),
    ],
}

# Specs : id8 → [(variation, variables, réponses, message)]
V1C_0 = {'y1': 12, 'y2': 15, 'y3': 19, 'y4': 22, 'y5': 27}                          # G(3 ; 19)
V1C_1 = {'x1': 1, 'x2': 3, 'x3': 6, 'x4': 10, 'y1': 5, 'y2': 8, 'y3': 12, 'y4': 15}  # G(5 ; 10)
V1C_2 = {'y1': 45, 'y2': 50, 'y3': 55, 'y4': 60, 'y5': 62, 'y6': 70}                # G(3,5 ; 57)
V74 = {'k': 4, 'y1': 7, 'y2': 9, 'y3': 10, 'y4': 13, 'y5': 12, 'y6': 16}            # 13
VD0 = {'a': 4, 'b': 5, 'h': 4, 'm': 10, 'p': 2, 'q': 1, 'u': 3, 'w': 3, 'c1': 4, 'c2': 10, 'c3': 50, 'c4': 75,
       'c5': 90, 'x0': 12, 'dun': 20, 'dneuf': 32}                                   # 20, 32, 1,6
V7D = {'k': 3, 'ax': 1, 'ay': 2, 'dx': 2, 'dy': 6}                                   # 3
VF5_0 = {'m': 2, 'p': 1}                                                             # y = 2x + 1
VF5_1 = {'n': 2, 'p': 1, 'q': 3}                                                     # y = 2/3 x + 1
V7F = {'m': -3, 'p': 2, 'xa': -2}                                                    # 8
V82 = {'g': 1, 'n': 40, 'q': 15}                                                     # 30
VA4 = {'n': 5, 'm': 10, 'v': 16}                                                     # 11
VBA = {'m': 112, 'b': 2}                                                             # 13,2
SPECS = {
    '1c65d58e': [
        (0, V1C_0, ['19', '19'], M_ECHANGE), (0, V1C_0, ['15', '19'], M_SOMME),
        (0, V1C_0, ['\\frac{15}{4}', '19'], M_N_MOINS_UN),
        (0, V1C_0, ['3', '3'], M_ECHANGE), (0, V1C_0, ['3', '95'], M_SOMME),
        (0, V1C_0, ['3', '\\frac{95}{4}'], M_N_MOINS_UN),
        (1, V1C_1, ['20', '10'], M_SOMME), (1, V1C_1, ['\\frac{20}{3}', '10'], M_N_MOINS_UN),
        (1, V1C_1, ['5', '40'], M_SOMME), (1, V1C_1, ['5', '\\frac{40}{3}'], M_N_MOINS_UN),
        (2, V1C_2, ['57', '57'], M_ECHANGE), (2, V1C_2, ['21', '57'], M_SOMME),
        (2, V1C_2, ['4.2', '57'], M_N_MOINS_UN),
        (2, V1C_2, ['3.5', '3.5'], M_ECHANGE), (2, V1C_2, ['3.5', '342'], M_SOMME),
        (2, V1C_2, ['3.5', '68.4'], M_N_MOINS_UN),
    ],
    '7461bb44': [
        (0, V74, ['14'], M_GRADUATION), (0, V74, ['12'], M_GRADUATION),
    ],
    'd0970fef': [
        (4, VD0, ['20', '20', '1,6'], M_D9_LU_A_10), (4, VD0, ['20', '90', '1,6'], M_D9_FREQUENCE),
        (4, VD0, ['20', '36', '1,6'], M_D9_FIN),
    ],
    '7d6cf480': [
        (0, V7D, ['-3'], M_ORDRE_DIFFERENCES), (0, V7D, ['-\\frac{1}{3}'], M_INVERSE_ET_ORDRE),
    ],
    'f5585668': [
        (0, VF5_0, ['y=-2x+1'], M_SIGNE_PENTE), (0, VF5_0, ['y=2x+3'], M_ORDONNEE_EN_A),
        (1, VF5_1, ['y=\\frac{3}{2}x+1'], M_PENTE_INVERSEE), (1, VF5_1, ['y=-\\frac{2}{3}x+1'], M_SIGNE_PENTE),
        (1, VF5_1, ['y=4x+1'], M_DEPLACEMENT_VERTICAL),
    ],
    '7f308eb4': [
        (1, V7F, ['-4'], M_SIGNE_PRODUIT), (1, V7F, ['6'], M_CONSTANTE_OUBLIEE), (1, V7F, ['4'], M_SIGNE_CONSTANTE),
    ],
    '82ba1365': [
        (1, V82, ['10'], M_QUARTILE_INVERSE), (1, V82, ['20'], M_MEDIANE),
    ],
    'a4de4154': [
        (0, VA4, ['13'], M_MOYENNE_DES_DEUX), (0, VA4, ['13.2'], M_ANCIEN_EFFECTIF),
        (0, VA4, ['\\frac{13}{3}'], M_MOYENNE_POUR_SOMME),
    ],
    'ba0925ce': [
        (0, VBA, ['11.2'], M_INCHANGEE), (0, VBA, ['22.4'], M_MULTIPLIEE), (0, VBA, ['11.4'], M_DIXIEMES),
    ],
}


def spec_json(vi, variables, answers, message):
    return {'description': 'Erreur prévue : ' + message, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables.items()}, 'answers': answers,
            'expected': {'status': 'incorrect', 'expectedErrorMessage': message}}


os.makedirs(SORTIE, exist_ok=True)
for id8, cases in ERREURS.items():
    with open(os.path.join(SOURCE, id8 + '.json'), encoding='utf-8') as f:
        m = json.load(f)
    m = copy.deepcopy(m)
    for vi, ci, erreurs in cases:
        blank = m['variations'][vi]['blanks'][ci]
        assert not blank.get('expectedErrors'), f'{id8} v{vi + 1} case {ci + 1} a déjà des erreurs prévues'
        blank['expectedErrors'] = erreurs
    m['testSpecs'] = m.get('testSpecs', []) + [spec_json(*s) for s in SPECS[id8]]
    with open(os.path.join(SORTIE, id8 + '.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
print(len(ERREURS), 'modèles écrits dans', SORTIE)
