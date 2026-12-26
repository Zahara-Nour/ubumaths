# Découpage et composition des séries de « Dompter le hasard à grande échelle : la loi des grands nombres » (Tle spé).
# Deux parties, comme les deux rubriques du BO : « Sommes de variables aléatoires » et « Concentration, loi des
# grands nombres ». L'espérance et la variance de la loi binomiale (laissées au ch. 9) viennent ici, comme au BO.
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…, décrits dans ECRIRE, une question chacun sauf mention (Nk, n)) ;
# « note » = recommandation. Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni programme, ni
# démonstration, ni « Pour aller plus loin »).
P1 = 'Sommes de variables aléatoires'
P2 = 'Concentration, loi des grands nombres'
S = [
 # --- Partie 1 : Sommes de variables aléatoires ---
 dict(p=P1, g='Somme et linéarité', r="espérance et variance d'une somme", t='Cours',
  m=[('7a8a67fa', 3)], ecrire=['N1'],
  note="4 questions (TSPE-518, 519) : la carte N1, puis en choix : E(X + Y) = E(X) + E(Y) toujours, E(aX) = aE(X), E(2X + Y) avec des valeurs."),
 dict(p=P1, g='Somme et linéarité', r="espérance et variance d'une somme", t='Méthodes',
  m=[], ecrire=[('N2', 4)],
  note="4 questions, sans calcul : quelle propriété utiliser ? E d'une somme → linéarité, sans hypothèse ; V d'une somme → additivité, seulement si indépendantes ; nombre de succès → somme de variables de Bernoulli ; V(aX + b) → a²V(X)."),
 dict(p=P1, g='Somme et linéarité', r="espérance et variance d'une somme", t='Applications',
  m=[('c413489d', 3), ('7974722d', 2), ('e8e14e8f', 4)], ecrire=[],
  note="9 questions (TSPE-518, 525, 526) : loi de X + Y (tableau, deux dés, valeurs prises) ; E(aX + bY) avec des valeurs, puis sur un arbre ; écrire X comme somme, E de la somme de n dés, de succès de deux sortes."),
 dict(p=P1, g="Variance d'une somme", r="espérance et variance d'une somme", t='Cours',
  m=[('26e12581', 3)], ecrire=['N3'],
  note="4 questions (TSPE-520, 521) : la carte N3, puis en choix : V(X + Y) = V(X) + V(Y) quand X et Y sont indépendantes ; V(X + Y) avec des valeurs ; σ(X + Y) n'est pas σ(X) + σ(Y)."),
 dict(p=P1, g="Variance d'une somme", r="espérance et variance d'une somme", t='Applications',
  m=[('71cb8ab7', 4), ('32bf80ae', 4)], ecrire=[],
  note="8 questions (TSPE-520, 521, 527) : V(X + Y), V(X − Y), V(aX + bY), σ(X + Y) ; V(aX), V(aX + b), σ(aX + b), variance d'un gain."),
 dict(p=P1, g="Variance d'une somme", r="espérance et variance d'une somme", t='Problèmes',
  m=[], ecrire=[('N4', 3)],
  note="3 questions (TSPE-527) : gain total de n parties indépendantes d'un jeu dont la loi est donnée → E et σ du total ; deux épreuves de natures différentes (dé + pièce) → E et V du score ; temps total de deux trajets indépendants."),
 dict(p=P1, g='Espérance et variance de la loi binomiale', r='espérance et variance', t='Cours',
  m=[('4ccf75c2', 1, [0])], ecrire=['N5'],
  note="2 questions (TSPE-522, 621) : la carte N5 (X somme de n variables de Bernoulli, E = np, V = np(1 − p)), puis en choix l'espérance d'une loi de Bernoulli (Tle comp.)."),
 dict(p=P1, g='Espérance et variance de la loi binomiale', r='espérance et variance', t='Applications',
  m=[('dbee4649', 2), ('38001c3f', 2), ('1043c29e', 1), ('4ccf75c2', 2, [1, 2]), ('a5fd6528', 2, [0, 2])], ecrire=[],
  note="9 questions (TSPE-522, 621) : E, V et σ de B(n ; p), dont un QCM au hasard ; E, V, σ d'une loi de Bernoulli. Modèles du ch. de Tle comp. (erreurs prévues déjà faites)."),
 dict(p=P1, g='Espérance et variance de la loi binomiale', r='espérance et variance', t='Démonstrations',
  m=[('040b57c3', 4), ('3e797f0a', 4)], ecrire=[],
  note="8 questions (TSPE-528, 623, démonstrations du BO) : E(X) = np par la linéarité, V(X) = np(1 − p) par l'additivité ; chacune en trois étapes puis l'ordre à ranger. fb3803b5 (Tle comp., par le calcul pour n ⩽ 3) écarté : la Tle spé démontre par la somme."),
 dict(p=P1, g='Espérance et variance de la loi binomiale', r='espérance et variance', t='Problèmes',
  m=[], ecrire=[('N6', 3)],
  note="3 questions (TSPE-525, 527) : QCM noté +1 / −0,5 → note N = aX + b avec X binomiale → E(N), σ(N) ; lot de pièces défectueuses → coût moyen ; surréservation : nombre moyen de passagers présents."),
 dict(p=P1, g='Échantillons', r='échantillons', t='Cours',
  m=[], ecrire=['N7', ('N8', 4)],
  note="5 questions (TSPE-523, 524, 622) : la carte N7 (échantillon, E(Sₙ) = nμ, V(Sₙ) = nV, E(Mₙ) = μ, V(Mₙ) = V/n, σ(Mₙ) = σ/√n), puis le vrai ou faux N8."),
 dict(p=P1, g='Échantillons', r='échantillons', t='Applications',
  m=[('de8fa591', 1), ('aced2e6c', 3)], ecrire=[],
  note="4 questions (TSPE-524, 622) : E(Sₙ) ; V(Sₙ), V(Mₙ), σ(Mₙ). Courte : rien d'autre à vérifier."),
 dict(p=P1, g='Pour aller plus loin', r="espérance et variance d'une somme", t='Problèmes',
  m=[('81353e4d', 5)], ecrire=[],
  note="5 questions, approfondissement du BO (TSPE-529), hors bilan : E(XY) = E(X)E(Y) pour des variables indépendantes, V(X + Y) par le développement, contre-exemple Y = X, la démonstration à ranger."),
 dict(p=P1, g=None, r='Probabilités', t='Bilan',
  m=[('7a8a67fa', 1), ('c413489d', 1), ('7974722d', 1), ('e8e14e8f', 1), ('26e12581', 1), ('71cb8ab7', 1), ('32bf80ae', 1),
     ('4ccf75c2', 1, [0, 1, 2]), ('dbee4649', 1), ('38001c3f', 1), ('1043c29e', 1), ('a5fd6528', 1, [0, 2]),
     ('de8fa591', 1), ('aced2e6c', 1)],
  ecrire=['N2', 'N4', 'N6', 'N8'],
  note="18 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni démonstration (040b57c3, 3e797f0a), ni « Pour aller plus loin » (81353e4d). Notion : Probabilités, nœud commun de « Sommes et concentration » et de « Loi binomiale » (lu en base)."),
 # --- Partie 2 : Concentration, loi des grands nombres ---
 dict(p=P2, g='Inégalité de Bienaymé-Tchebychev', r='Bienaymé-Tchebychev', t='Cours',
  m=[], ecrire=['N9', ('N10', 4)],
  note="5 questions (TSPE-530) : la carte N9 (énoncé, σ comme unité : un écart de kσ a une probabilité ⩽ 1/k², inégalité loin d'être optimale), puis le vrai ou faux N10."),
 dict(p=P2, g='Inégalité de Bienaymé-Tchebychev', r='Bienaymé-Tchebychev', t='Applications',
  m=[('0943e867', 6)], ecrire=[],
  note="6 questions (TSPE-530) : majorant de P(|X − μ| ⩾ δ), minorant du contraire, d'un intervalle, avec σ, avec une réunion d'intervalles, pour une somme."),
 dict(p=P2, g="Probabilité d'un écart à np", r='Bienaymé-Tchebychev', t='Algorithmes',
  m=[('daa7f4e5', 3), ('49c9884c', 3)], ecrire=[],
  note="6 questions, exemple d'algorithme du BO (TSPE-534) : faire tourner, compléter, lire la fonction P_ecart ; puis l'écrire (×3)."),
 dict(p=P2, g='Comparer avec Bienaymé-Tchebychev', r='Bienaymé-Tchebychev', t='Algorithmes',
  m=[('d01b1293', 3), ('198aa4d1', 3)], ecrire=[],
  note="6 questions, exemple d'algorithme du BO (TSPE-624) : lire puis écrire la comparaison entre la probabilité exacte et la borne. Lire puis écrire : une progression."),
 dict(p=P2, g='Inégalité de concentration', r='inégalité de concentration', t='Cours',
  m=[], ecrire=['N11'],
  note="1 question (TSPE-531) : la carte N11 (énoncé, d'où il vient : Bienaymé-Tchebychev appliquée à Mₙ ; taille d'échantillon)."),
 dict(p=P2, g='Inégalité de concentration', r='inégalité de concentration', t='Méthodes',
  m=[], ecrire=[('N12', 4)],
  note="4 questions, sans calcul : une variable X donnée → Bienaymé-Tchebychev ; la moyenne d'un échantillon → concentration ; trouver n → résoudre V/(nδ²) ⩽ α ; minorer P(|M − μ| < δ) → passer au contraire."),
 dict(p=P2, g='Inégalité de concentration', r='inégalité de concentration', t='Applications',
  m=[('95f73515', 3), ('91db0034', 2)], ecrire=[],
  note="5 questions (TSPE-531, 533) : majorant, minorant, réunion d'intervalles ; plus petit n (loi quelconque, pièce)."),
 dict(p=P2, g='Inégalité de concentration', r='inégalité de concentration', t='Problèmes',
  m=[], ecrire=[('N13', 3)],
  note="3 questions (TSPE-533) : taille d'échantillon en contexte (contrôle de fabrication, p connu ; temps d'attente, σ connu) ; précision garantie pour n donné."),
 dict(p=P2, g='Loi des grands nombres', r='loi des grands nombres', t='Cours',
  m=[('dc08795e', 3)], ecrire=['N14'],
  note="4 questions (TSPE-532) : la carte N14 (énoncé, fréquence et probabilité), puis en choix : ce que dit la loi, pour la fréquence d'un dé, la limite de P(|Mₙ − μ| ⩾ δ). Un « À savoir » en choix : Cours."),
 dict(p=P2, g='Loi des grands nombres', r='loi des grands nombres', t='Algorithmes',
  m=[('a24cffa6', 3), ('2575597d', 3)], ecrire=[],
  note="6 questions, exemple d'algorithme du BO (TSPE-536) : N échantillons, écart type des moyennes comparé à σ/√n, proportion à moins de kσ/√n ; lire puis écrire."),
 dict(p=P2, g='Marche aléatoire', r='épreuves indépendantes successives', t='Algorithmes',
  m=[('957c2012', 3), ('8319bfce', 3)], ecrire=[],
  note="6 questions, exemple d'algorithme du BO (TSPE-535) : simuler une marche aléatoire, lire puis écrire. Rangement : le nœud des deux modèles (ch. 9 dans l'arbre)."),
 dict(p=P2, g='Pour aller plus loin', r='Sommes et concentration', t='Problèmes',
  m=[('7f9366af', 4), ('38c8774e', 4), ('f55ce309', 4)], ecrire=[],
  note="12 questions, les trois approfondissements du BO, hors bilan : marche aléatoire et loi binomiale (TSPE-538) ; estimer une proportion (TSPE-537) ; sondage, sex ratio, demi-vie (TSPE-539). Plus longue qu'une dizaine : un modèle par approfondissement, chacun en 4 variations différentes (voir la question 4)."),
 dict(p=P2, g=None, r='Sommes et concentration', t='Bilan',
  m=[('0943e867', 1), ('95f73515', 1), ('91db0034', 1), ('dc08795e', 1)],
  ecrire=['N10', 'N12', 'N13'],
  note="7 questions : un exemplaire de chaque modèle évaluable de la partie. Ni carte, ni programme (daa7f4e5, 49c9884c, d01b1293, 198aa4d1, a24cffa6, 2575597d, 957c2012, 8319bfce), ni « Pour aller plus loin »."),
]

