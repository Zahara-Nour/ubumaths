# Découpage et composition des séries de « Ajouter la même quantité : la variation linéaire » (1re générale)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : 15 points reliés au modèle de chapitre 33488b06.
#   Suites › Suites arithmétiques (7ed1251c) : 015, 018, 049 ; › définition (6ae0c243) : 013 ; › terme général
#   (51c396af) : 014 ; Suites › Généralités sur les suites › représentation graphique (320aaed2) : 016, 019, 050 ;
#   Fonctions affines › expression et droite (7e573da7) : 020, 051 ; › coefficient directeur et ordonnée à l'origine
#   (e3f91bf9) : 064 ; Géométrie repérée › équations de droites (d04f8c65) : 063 ;
#   Suites › Modèles d'évolution (2e8fffa8) : 017, 048 ; › seuil (a751dbea) : 021.
# BO 1re générale : ni démonstration ni algorithme dans « Variation linéaire » ; pas de somme de termes ; notation u(n)
# avant u_n ; fonctions affines « travail succinct » (remobiliser la 2de) ; sens de variation mis en parallèle.
P1, P2, P3 = 'Suites arithmétiques', 'Fonctions affines', 'Modéliser une croissance linéaire'
SA, TG, RG = 'Suites arithmétiques', 'terme général', 'représentation graphique'
ED, CD = 'expression et droite', "coefficient directeur et ordonnée à l'origine"
ME, SE = "Modèles d'évolution", 'seuil'
NIVEAU = '1ère G'
S = [
 # ── Partie 1 : Suites arithmétiques ─────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Définition et sens de variation', r=SA, t='Cours',
  m=[('cd169e7f', 1), ('98962cae', 2), ('0e64a8b0', 3)], ecrire=[],
  note="Carte « définition » (1re spé), 2 vrai/faux, sens de variation selon la raison (1re techno, notation u(n) "
       "du BO). 5 questions + 1 carte."),
 dict(p=P1, g='Définition et sens de variation', r=SA, t='Méthodes',
  m=[('86db3cc4', 3), ('2e6b5733', 3)], ecrire=[],
  note="Quel calcul pour reconnaître une suite arithmétique, et quel argument pour dire qu'elle ne l'est pas."),
 dict(p=P1, g='Définition et sens de variation', r=SA, t='Applications',
  m=[('61e2ac1f', 2), ('f63408c5', 2), ('d2943133', 1, [0, 1, 4]), ('1315d326', 1), ('7247dbb0', 1),
     ('337d31c3', 1), ('5cb7f6ce', 3)], ecrire=[],
  note="11 questions : reconnaître (premiers termes, récurrence, forme explicite), raison, terme suivant ou "
       "précédent, sens de variation. d2943133 : v1, v2, v5 (les v3, v4, v6 parlent de qⁿ et kⁿ, vus au ch. 4). "
       "Un peu plus d'une dizaine : trois façons de reconnaître et le sens de variation ne se remplacent pas."),
 dict(p=P1, g='Terme de rang n', r=TG, t='Cours',
  m=[('74333045', 2, [0, 1]), ('d60b13b6', 1), ('d3e06ee8', 2)], ecrire=[],
  note="Formule u_n = u_0 + nr et u_n = u_1 + (n − 1)r (v3, u_p, écartée), la carte, 2 vrai/faux."),
 dict(p=P1, g='Terme de rang n', r=TG, t='Méthodes',
  m=[('37c78d5e', 2, [0, 1])], ecrire=[
  "M1 · « Méthode : quel calcul pour un terme de rang donné ? » (choix simple, 3 var. : u(0) et r connus, u(50) "
  "= u(0) + 50r ; u(1) et r connus, u(50) = u(1) + 49r ; u(3) et u(7) connus, d'abord la raison (u(7) − u(3))/4 ; "
  "pièges : u(0) + 49r, u(1) + 50r, r × 50, calculer les 50 termes un par un) ×3 — 1GEN-049"],
  note="37c78d5e v1, v2 (récurrence ou explicite ; v3, arithmético-géométrique, écartée). 5 questions."),
 dict(p=P1, g='Terme de rang n', r=TG, t='Applications',
  m=[('7703e625', 2, [0, 1, 3]), ('65e96f31', 3), ('373fc5b4', 2), ('a8b51d16', 1), ('8ed02829', 1),
     ('c23840b6', 1), ('0af4bf32', 1, [0])], ecrire=[],
  note="11 questions : terme d'une suite définie par une relation fonctionnelle (7703e625 v1, v2, v4 : 1GEN-018), "
       "terme général, terme de rang donné, raison par deux termes, conjecture. Un peu plus d'une dizaine : "
       "relation fonctionnelle et relation de récurrence sont deux capacités du BO."),
 dict(p=P1, g='Représentation graphique des termes', r=RG, t='Cours',
  m=[('b0992067', 3)], ecrire=[],
  note="Points alignés, fonction affine associée, coefficient directeur = raison. 3 questions."),
 dict(p=P1, g='Représentation graphique des termes', r=RG, t='Applications',
  m=[('96668141', 3), ('817d257f', 2), ('8d4e5302', 2), ('bd27e002', 2, [1, 2])], ecrire=[],
  note="Placer les termes, associer un nuage, lire u(0) et r, droite qui porte les points (bd27e002 v2, v3). "
       "9 questions."),
 dict(p=P1, g=None, r='Suites', t='Bilan',
  m=[('98962cae', 1), ('0e64a8b0', 1), ('86db3cc4', 1), ('2e6b5733', 1), ('61e2ac1f', 1), ('f63408c5', 1),
     ('1315d326', 1), ('5cb7f6ce', 1), ('74333045', 1, [0, 1]), ('d3e06ee8', 1), ('37c78d5e', 1, [0, 1]),
     ('7703e625', 1, [0, 1, 3]), ('65e96f31', 1), ('373fc5b4', 1), ('a8b51d16', 1), ('b0992067', 1),
     ('96668141', 1), ('8d4e5302', 1), ('bd27e002', 1, [1, 2])], ecrire=[],
  note="Une question par notion, sans carte. Notion : « Suites » (nœud commun de « Suites arithmétiques » et de "
       "« Généralités › représentation graphique »)."),
 # ── Partie 2 : Fonctions affines ────────────────────────────────────────────────────────────────────────
 dict(p=P2, g="Droite d'une fonction affine", r=ED, t='Cours',
  m=[('6dbcc10a', 1), ('c6a30a08', 3)], ecrire=[
  "C1 · « Cours : sens de variation d'une fonction affine » (choix, 3 var. : m > 0 → croissante ; m < 0 → "
  "décroissante ; m = 0 → constante ; une variation met en parallèle la suite arithmétique de raison r et la "
  "fonction x ↦ rx + u(0), même sens de variation ; pièges : le signe de p, « on ne peut pas savoir ») ×3 — "
  "1GEN-051"],
  note="Carte de 3e, 3 vrai/faux sur la droite, et le sens de variation, que le BO demande de mettre en parallèle "
       "avec celui des suites : aucun Cours ne le dit. 6 questions + 1 carte."),
 dict(p=P2, g="Droite d'une fonction affine", r=ED, t='Méthodes',
  m=[('3b107d4d', 2), ('bd86ee42', 3)], ecrire=[],
  note="Quels points placer pour tracer, comment lire a et b sur la droite. 5 questions."),
 dict(p=P2, g="Droite d'une fonction affine", r=ED, t='Applications',
  m=[('216555e7', 3), ('e17ce5be', 3), ('7c0ee046', 2, [0, 1, 2, 3, 4, 5, 6, 7]), ('51a8db37', 2)], ecrire=[],
  note="Tracer (1GEN-020), lire sur la droite (1GEN-051), sens de variation par l'expression (7c0ee046, 2de, "
       "sans la v9 du tableau de variations), lire l'expression. 10 questions."),
 dict(p=P2, g='Coefficient directeur', r=CD, t='Cours',
  m=[('3d2b0f2b', 1), ('84509189', 4)], ecrire=[],
  note="Carte de 2de (m, p, m = (f(b) − f(a))/(b − a), lecture sur la droite), 4 vrai/faux dont « quand x augmente "
       "de 1, f(x) augmente de m » : le lien taux d'accroissement / coefficient directeur du BO."),
 dict(p=P2, g='Coefficient directeur', r=CD, t='Méthodes',
  m=[('912d267f', 3, [0, 1, 4])], ecrire=[],
  note="Comment trouver m (par deux images, sur la droite) et p. 3 questions."),
 dict(p=P2, g='Coefficient directeur', r=CD, t='Applications',
  m=[('7d6cf480', 3), ('dc5d7cb6', 2), ('ddb2bf4e', 3)], ecrire=[],
  note="Coefficient directeur par deux points (1GEN-064), tracer par un point et la pente (1GEN-063, rangé sous "
       "« Géométrie repérée › équations de droites »), variation de f(x) quand x augmente de h. 8 questions."),
 dict(p=P2, g=None, r='Fonctions affines', t='Bilan',
  m=[('c6a30a08', 1), ('3b107d4d', 1), ('bd86ee42', 1), ('216555e7', 1), ('e17ce5be', 1),
     ('7c0ee046', 1, [0, 1, 2, 3, 4, 5, 6, 7]), ('51a8db37', 1), ('84509189', 1), ('912d267f', 1, [0, 1, 4]),
     ('7d6cf480', 1), ('dc5d7cb6', 1), ('ddb2bf4e', 1)], ecrire=[],
  note="+ C1. Notion « Fonctions affines »."),
 # ── Partie 3 : Modéliser une croissance linéaire ────────────────────────────────────────────────────────
 dict(p=P3, g='Reconnaître et modéliser', r=ME, t='Cours',
  m=[('bb7ea1ae', 2, [0, 1])], ecrire=[
  "C2 · « Cours : phénomène discret ou continu ? » (associer, 2 var. : 4 situations → suite arithmétique ou "
  "fonction affine : versements chaque mois, prix au kilomètre parcouru, rangs d'un théâtre, température "
  "Celsius → Fahrenheit, niveau des océans mesuré chaque année / au cours du temps) ×2 — 1GEN-017",
  "C3 · « Cours : croissance linéaire, vrai ou faux » (vrai/faux, 4 var. : accroissement constant à pas constant "
  "→ croissance linéaire ; une grandeur qui double chaque année croît linéairement (faux) ; les points d'une "
  "croissance linéaire sont alignés ; une croissance linéaire de 3 par an ajoute 30 en 10 ans) ×3 — 1GEN-017"],
  note="bb7ea1ae v1, v2 (même quantité → arithmétique, raison positive → linéaire ; v3, v4 parlent de pourcentage "
       "et de géométrique, vus au ch. 4). Aucun Cours ne parle du discret et du continu. 7 questions."),
 dict(p=P3, g='Reconnaître et modéliser', r=ME, t='Méthodes',
  m=[('54a012bf', 1, [0])], ecrire=[
  "M2 · « Méthode : suite arithmétique ou fonction affine ? » (choix simple, 3 var. : une situation, quel modèle "
  "et pourquoi : u(n) = u(0) + nr pour une grandeur relevée à chaque étape, f(x) = mx + p pour une grandeur qui "
  "varie en continu ; pièges : confondre r et u(0), le pas de temps, un modèle pour un pourcentage) ×2 — 1GEN-048",
  "M3 · « Méthode : un relevé est-il linéaire ? » (choix simple, 3 var. : relevé à pas constant → comparer les "
  "écarts successifs ; relevé à pas irrégulier → comparer les taux d'accroissement (Δy/Δx) ; points sur un "
  "graphique → regarder s'ils sont alignés ; pièges : comparer les quotients, regarder seulement le premier et le "
  "dernier) ×2 — 1GEN-017"],
  note="54a012bf v1 (étapes : l'abonnement ; v2, population en %, écartée). 5 questions."),
 dict(p=P3, g='Reconnaître et modéliser', r=ME, t='Problèmes',
  m=[('45da9678', 2, [0, 3, 6, 7]), ('98c3f740', 2), ('c90fa022', 2), ('103cf8d9', 1),
     ('89594aa7', 1, [0, 1]), ('05edc72b', 1, [0, 1])], ecrire=[
  "P1 · « Problème : degrés Celsius et Fahrenheit » (saisie, 3 var. : 0 °C = 32 °F et 100 °C = 212 °F, "
  "trouver F = 1,8C + 32, convertir une température, température égale dans les deux échelles) — 1GEN-048",
  "P2 · « Problème : niveau moyen des océans » (saisie, 3 var. : hausse de r mm par an depuis une année de "
  "référence, niveau en une année donnée, hausse sur une période, lire r par deux relevés) — 1GEN-048",
  "P3 · « Problème : offre et demande » (saisie, 2 var. : offre et demande affines du prix, prix d'équilibre "
  "et quantité échangée) — 1GEN-048"],
  note="Modéliser dans les contextes du BO : versements, km parcourus, température (45da9678 v1, v4, v7, v8), "
       "accroissement constant, intérêts simples, motifs en croix et carrés d'allumettes (v1, v2 des deux motifs ; "
       "triangle et carré écartés, non linéaires). Celsius-Fahrenheit, océans, offre et demande : situations "
       "du BO sans modèle. 12 questions : chaque contexte du BO une fois. L'impôt (affine par morceaux) écarté : "
       "à proposer en « Pour aller plus loin » si David le veut."),
 dict(p=P3, g='Seuil', r=SE, t='Méthodes', m=[], ecrire=[
  "M4 · « Méthode : problème de seuil d'une croissance linéaire » (étapes à ranger, 2 var. : discret — écrire "
  "u(n) = u(0) + nr, poser u(n) > S, résoudre n > …, prendre le plus petit entier qui convient ; continu — "
  "f(x) = mx + p, poser f(x) ⩾ S, résoudre, conclure dans le contexte) ×2 — 1GEN-021"],
  note="Aucune Méthode sur le seuil sans algorithme (8222c89c parle d'algorithme : hors chapitre). 2 questions."),
 dict(p=P3, g='Seuil', r=SE, t='Applications',
  m=[('eb9517ed', 2)], ecrire=[
  "A1 · « Seuil d'une fonction affine » (saisie, 2 var. : f(x) = mx + p, à partir de quelle valeur de x a-t-on "
  "f(x) ⩾ S (réponse décimale) ; m < 0, f(x) ⩽ S) ×2 — 1GEN-021"],
  note="eb9517ed (plus petit n, suite croissante ou décroissante) et le cas continu. 4 questions."),
 dict(p=P3, g='Seuil', r=SE, t='Problèmes', m=[], ecrire=[
  "P4 · « Problème de seuil d'une croissance linéaire » (saisie, 4 var. : économies qui dépassent un prix, "
  "abonnement plus cher qu'un autre, niveau des océans qui dépasse une cote, réservoir qui se vide) ×3 — "
  "1GEN-021"],
  note="Aucun problème de seuil linéaire en contexte (7314d829 et 1a82af47 sont exponentiels, ch. 4 et 6). "
       "3 questions."),
 dict(p=P3, g=None, r=ME, t='Bilan',
  m=[('bb7ea1ae', 1, [0, 1]), ('54a012bf', 1, [0]), ('45da9678', 1, [0, 3, 6, 7]), ('98c3f740', 1),
     ('c90fa022', 1), ('103cf8d9', 1), ('05edc72b', 1, [0, 1]), ('eb9517ed', 1)], ecrire=[],
  note="+ C2, C3, M2, M3, P1, P2, P3, M4, A1, P4 (chacun une fois). Notion « Modèles d'évolution » (seuil est dessous)."),
]

