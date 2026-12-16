# Découpage et composition des séries de « Ne pas se laisser piéger par un test : les probabilités conditionnelles » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire (nom, quantité, texte) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Niveau d'emprunt : [3e] = modèle de 3e (`3`) → niveauxAcceptes.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
# Une carte de cours compte pour un item, pas pour une question.
P1, P2, P3, P4, P5 = ('Le modèle probabiliste', 'Loi des grands nombres', 'Probabilité conditionnelle',
                      'Arbres pondérés', 'Inverser le conditionnement')
EA, EV, ECH, FL, SIM = 'Expériences aléatoires', 'événements', 'Échantillonnage', 'fluctuation', 'simulation'
PC, TC, AP, IC = 'Probabilités conditionnelles', 'tableaux croisés', 'arbres pondérés', 'inversion du conditionnement'
S = [
 # ── Partie 1 : le modèle probabiliste (automatismes 2-497 à 500, ensembles 2-406, 2-206, 2-207) ─────────
 dict(p=P1, g='Calculer une probabilité', r=EA, t='Cours', m=[], ecrire=[
  ('C1', 3, "Vrai ou faux « le modèle probabiliste » : une probabilité peut valoir 1,2 (faux) ; la somme des probabilités des issues vaut 1 (vrai) ; P(Ā) = 1 − P(A) (vrai) ; « le dé est équilibré » se démontre en le lançant (faux : c'est une hypothèse du modèle) ; en cas d'équiprobabilité, P(A) = Card(A) ÷ Card(Ω) (vrai) (vrai/faux, 5 var.) — 2-497")],
  note="3 questions, toutes neuves : aucun Cours de 2de sur le modèle ; le BO insiste sur « la loi de probabilité est une hypothèse du modèle »."),
 dict(p=P1, g='Calculer une probabilité', r=EA, t='Applications', m=[('78dcb478', 2, [0, 4, 5, 6]), ('247fddd1', 3), ('1b8ae7a8', 2), ('52796a6c', 2)], ecrire=[],
  note="9 questions, les quatre automatismes du BO : une probabilité entre 0 et 1 (78dcb478, 6e-2de, sans « relier » ni droite graduée) ; évènement contraire (247fddd1, 4e-2de) ; somme des issues, dé truqué (1b8ae7a8) ; Card(A) ÷ Card(Ω) dans une urne (52796a6c)."),
 dict(p=P1, g='Évènements et ensembles', r=EV, t='Applications', m=[('994437aa', 2), ('5676627b', 1), ('776c4918', 2), ('0a1ff14f', 2)], ecrire=[],
  note="7 questions, les points de vocabulaire ensembliste rangés dans ce chapitre : notations Ā et E \\ A (994437aa), complémentaire (5676627b), A privé de B (776c4918), Card d'une réunion (0a1ff14f). Rangement « événements » : les modèles sont sous « Ensembles », mais le groupe sert les probabilités. À compléter : les quatre (aucune erreur prévue)."),
 dict(p=P1, g=None, r=EA, t='Bilan', m=[('78dcb478', 1, [0, 4, 5, 6]), ('247fddd1', 1), ('1b8ae7a8', 1), ('52796a6c', 1), ('994437aa', 1), ('5676627b', 1), ('0a1ff14f', 1)],
  ecrire=[('C1', 1, '')],
  note="7 de l'existant + 1 neuf → 8. Nœud commun : « Expériences aléatoires » (le groupe « Évènements et ensembles » y est rangé)."),
 # ── Partie 2 : loi des grands nombres (2-389, 2-392) et simulation (2-228, 2-230, 2-234) ─────────────────
 dict(p=P2, g='Loi des grands nombres', r=FL, t='Cours', m=[('6df4332a', 1), ('b13443bb', 1)], ecrire=[
  ('C2', 3, "Vrai ou faux « la loi des grands nombres » (version du BO) : « quand n est grand, la fréquence observée est égale à la probabilité » (faux : proche, sauf exception) ; « après 5 Pile de suite, Face a plus de chances de sortir » (faux) ; « sur 10 000 lancers, la fréquence peut, exceptionnellement, s'écarter de p » (vrai) ; « on peut construire un modèle d'une punaise à partir des fréquences observées » (vrai) ; « un modèle construit sur des fréquences est la réalité » (faux : on distingue le modèle et la situation réelle) (vrai/faux, 5 var.) — 2-389")],
  note="Carte + 4 questions : carte de la stabilisation des fréquences [3e] ; un vrai/faux de 3e [3e] ; C2 neuf : « sauf exception » et le modèle ≠ la réalité, ce que la 2de ajoute à la 3e."),
 dict(p=P2, g='Loi des grands nombres', r=FL, t='Méthodes', m=[('84f79eda', 2)], ecrire=[],
  note="2 questions [3e] : estimer une probabilité par une fréquence ; choisir l'estimation faite sur le plus grand nombre d'essais."),
 dict(p=P2, g='Loi des grands nombres', r=FL, t='Applications', m=[('7953dcfc', 2), ('302655b9', 2), ('6f76aeac', 2)], ecrire=[],
  note="6 questions : retrouver qui a fait 20, 100, 10 000 lancers ; quelle affirmation est juste (7953dcfc, 2de) ; lire une stabilisation, estimer une probabilité (302655b9 [3e]) ; se servir d'une probabilité estimée (6f76aeac [3e])."),
 dict(p=P2, g='Simuler en Python', r=SIM, t='Algorithmes', m=[('82607a3c', 3), ('92efdd46', 3), ('1ade63d6', 3)], ecrire=[],
  note="9 questions, les trois points d'algorithmique du chapitre : répéter une fonction qui renvoie un nombre aléatoire (82607a3c, 2-230) ; programmer une expérience aléatoire (92efdd46, 2-234) ; observer la loi des grands nombres (1ade63d6, 2-392). Les trois demandent d'écrire ou compléter une fonction (2-228)."),
 dict(p=P2, g=None, r=ECH, t='Bilan', m=[('b13443bb', 1), ('84f79eda', 1), ('7953dcfc', 2), ('302655b9', 1), ('6f76aeac', 1)],
  ecrire=[('C2', 1, '')],
  note="6 de l'existant + 1 neuf → 7. Sans Python (règle du bilan), sans la carte. Nœud commun : « Échantillonnage »."),
 # ── Partie 3 : probabilité conditionnelle (2-390, 2-395, 2-488, 2-394, 2-396) ────────────────────────────
 dict(p=P3, g='Probabilité conditionnelle', r=PC, t='Cours', m=[('2d926c62', 1), ('526ea067', 3), ('85f4e5b0', 3), ('ad1e88e2', 2), ('f1a41dfa', 1, [0])], ecrire=[],
  note="Carte + 9 questions, toutes de 2de : définition (526ea067), vrai/faux (85f4e5b0), formule du produit (ad1e88e2), P_A(B̄) (f1a41dfa v0). Un peu plus d'une dizaine : quatre modèles de cours distincts, chacun 2 ou 3 questions."),
 dict(p=P3, g='Probabilité conditionnelle', r=PC, t='Méthodes', m=[('8513366b', 3), ('462d5ee0', 3)], ecrire=[],
  note="6 questions, sans calcul : que calculer avec P(A) et P_A(B), avec P(A) et P(A ∩ B)."),
 dict(p=P3, g='Probabilité conditionnelle', r=PC, t='Applications', m=[('289a085b', 4, [0, 1, 2, 3, 5]), ('f1a41dfa', 1, [1])], ecrire=[],
  note="5 questions : P(A ∩ B) = P(A) × P_A(B) dans les deux sens, en décimaux et en fractions, et sur un diagramme (289a085b, sans le problème des spams, gardé pour les arbres) ; P_A(B̄) (f1a41dfa v1)."),
 dict(p=P3, g='Langue naturelle et notations', r=PC, t='Cours', m=[('73bbca44', 3, [0, 1, 2])], ecrire=[],
  note="3 questions : « et », « parmi », « sachant » (v3, le test de dépistage, gardée pour la partie 5)."),
 dict(p=P3, g='Langue naturelle et notations', r=PC, t='Méthodes', m=[('406224a9', 4)], ecrire=[],
  note="4 questions : un pourcentage, quelle probabilité ? (« des mineurs », « des adhérents sont des mineurs qui… », « parmi les compétiteurs »)."),
 dict(p=P3, g='Langue naturelle et notations', r=PC, t='Applications', m=[('31096bae', 4)], ecrire=[],
  note="4 questions : traduire une phrase en notations et l'inverse (2-395, 2-488)."),
 dict(p=P3, g='Probabilités dans un tableau croisé', r=TC, t='Cours', m=[('e4f23d67', 3)], ecrire=[],
  note="3 questions : P_A(B) = n(A ∩ B) ÷ n(A), la relation du BO."),
 dict(p=P3, g='Probabilités dans un tableau croisé', r=TC, t='Méthodes', m=[('2745226e', 3)], ecrire=[],
  note="3 questions, sans calcul : dans un tableau croisé, quelle division ?"),
 dict(p=P3, g='Probabilités dans un tableau croisé', r=TC, t='Applications', m=[('cf548ea1', 2), ('4016b05c', 3), ('f3e68e4b', 1)], ecrire=[],
  note="6 questions : intersection et probabilité (cf548ea1) ; P_A(B), P_A(B̄) (4016b05c) ; P_B(A) (f3e68e4b). À compléter : cf548ea1 (aucune erreur prévue)."),
 dict(p=P3, g='Probabilités dans un tableau croisé', r=TC, t='Problèmes', m=[('23ceafb0', 1), ('77d6fedc', 3)], ecrire=[],
  note="4 questions : construire le tableau croisé d'un énoncé, puis une probabilité (23ceafb0, 2-394) ; « parmi les… » : modéliser un tableau ou un sondage (77d6fedc). À compléter : 23ceafb0."),
 dict(p=P3, g=None, r=PC, t='Bilan',
  m=[('526ea067', 1), ('85f4e5b0', 1), ('ad1e88e2', 1), ('8513366b', 1), ('462d5ee0', 1), ('289a085b', 2, [0, 1, 2, 3, 5]), ('73bbca44', 1, [0, 1, 2]), ('406224a9', 1), ('31096bae', 1),
     ('e4f23d67', 1), ('2745226e', 1), ('cf548ea1', 1), ('4016b05c', 1), ('f3e68e4b', 1), ('77d6fedc', 1)],
  ecrire=[],
  note="16 questions, une au moins par modèle des trois groupes (sauf la carte et 23ceafb0, long). Nœud commun : « Probabilités conditionnelles »."),
 # ── Partie 4 : arbres pondérés (2-391, 2-393, 2-397, 2-398, 2-399) ──────────────────────────────────────
 dict(p=P4, g='Construire un arbre', r=AP, t='Méthodes', m=[('1317fe6f', 3)], ecrire=[],
  note="3 questions : d'un énoncé à l'arbre, quel premier niveau ?"),
 dict(p=P4, g='Construire un arbre', r=AP, t='Problèmes', m=[('b28f4a68', 1), ('38fe4cd5', 2), ('6ddd7dfc', 3), ('289a085b', 1, [4])], ecrire=[],
  note="7 questions : construire l'arbre d'un énoncé en pourcentages (b28f4a68, 6 cases) ; deux épreuves indépendantes (38fe4cd5) ; deux tirages sans remise (6ddd7dfc) ; les spams d'une messagerie (289a085b v4). À compléter : b28f4a68, 38fe4cd5."),
 dict(p=P4, g='Calculer sur un arbre', r=AP, t='Cours', m=[('832ca79c', 3), ('f11b9fd9', 2, [0, 1]), ('253004ec', 2, [0, 1])], ecrire=[
  ('C3', 1, "Carte « L'arbre pondéré » : premier niveau, P(A) et P(Ā) ; second niveau, les probabilités conditionnelles P_A(B)… ; règle du nœud (somme 1) ; probabilité d'un chemin = produit des branches = P(A ∩ B) ; un arbre dessiné en exemple — 2-398")],
  note="Carte + 7 questions : carte neuve (aucune carte d'arbre en 2de) ; : ce que porte une branche, la règle du nœud, la probabilité d'un chemin."),
 dict(p=P4, g='Calculer sur un arbre', r=AP, t='Applications', m=[('9d7c4d98', 3), ('1cfc575d', 2), ('d7507e78', 3), ('f11b9fd9', 1, [2]), ('253004ec', 1, [2])], ecrire=[],
  note="10 questions : compléter une branche (9d7c4d98) ; probabilité d'un chemin (1cfc575d, 253004ec v2) ; probabilité conditionnelle lue ou retrouvée (d7507e78) ; règle du nœud (f11b9fd9 v2). À compléter : d7507e78 v0, v1."),
 dict(p=P4, g=None, r=AP, t='Bilan',
  m=[('1317fe6f', 1), ('b28f4a68', 1), ('38fe4cd5', 1), ('6ddd7dfc', 1), ('832ca79c', 1), ('f11b9fd9', 1), ('253004ec', 1), ('9d7c4d98', 1), ('1cfc575d', 1), ('d7507e78', 1)],
  ecrire=[],
  note="10 questions, une par modèle (sans la carte). Nœud : « arbres pondérés »."),
 # ── Partie 5 : inverser le conditionnement, faux positifs (2-400) ──────────────────────────────────────
 dict(p=P5, g='Faux positifs', r=IC, t='Cours', m=[('73bbca44', 1, [3]), ('b90cefd3', 2, [0, 1])], ecrire=[
  ('C4', 1, "Carte « Le vocabulaire d'un test de dépistage » : M malade, T test positif ; faux positif (T et M̄), faux négatif (T̄ et M) ; sensibilité P_M(T), spécificité P_M̄(T̄) ; la probabilité d'être malade quand le test est positif est P_T(M), qui n'est pas P_M(T) ; un tableau de 10 000 personnes en exemple — 2-400"),
  ('C5', 3, "« Test de dépistage : que désigne ce mot ? » : sensibilité → P_M(T) ; spécificité → P_M̄(T̄) ; faux positif → T ∩ M̄ ; faux négatif → T̄ ∩ M ; « probabilité d'être malade si le test est positif » → P_T(M) (pièges : les notations inversées, l'intersection pour la conditionnelle) (choix simple, 5 var.) — 2-400")],
  note="Carte + 6 questions : carte et vocabulaire neufs (le BO : « faux positifs, faux négatifs, spécificité et sensibilité », aucun modèle ne les a) ; « sachant que le test est positif » (73bbca44 v3) ; inverser le conditionnement (b90cefd3 v0, v1)."),
 dict(p=P5, g='Faux positifs', r=IC, t='Méthodes', m=[('23b6bb77', 3)], ecrire=[
  ('M1', 2, "« Méthode : d'un énoncé de test à P_T(M), sans arbre » (étapes à ranger) : prendre 10 000 personnes ; malades = p % de 10 000 ; vrais positifs = s % des malades ; faux positifs = (100 − t) % des non-malades ; total des tests positifs ; P_T(M) = vrais positifs ÷ tests positifs ; deuxième variation pour un contrôle qualité (pièces défectueuses, alarme) (ranger, 2 var.) — 2-400")],
  note="5 questions : quelle probabilité est demandée (23b6bb77) ; M1 neuf : la démarche du BO par un tableau d'effectifs, qui remplace 209861fb (écarté : il passe par les probabilités totales, « pas un attendu » en 2de)."),
 dict(p=P5, g='Faux positifs', r=IC, t='Applications', m=[('b90cefd3', 1, [2]), ('94b22887', 2)], ecrire=[],
  note="3 questions : P_B(A) = P(A ∩ B) ÷ P(B) (b90cefd3 v2) ; sensibilité et P_T(M), faux positifs lus dans un tableau de 10 000 personnes (94b22887)."),
 dict(p=P5, g='Faux positifs', r=IC, t='Problèmes', m=[], ecrire=[
  ('P1', 3, "« Problème : un test de dépistage sur 10 000 personnes » : énoncé en pourcentages (p % de malades, sensibilité s %, spécificité t %) ; nombre de malades testés positifs, nombre de tests positifs, puis P_T(M) en % (au dixième) ; trois contextes : une maladie rare, un alcootest, un détecteur de fraude ; la correction dit pourquoi P_T(M) est petit (saisie, 3 var., 3 erreurs prévues par case : s % de 10 000, oubli des faux positifs, P_M(T) au lieu de P_T(M)) — 2-400")],
  note="3 questions, toutes neuves : la situation phare du titre du chapitre, de l'énoncé au résultat, sans probabilités totales (aucun problème de 2de ne part des pourcentages ; a9c71276 et 69a05f98 de 1re spé passent par l'arbre et les probabilités totales)."),
 dict(p=P5, g=None, r=IC, t='Bilan', m=[('73bbca44', 1, [3]), ('b90cefd3', 1), ('23b6bb77', 1), ('94b22887', 2)],
  ecrire=[('C5', 1, ''), ('M1', 1, ''), ('P1', 1, '')],
  note="5 de l'existant + 3 neufs → 8. Nœud : « inversion du conditionnement »."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["3", "4"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Évènements et probabilités (4e, 3e)', m=[('72267870', 1), ('abd1eeb7', 1, [4]), ('cd2ffd9b', 2, [0, 1]), ('2c0bc696', 2, [0, 1])],
  note="Carte + 5 questions : carte « réunion et intersection » (3e) en tête ; lire A ∩ B, A ∪ B, Ā (4e, v4) ; P(A ∪ B) et P(A ∩ B) (3e, v0, v1) ; probabilités « et », « ou » dans un tableau d'effectifs (3e, v0, v1), qui prépare le tableau croisé."),
]

if __name__ == '__main__':
    tot = 0
    for s in S:
        q = sum(x[1] for x in s['m']) + sum(x[1] for x in s['ecrire'])
        tot += q
        print(f"{s['p'][:14]:14} · {s['g'] or '—':36} · {s['t']:12} · {q}")
    prep = sum(x[1] for p in PREPARATION for x in p['m'])
    neufs = sorted({e[0] for s in S for e in s['ecrire'] if e[2]})
    print('séries', len(S), '+', len(PREPARATION), '; items', tot, '+', prep, '; neufs', len(neufs), neufs)