# Préparation (section « Préparation » ; niveauxPreparation : ["1_SPE"]) : modèles publiés de 1re spé.
PREPARATION = [
 dict(titre='Espérance, variance, écart type (rappels de 1re)',
  m=[('fba01378', 2), ('b2261386', 1, [0]), ('8354a0e7', 2), ('2af6296f', 2), ('bad86bec', 1)],
  note="8 questions (1re spé) : définitions de V et σ, E(aX + b) en choix ; espérance, variance et écart type à partir de la loi. Écarté : ec2ccb2b (comparer deux dispersions : `\\textcolor` hors `$`, question:specs en code 1)."),
]

# Niveaux empruntés : 1_SPE (Préparation), T_COMP (Bernoulli : 4ccf75c2, a5fd6528).
NIVEAUX_ACCEPTES = ['1_SPE', 'T_COMP']

# Modèles écartés après lecture.
ECARTES = {
 'b107cbf1': "simuler un échantillon en Python (TSPE-515) : déjà dans les Algorithmes du ch. 9",
 'c1e35c06': "programmer la simulation d'un échantillon (TSPE-515) : déjà au ch. 9",
 'fb3803b5': "espérance de la binomiale par le calcul, n ⩽ 3 (Tle comp.) : la Tle spé démontre par la somme (040b57c3)",
 '8ad50484': "espérance de la binomiale, lien avec np (T_TECHNO) : dbee4649 suffit",
 '82a0e909': "représenter l'espérance de B(n ; p) (T_TECHNO) : hors programme de Tle spé",
 '530a04b2': "carte de Bernoulli de Tle comp. : la carte N5 la remplace (variables de Bernoulli comme somme)",
 '2985426d': "carte de la loi binomiale de Tle comp. : déjà la carte du ch. 9, N5 pour E et V",
 '006fce09': "écart entre moyenne d'un échantillon et espérance (1re spé) : la concentration le traite",
 'dacb796f': "simuler N échantillons, 2σ/√n (1re spé) : a24cffa6 et 2575597d (Tle spé)",
 'ec2ccb2b': "comparer deux dispersions (1re spé) : `\\textcolor` hors `$`",
 '0417223e': "linéarité E(aX + b) en contexte (1re spé) : b2261386 v0 en Préparation suffit",
 '1544f4b2': "formule de l'espérance (1re spé) : 8354a0e7 la fait appliquer",
 '890d10e4': "V(aX + b) (1re spé) : 32bf80ae (Tle spé) dans le chapitre",
}