PREPARATION = [dict(titre=f'{NIVEAU} · Préparation · Fonctions affines et inéquations',
  m=[('15ddcc75', 2, [0, 1, 2, 3]), ('9414e0a3', 2), ('75439740', 2), ('ab668c94', 2, [0, 1, 3])],
  note="Image par une fonction affine, coefficients lus sur l'expression (3e), inéquation ax + b > 0, mise en "
       "inéquation (2de) : ce que demandent le terme de rang n et le seuil. niveauxPreparation : 3, 2.")]

ECARTES = {
 'sommes de termes (9bfe6c4c, 44b32cad…)': "hors programme de 1re générale",
 'démonstrations (a81c4c9f, a9d3af96)': "le BO de 1re générale n'en liste aucune",
 'algorithmes (19961e67, 44196bc2, 8222c89c)': "aucun point du chapitre n'en parle (le seuil à l'outil numérique est au ch. 4)",
 '5dadd081, 01c36f90, 70ace26c, aeb1389d': "parlent de taux constant ou de suite géométrique, vus au ch. 4",
 '70e682f9': "doublon de c90fa022 (même énoncé, réponse oui/non)",
 '9e029e35': "terme éloigné d'une suite non arithmétique : hors chapitre",
 '1354f768, b213f446, 15ddcc75 hors Préparation': "doublons des modèles de 1re générale retenus",
}

