# Composition des 36 séries — (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation
P1, P2, P3, P4 = 'Généralités sur les suites', 'Suites arithmétiques', 'Suites géométriques', 'Modéliser une évolution'
S = [
 dict(p=P1, g='Modes de génération', t='Cours', m=[('57129cb5',1),('cc4ceb8a',2),('9f740496',3),('a6932b68',3)], ecrire=[],
  note="9 questions. Rien à écrire : motif et algorithme (369, 370) sont des savoir-faire, vérifiés en Applications et Problèmes."),
 dict(p=P1, g='Modes de génération', t='Méthodes', m=[], ecrire=[
  "Calculer un terme lointain : formule explicite → remplacer n ; récurrence → calculer de proche en proche (ou par un algorithme) (choix, 3 var.) — 1SPE-211",
  "Traduire un énoncé : « on ajoute, on retire, on multiplie chaque fois » → relation de récurrence ; « en fonction du rang » → formule explicite (choix, 3 var.) — 1SPE-375",
  "Motif : ce qu'on ajoute d'une étape à la suivante → récurrence ; ce qu'on compte à l'étape n → explicite ; étapes à ranger (2 var.) — 1SPE-370"],
  note="Aucun modèle aujourd'hui : 3 à écrire, ~7 questions."),
 dict(p=P1, g='Modes de génération', t='Applications', m=[('7703e625',2),('1239554b',2),('f36ce3ff',1),('158ecaa4',2),('4a51f887',1),('81322162',2)], ecrire=[],
  note="10 questions. <b>Écarté : 79d69593</b> (calculer u₁ par récurrence) : 1239554b fait calculer u₂, donc passe par u₁."),
 dict(p=P1, g='Modes de génération', t='Problèmes', m=[('89594aa7',1),('05edc72b',2),('41100a51',2),('45da9678',4)], ecrire=[],
  note="9 questions. Progression des motifs : compter → formule explicite → récurrence. Le point 1SPE-435 (modéliser une situation) n'a aucun modèle rangé, mais 45da9678 (de l'énoncé à l'expression, 8 situations) fait exactement cela : rien à écrire. Tag 435 à ajouter à 45da9678 ?"),
 dict(p=P1, g='Représentation graphique', t='Applications', m=[('b2aead94',2),('a430a698',2),('4f8f420a',2),('baefb288',2),('8d4e5302',1)], ecrire=[],
  note="9 questions. Placer → lire → associer ; l'escalier (baefb288) prépare la limite."),
 dict(p=P1, g='Sens de variation', t='Cours', m=[('9c19a6ab',1),('947675fa',4)], ecrire=[
  "Définition : suite croissante, décroissante, strictement (choix : uₙ₊₁ ≥ uₙ pour tout n, et pièges uₙ₊₁ ≥ u₀, « pour un n ») (3 var.) — 1SPE-219"],
  note="~8 questions. La définition elle-même n'est vérifiée nulle part : 1 modèle."),
 dict(p=P1, g='Sens de variation', t='Méthodes', m=[('102fd5f2',3),('77cbab8d',2)], ecrire=[
  "Étapes à ranger : sens de variation par la différence (calculer uₙ₊₁ − uₙ, réduire, étudier le signe, conclure) et par le quotient (uₙ > 0 d'abord) (2 var.) — 1SPE-219"],
  note="~7 questions. E27 choisit la méthode, E29 trouve l'erreur ; personne ne fait ranger la démarche."),
 dict(p=P1, g='Sens de variation', t='Applications', m=[('1bbfa5f2',2),('ecba8a9e',2),('cdb5a1cf',2),('bf3e3211',1),('63791bb6',1)], ecrire=[
  "Sens de variation par la fonction associée : uₙ = f(n), f′ ou les variations de f données → conclure (choix, 3 var.) — 1SPE-219"],
  note="~10 questions. La 3e méthode du cours (fonction associée) n'a aucune application : 1 modèle."),
 dict(p=P1, g='Notion de limite', t='Cours', m=[('43f277b2',3),('958f5f05',4)], ecrire=[
  "Carte : « la suite tend vers +∞ », « la suite converge vers ℓ » : que signifient ces phrases ? (carte, 2 var.) — 1SPE-220"],
  note="~8 questions. Une carte pour la série Flash-cards ; F30 et F31 vérifient déjà."),
 dict(p=P1, g='Notion de limite', t='Applications', m=[('849aabbc',4),('146a7c79',2)], ecrire=[
  "Conjecturer une limite d'après un tableau de valeurs (calculatrice) ou un nuage de points (choix, 3 var.) — 1SPE-231"],
  note="~9 questions. 849aabbc part de l'expression ; le point 231 demande aussi de conjecturer sur des valeurs ou un graphique."),
 dict(p=P1, g='Généralités sur les suites', t='Algorithmes', m=[('31a77ba9',1),('47213fe6',1),('e4eaaf16',1),('e3835833',1),('025ad9fa',1),('cb9886cf',1),('ff3a3a15',1),('1534a5f4',1)], ecrire=[],
  note="8 questions, 4 paires « faire tourner → écrire » (terme, somme, Syracuse / Fibonacci, factorielle) : ce ne sont pas des doublons. Les questions à écrire sont longues : 1 de chaque."),
 dict(p=P1, g=None, t='Bilan', m=[('cc4ceb8a',1),('a6932b68',1),('7703e625',1),('1239554b',1),('158ecaa4',1),('45da9678',1),('41100a51',1),('a430a698',1),('b2aead94',1),('947675fa',1),('102fd5f2',1),('1bbfa5f2',1),('ecba8a9e',1),('cdb5a1cf',1),('958f5f05',1),('849aabbc',1),('146a7c79',1),('31a77ba9',1),('e4eaaf16',1)], ecrire=[],
  note="19 questions, au moins une par notion. Pas de carte (non évaluable), pas de Python à écrire. + 1 question de chaque modèle neuf évaluable de la partie (Méthodes, sens de variation, limite) → ~25."),
 dict(p=P2, g='Définition et sens de variation', t='Cours', m=[('cd169e7f',1),('98962cae',2),('24b7e5dc',3),('b0992067',3)], ecrire=[],
  note="9 questions. 98962cae = B9 après la coupe (v1, v4 : définition). Rien à écrire."),
 dict(p=P2, g='Définition et sens de variation', t='Méthodes', m=[('a9d3af96',2),('86db3cc4',3)], ecrire=[
  "Montrer qu'une suite n'est PAS arithmétique : un contre-exemple suffit (u₁ − u₀ ≠ u₂ − u₁) ; choisir la démarche (choix, 3 var.) — 1SPE-213"],
  note="~7 questions. B7 et B8 démontrent qu'une suite EST arithmétique ; la démarche inverse n'est vérifiée nulle part."),
 dict(p=P2, g='Définition et sens de variation', t='Applications', m=[('d2943133',1),('f63408c5',1),('61e2ac1f',1),('55bb8507',1),('1315d326',1),('c23840b6',1),('98c3f740',1),('bd27e002',1),('5cb7f6ce',2)], ecrire=[],
  note="10 questions : reconnaître (explicite, récurrence, termes, nuage), raison (consécutifs puis éloignés : progression), accroissement constant, lien affine, sens de variation."),
 dict(p=P2, g='Terme général', t='Cours', m=[('74333045',3),('B9b',2)], ecrire=[
  "Carte : formule du terme général d'une suite arithmétique (uₙ = u₀ + nr, uₙ = uₚ + (n − p)r) (carte, 1 var.) — 1SPE-371"],
  note="~6 questions. « B9b » = le modèle « vrai ou faux sur le terme général » né de la coupe de B9 (v2, v3), déjà validée."),
 dict(p=P2, g='Terme général', t='Applications', m=[('a8b51d16',2),('65e96f31',2),('373fc5b4',2),('0af4bf32',1)], ecrire=[],
  note="7 questions. <b>Écartés</b> : 7247dbb0 et 337d31c3 (terme suivant, précédent : la définition, niveau 2de) ; 8ed02829 (terme proche) : a8b51d16 fait calculer un terme éloigné et un terme de rang inférieur."),
 dict(p=P2, g='Somme des termes', t='Cours', m=[('9bfe6c4c',2),('e2743a04',1),('252e85d9',2)], ecrire=[
  "Formule de la somme de termes consécutifs : nombre de termes × (premier + dernier) / 2, à compléter (2 var.) — 1SPE-215"],
  note="~7 questions. La carte D22a énonce la formule sans la vérifier : 1 question."),
 dict(p=P2, g='Somme des termes', t='Applications', m=[('44b32cad',4),('ef807ee9',2)], ecrire=[
  "Somme en situation : total versé, sièges d'une salle, distance parcourue en n semaines (case, 3 var.) — 1SPE-226"],
  note="~8 questions. 44b32cad et ef807ee9 donnent la somme toute écrite ; reconnaître une somme dans une situation n'est vérifié nulle part."),
 dict(p=P2, g='Suites arithmétiques', t='Démonstrations', m=[('a81c4c9f',4),('5fbb9a04',4)], ecrire=[],
  note="8 questions : les 4 variations de chaque démonstration (3 étapes à compléter + les étapes à ranger), soit la démonstration entière. Aucun modèle à écrire."),
 dict(p=P2, g=None, t='Bilan', m=[('98962cae',1),('24b7e5dc',1),('b0992067',1),('86db3cc4',1),('a9d3af96',1),('d2943133',1),('f63408c5',1),('61e2ac1f',1),('c23840b6',1),('5cb7f6ce',1),('bd27e002',1),('74333045',1),('65e96f31',1),('a8b51d16',1),('0af4bf32',1),('9bfe6c4c',1),('252e85d9',1),('44b32cad',1),('ef807ee9',1),('a81c4c9f',1),('5fbb9a04',1)], ecrire=[],
  note="21 questions, + les modèles neufs évaluables de la partie (~24)."),
 dict(p=P3, g='Définition et sens de variation', t='Cours', m=[('20ecab00',1),('93f113af',3),('97088e3d',2),('cd8ec0e7',2)], ecrire=[],
  note="8 questions. 93f113af = C17 avec la retouche « forcément » validée. Rien à écrire."),
 dict(p=P3, g='Définition et sens de variation', t='Méthodes', m=[('6586e882',2),('a43de156',2)], ecrire=[
  "Montrer qu'une suite n'est PAS géométrique : un contre-exemple suffit (u₁/u₀ ≠ u₂/u₁) ; uₙ ≠ 0 avant de diviser (choix, 3 var.) — 1SPE-216"],
  note="~7 questions. Pendant du modèle des arithmétiques."),
 dict(p=P3, g='Définition et sens de variation', t='Applications', m=[('84114cb2',1),('cea65372',1),('fcf1057e',1),('d1010214',1),('85afd455',1),('349e1be5',1),('b6753dff',1),('5042401b',1),('2938b16b',1)], ecrire=[],
  note="9 questions. 5042401b (q > 0) puis 2938b16b (toute raison) : progression. <b>Écarté : 8b59ca4b</b> (coefficient d'une évolution répétée, 2de) : b6753dff v3, v4 fait déjà cumuler les taux."),
 dict(p=P3, g='Terme général', t='Cours', m=[('5394f049',3)], ecrire=[
  "Carte : formule du terme général d'une suite géométrique (uₙ = u₀qⁿ, uₙ = uₚqⁿ⁻ᵖ) (carte, 1 var.) — 1SPE-373",
  "Vrai ou faux sur le terme général : uₙ = u₁qⁿ ? u₁₀ = u₄ × q⁶ ? (2 var.) — 1SPE-373"],
  note="~6 questions. Pendants de la carte et de B9b des arithmétiques."),
 dict(p=P3, g='Terme général', t='Applications', m=[('727fb88a',2),('cf51cb93',2),('e67b1cbd',2),('eca755e6',2),('fc921674',1),('95c38330',1)], ecrire=[],
  note="10 questions. <b>Écartés</b> : ab4d55f7 et 279cf28f (terme suivant, précédent : la définition), comme pour les arithmétiques."),
 dict(p=P3, g='Somme des termes', t='Cours', m=[('53facec2',2),('7f63ea6b',1),('252e85d9',2)], ecrire=[
  "Formule de la somme de termes consécutifs : premier terme × (1 − q^(nombre de termes)) / (1 − q), à compléter (2 var.) — 1SPE-218"],
  note="~7 questions. Pendant du modèle des arithmétiques."),
 dict(p=P3, g='Somme des termes', t='Applications', m=[('b72fae4a',4),('e7cfe442',2)], ecrire=[
  "Somme en situation : grains de riz sur l'échiquier, épargne qui augmente de t % par an, total d'une production (case, 3 var.) — 1SPE-227"],
  note="~8 questions. Pendant du modèle des arithmétiques."),
 dict(p=P3, g='Suites géométriques', t='Démonstrations', m=[('acaeb02a',4),('b554a47f',4)], ecrire=[],
  note="8 questions : les deux démonstrations entières."),
 dict(p=P3, g=None, t='Bilan', m=[('93f113af',1),('97088e3d',1),('cd8ec0e7',1),('6586e882',1),('a43de156',1),('84114cb2',1),('cea65372',1),('fcf1057e',1),('85afd455',1),('b6753dff',1),('2938b16b',1),('5394f049',1),('e67b1cbd',1),('cf51cb93',1),('727fb88a',1),('fc921674',1),('53facec2',1),('b72fae4a',1),('e7cfe442',1),('acaeb02a',1),('b554a47f',1)], ecrire=[],
  note="21 questions, + les modèles neufs évaluables (~25)."),
 dict(p=P4, g='Arithmétique ou géométrique ?', t='Cours', m=[('5dadd081',2),('cd8ec0e7',3)], ecrire=[
  "Croissance linéaire ou exponentielle : accroissement constant ↔ arithmétique ↔ linéaire ; taux constant ↔ géométrique ↔ exponentielle (choix, 4 var.) — 1SPE-379",
  "Carte : quelle suite modélise une évolution à accroissement constant ? à taux constant ? (carte, 1 var.) — 1SPE-230"],
  note="~8 questions. Le vocabulaire « croissance linéaire / exponentielle » (230, 379) n'est vérifié nulle part. B11 (5dadd081) est rangée sous 1SPE-379, retouche validée."),
 dict(p=P4, g='Arithmétique ou géométrique ?', t='Méthodes', m=[], ecrire=[
  "Données relevées (tableau) : calculer les différences ou les quotients ? Que conclure ? (choix, 3 var.) — 1SPE-379",
  "Étapes à ranger : modéliser une situation (repérer l'évolution, reconnaître le type, premier terme et raison, exprimer uₙ) (2 var.) — 1SPE-230",
  "Trouver un seuil : par le calcul (arithmétique, inéquation) ou par un tableau de valeurs / un algorithme (géométrique) ? (choix, 3 var.) — 1SPE-237"],
  note="Aucun modèle aujourd'hui : 3 à écrire, ~8 questions."),
 dict(p=P4, g='Arithmétique ou géométrique ?', t='Problèmes', m=[('aeb1389d',2),('c90fa022',2),('103cf8d9',1),('27d77564',1),('d2067413',1)], ecrire=[
  "Comparer deux évolutions : offre à +a € par an ou à +t % par an, laquelle vaut le plus au bout de n ans ? (case, 3 var.) — 1SPE-379"],
  note="~9 questions. <b>Écartés : f3100c29 et 70e682f9</b> (« la suite est-elle géométrique / arithmétique ? ») : mêmes 3 placements que c90fa022, qui demande la nature (arithmétique, géométrique ou ni l'un ni l'autre) et les contient. Comparer linéaire et exponentiel n'est vérifié nulle part : 1 modèle."),
 dict(p=P4, g='Seuil', t='Applications', m=[('eb9517ed',2),('0b686e01',2),('7314d829',2),('1a82af47',2)], ecrire=[],
  note="8 questions. 7314d829 et 1a82af47 sont de 1re générale (niveau accepté par David). Rien à écrire."),
 dict(p=P4, g='Seuil', t='Algorithmes', m=[('19961e67',3),('44196bc2',2)], ecrire=[],
  note="5 questions : faire tourner, compléter la condition (19961e67 v4, v5), écrire. Rien à écrire (pas de minimum)."),
 dict(p=P4, g=None, t='Bilan', m=[('5dadd081',1),('cd8ec0e7',1),('aeb1389d',1),('c90fa022',1),('27d77564',1),('103cf8d9',1),('d2067413',1),('eb9517ed',1),('0b686e01',1),('7314d829',1),('1a82af47',1),('19961e67',1)], ecrire=[],
  note="12 questions, + les modèles neufs évaluables (~17)."),
]