# Modèles retenus sans erreur prévue sur une case d'écriture (question:specs, 2026-12-15, variations depuis 0) :
# à compléter dans le lot. Cases à choix ou à ranger : pas d'erreur prévue (outil n° 124).
SANS_ERREUR = {
 # Partie 1
 'c413489d': [0, 1], '7974722d': [0], 'e8e14e8f': [1, 2, 3], '71cb8ab7': [0, 1, 2, 3], '32bf80ae': [0, 1, 2, 3],
 '040b57c3': [0, 2], '3e797f0a': [0, 2], 'de8fa591': [0], 'aced2e6c': [0, 1, 2], '81353e4d': [1, 2, 3],
 # Partie 2
 '0943e867': [0, 1, 2, 3], '95f73515': [0], '91db0034': [0, 1], 'daa7f4e5': [0], 'd01b1293': [0], 'a24cffa6': [1],
 '957c2012': [2], '7f9366af': [0, 1, 2], '38c8774e': [1, 2, 3], 'f55ce309': [0, 1, 2],
}

ECRIRE = {
 'N1': "Carte « somme de variables aléatoires, linéarité de l'espérance » : X + Y, E(X + Y) = E(X) + E(Y), E(aX) = aE(X), sans hypothèse d'indépendance ; exemple de deux dés — TSPE-519",
 'N2': "Méthode « quelle propriété ? » (choix simple, 4 var.) : E d'une somme → linéarité ; V d'une somme → additivité si indépendantes, sinon on ne peut pas conclure ; nombre de succès → somme de variables de Bernoulli ; V(aX + b) → a²V(X) — TSPE-525",
 'N3': "Carte « variance d'une somme » : X, Y indépendantes (succession d'épreuves indépendantes) → V(X + Y) = V(X) + V(Y) ; V(aX) = a²V(X) ; σ(aX) = |a|σ(X) ; σ ne s'additionne pas — TSPE-520",
 'N4': "Problème « somme de variables indépendantes » (3 var.) : n parties d'un jeu dont la loi est donnée → E et σ du gain total ; score dé + pièce → E et V ; temps total de deux trajets indépendants → E et σ. Saisie, trois erreurs prévues par case — TSPE-527",
 'N5': "Carte « espérance et variance de la loi binomiale » : X = X₁ + … + Xₙ, Xᵢ de Bernoulli indépendantes ; E(Xᵢ) = p, V(Xᵢ) = p(1 − p) ; E(X) = np, V(X) = np(1 − p), σ(X) = √(np(1 − p)) — TSPE-621",
 'N6': "Problème « loi binomiale et transformation affine » (3 var.) : QCM noté +1 / −0,5 → E(N), σ(N) ; lot de pièces défectueuses → coût moyen ; surréservation → nombre moyen de passagers et écart type. Saisie, trois erreurs prévues par case — TSPE-526",
 'N7': "Carte « échantillon de taille n » : X₁, …, Xₙ indépendantes de même loi (μ, V) ; Sₙ et Mₙ ; E(Sₙ) = nμ, V(Sₙ) = nV ; E(Mₙ) = μ, V(Mₙ) = V/n, σ(Mₙ) = σ/√n — TSPE-622",
 'N8': "Vrai ou faux « échantillons » (4 var.) : V(Mₙ) = V/n (vrai) ou V/n² (faux) ; σ(Mₙ) = σ/√n ; E(Mₙ) dépend de n (faux) ; les Xᵢ d'un échantillon sont indépendantes et de même loi — TSPE-523",
 'N9': "Carte « inégalité de Bienaymé-Tchebychev » : énoncé, forme avec δ = kσ : P(|X − μ| ⩾ kσ) ⩽ 1/k² ; majorant universel, loin d'être optimal (2σ : ⩽ 1/4 contre ≈ 0,05 souvent) — TSPE-530",
 'N10': "Vrai ou faux « Bienaymé-Tchebychev » (4 var.) : elle donne un majorant, pas la valeur ; δ > 0 ; P(|X − μ| < δ) ⩾ 1 − V/δ² ; un majorant ⩾ 1 n'apprend rien — TSPE-530",
 'N11': "Carte « inégalité de concentration » : Mₙ moyenne d'un échantillon (μ, V) → P(|Mₙ − μ| ⩾ δ) ⩽ V/(nδ²) ; c'est Bienaymé-Tchebychev appliquée à Mₙ ; taille d'échantillon : n ⩾ V/(αδ²) — TSPE-531",
 'N12': "Méthode « quelle inégalité, quelle démarche ? » (choix simple, 4 var.) : X donnée → Bienaymé-Tchebychev ; moyenne d'un échantillon → concentration ; trouver n → résoudre V/(nδ²) ⩽ α ; minorer P(|M − μ| < δ) → contraire — TSPE-533",
 'N13': "Problème « taille d'échantillon en contexte » (3 var.) : contrôle de fabrication (p connu, δ, risque) → plus petit n ; temps d'attente (σ connu) → plus petit n ; n donné → précision δ garantie. Saisie, trois erreurs prévues par case — TSPE-533",
 'N14': "Carte « loi des grands nombres » : pour tout δ > 0, P(|Mₙ − μ| ⩾ δ) → 0 ; la fréquence d'un événement se rapproche de sa probabilité ; ce n'est pas « Mₙ = μ pour n grand » — TSPE-532",
}


def total():
    """Nombre de questions : bloc, Préparation, et par série."""
    def n(s):
        return sum(x[1] for x in s['m']) + sum(e[1] if isinstance(e, tuple) else 1 for e in s['ecrire'])
    bloc = sum(n(s) for s in S)
    prep = sum(sum(x[1] for x in p['m']) for p in PREPARATION)
    return bloc, prep, [(s['p'], s['g'], s['t'], n(s)) for s in S]


if __name__ == '__main__':
    bloc, prep, detail = total()
    for d in detail:
        print(d)
    print(f'{len(S)} séries du bloc, {bloc} questions ; {len(PREPARATION)} Préparations, {prep} questions')