NEUFS_EVALUABLES = ['M1', 'C1', 'C2', 'C3', 'M2', 'M3', 'P1', 'P2', 'P3', 'M4', 'A1', 'P4']
CARTES = {'cd169e7f', 'd60b13b6', '6dbcc10a', '3d2b0f2b'}


def quantite_neuf(e):
    for k in ('×3', '×2'):
        if k in e:
            return int(k[1])
    return 1


def total_serie(s):
    existants = sum(q for i, q, *_ in s['m'] if i not in CARTES)
    if s['t'] == 'Bilan':
        neufs = [e for x in S if x['p'] == s['p'] for e in x['ecrire']]
        return existants + len(neufs)
    return existants + sum(quantite_neuf(e) for e in s['ecrire'])


def titre(s):
    if s['t'] == 'Bilan':
        return f"{NIVEAU} · {s['p']} · Bilan"
    return f"{NIVEAU} · {s['g']} · {s['t']}"


if __name__ == '__main__':
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        cartes = sum(q for i, q, *_ in s['m'] if i in CARTES)
        print(f"{titre(s):62} {k:3}" + (f" (+{cartes} carte)" if cartes else ''))
    prep = sum(q for _, q, *_ in PREPARATION[0]['m'])
    print('Préparation', prep, '— total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
