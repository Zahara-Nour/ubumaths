# Découpage et composition des séries de « Décrire une dépendance : la notion de fonction » (2de)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Fonction et courbe représentative', 'Résoudre graphiquement, modéliser'
S = [
 dict(p=P1, g='Images et antécédents', r='images et antécédents', t='Cours', m=[('6897aa8b', 2)], ecrire=[
  "Carte : une fonction associe à chaque x de son ensemble de définition un seul nombre f(x) ; vocabulaire variable, image, antécédent ; notation f : x ↦ f(x) — 2-325",
  "Vrai ou faux : « un nombre a une seule image », « un nombre peut avoir plusieurs antécédents », « un nombre peut n'avoir aucun antécédent », « ce tableau (un même x, deux valeurs) définit une fonction » (vrai/faux, 4 var.) ×2 — 2-325"],
  note="~5 questions. 6897aa8b (3e, « traduire f(a) = b » : phrases image / antécédent à cocher, 4 var.) ×2 : c'est du vocabulaire, il va en Cours. Aucun modèle de cours de 2de sur la notion de fonction aujourd'hui."),
 dict(p=P1, g='Images et antécédents', r='images et antécédents', t='Méthodes', m=[], ecrire=[
  "Sur un graphique : image de a ou antécédents de k, par où entrer ? (partir de a sur l'axe des abscisses / de k sur l'axe des ordonnées, et prendre TOUS les points ; pièges : lire l'image sur l'axe des abscisses, s'arrêter au premier point) (choix simple, 3 var.) ×2 — 2-492",
  "Avec une formule : image de a → calculer f(a) ; antécédents de k → résoudre f(x) = k (pièges : calculer f(k), résoudre f(x) = a) (choix simple, 3 var.) ×2 — 2-491"],
  note="~4 questions. La démarche du chapitre : savoir si on cherche une image ou un antécédent, puis d'où partir, dans le registre graphique comme dans le registre algébrique."),
 dict(p=P1, g='Images et antécédents', r='images et antécédents', t='Applications', m=[('cc88ebd3', 3), ('17809937', 3), ('7c7b7593', 2), ('af6aa5ef', 1)], ecrire=[],
  note="9 questions : images lues sur une courbe (dont f(a) + f(b), phrase juste) ; antécédents lus (0, 1, 2 ou 3 ; combien de solutions) ; image et antécédent par une formule (7c7b7593, 3e, 7 var.) ; f(n + 1), f(2n) (af6aa5ef, sans point : à signaler)."),
 dict(p=P1, g='Ensemble de définition', r='ensemble de définition', t='Cours', m=[], ecrire=[
  "Carte : ensemble de définition D_f (intervalle ou réunion d'intervalles) ; sur une courbe : disque plein = point de la courbe, disque vide = exclu ; un quotient n'est pas défini là où le dénominateur s'annule — 2-326",
  "Vrai ou faux : « f(x) = 1/(x − 3) est définie en 3 », « la courbe finit par un disque vide en 2 : 2 ∈ D_f », « f(x) = x² − 5x est définie sur ℝ », « D_f = ℝ \\ {1 ; −1} pour 1/(x² − 1) » (vrai/faux, 4 var.) ×2 — 2-326"],
  note="~3 questions. Les intervalles et ℝ \\ {a} viennent du chapitre 1."),
 dict(p=P1, g='Ensemble de définition', r='ensemble de définition', t='Applications', m=[('345beb60', 3), ('9723b1e4', 3)], ecrire=[],
  note="6 questions : lire D_f sur une courbe (bornes comprises ou non, réunion, branche infinie, asymptote verticale) ; D_f d'un quotient (une valeur interdite, deux, aucune ; polynôme). Pas de Méthodes : la seule démarche (chercher où le dénominateur s'annule) est dans la carte."),
 dict(p=P1, g='Courbe représentative', r='appartenance à une courbe', t='Cours', m=[('42c19a19', 2), ('db8b5dc8', 1)], ecrire=[
  "Carte : la courbe C_f est l'ensemble des points M(x ; y) tels que y = f(x) ; un point est un couple (x ; y) ; A(a ; b) ∈ C_f ⟺ f(a) = b ; l'ordonnée d'un point de C_f est l'image de son abscisse — 2-327"],
  note="~4 questions. 42c19a19 (A(a ; b) ∈ C_f : phrases vraies, quel point est sur C_f) ×2 ; db8b5dc8 (un couple appartient-il à A × B ?) ×1, le seul modèle du point 2-205 (couple, produit cartésien) que la répartition met dans ce chapitre."),
 dict(p=P1, g='Courbe représentative', r='appartenance à une courbe', t='Méthodes', m=[], ecrire=[
  "A(a ; b) est-il sur C_f ? (calculer f(a) et comparer à b) ; ordonnée du point d'abscisse a ? (calculer f(a)) ; abscisses des points d'ordonnée k ? (résoudre f(x) = k) ; A au-dessus ou en dessous ? (comparer b à f(a)) — pièges : calculer f(b), résoudre f(x) = a (choix simple, 4 var.) ×3 — 2-331"],
  note="~3 questions, sans calcul : choisir le calcul à faire selon ce qu'on connaît du point."),
 dict(p=P1, g='Courbe représentative', r='appartenance à une courbe', t='Applications', m=[('bcfbf5f8', 3), ('ddc60d24', 4), ('0eb2056b', 2)], ecrire=[],
  note="9 questions : un point est-il sur la courbe (polynôme, produit, quotient, valeur exacte) ; coordonnées d'un point (ordonnée, abscisse, points d'ordonnée donnée, intersection avec l'axe des abscisses) ; point au-dessus, sur ou en dessous d'une droite ou d'une courbe."),
 dict(p=P1, g='Fonctions en Python', r='Fonctions Python', t='Algorithmes', m=[('8d46dd50', 2), ('da04078f', 2), ('e4784c78', 3), ('6afa0305', 2)], ecrire=[],
  note="9 questions, les quatre points d'algorithmique du chapitre : appeler une fonction (f(a) + f(b), f(f(a)), l'instruction qui range l'image) ; un ou plusieurs arguments ; lire une fonction plus complexe (reste, seuil, compléter un test) ; écrire une fonction simple (f(x) polynôme, plus grand, tarif). Lire puis écrire : une progression, on garde tout. Les fonctions moyenne et écart type (4ce02817, f77e86cf) vont au chapitre 9."),
 dict(p=P1, g=None, r='Généralités sur les fonctions', t='Bilan', m=[('6897aa8b', 1), ('cc88ebd3', 1), ('17809937', 1), ('7c7b7593', 1), ('af6aa5ef', 1), ('345beb60', 1), ('9723b1e4', 1), ('42c19a19', 1), ('db8b5dc8', 1), ('bcfbf5f8', 1), ('ddc60d24', 1), ('0eb2056b', 1)], ecrire=[],
  note="12 de l'existant + les 5 neufs évaluables de la partie (sans les cartes) → ~17. Aucun programme : la série Python n'y entre pas. Rangement : voir la question 3."),
 dict(p=P2, g='Équations et inéquations', r='équations et inéquations f(x) = k', t='Cours', m=[], ecrire=[
  "Carte : f(x) = k → abscisses des points de C_f d'ordonnée k ; f(x) < k → abscisses des points de C_f sous la droite y = k ; f(x) = g(x) → abscisses des points d'intersection ; f(x) < g(x) → abscisses où C_f est sous C_g ; une lecture graphique donne en général des valeurs approchées — 2-336",
  "Vrai ou faux : « les solutions de f(x) = 3 se lisent sur l'axe des ordonnées », « f(x) < g(x) là où C_f est au-dessous de C_g », « pour f(x) ⩽ k, les bornes sont comprises », « une solution lue sur le graphique est toujours exacte » (vrai/faux, 4 var.) ×2 — 2-453"],
  note="~3 questions."),
 dict(p=P2, g='Équations et inéquations', r='équations et inéquations f(x) = k', t='Méthodes', m=[], ecrire=[
  "Graphique, algébrique ou outil numérique ? courbe donnée sans formule → graphique ; 3x − 5 = 7 → algébrique ; x³ + x = 5 à 0,01 près → outil numérique (choix simple, 3 var.) ×2 — 2-336",
  "f(x) < g(x) sur un graphique : quelle partie lire ? les abscisses des points où C_f est sous C_g (pièges : où C_g est sous C_f, les ordonnées, les seuls points d'intersection) ; même chose pour f(x) ⩾ k (choix simple, 3 var.) ×2 — 2-453"],
  note="~4 questions. Le BO demande de « choisir une méthode adaptée : graphique, algébrique, logicielle » : c'est la démarche du groupe."),
 dict(p=P2, g='Équations et inéquations', r='équations et inéquations f(x) = k', t='Applications', m=[('95ee57c8', 2), ('406fd9a8', 3), ('7efd2e76', 3)], ecrire=[
  "Outil numérique : tableau de valeurs (tableur ou calculatrice, pas 0,1) de f(x) et g(x) ; encadrer à 0,1 près la solution de f(x) = g(x) (case, 3 var.) — 2-452",
  "Outil numérique : même tableau ; donner un intervalle approché des solutions de f(x) < g(x) (case, 3 var.) — 2-454"],
  note="10 questions : f(x) < k sur une courbe (droite y = k tracée ou non) ; f(x) = g(x) (courbes, droites, g constante) ; f(x) < g(x) (quatre configurations). Les deux points « à l'aide d'un outil numérique » (2-452, 2-454) n'ont aucun modèle : les deux neufs les couvrent. Les antécédents (f(x) = k) sont déjà dans « Images et antécédents ». Écartés vers le chapitre 10 : 2a249385 et d86c9577 (f(x) = k, f(x) < k en se ramenant à une fonction de référence)."),
 dict(p=P2, g='Modéliser par une fonction', r='Généralités sur les fonctions', t='Problèmes', m=[('2d014bcb', 2)], ecrire=[
  "Une grandeur en fonction du temps (température, hauteur d'eau, population), donnée par sa courbe : lire une valeur, quand vaut-elle k (f(t) = k), pendant combien de temps dépasse-t-elle k (f(t) ⩾ k) (cases, 3 var.) ×2 — 2-495",
  "Une aire en fonction d'une longueur x (rectangle de périmètre fixé, carré découpé dans un coin) : expression de A(x), valeurs possibles de x (ensemble de définition), lire sur la courbe donnée pour quel x l'aire vaut k (cases, 3 var.) ×2 — 2-495"],
  note="~6 questions. 2d014bcb (abonnement, location, facture : f(x), une image, un antécédent) ×2. Le BO insiste sur la variable t et sur les situations géométriques : les deux neufs."),
 dict(p=P2, g=None, r='Généralités sur les fonctions', t='Bilan', m=[('95ee57c8', 1), ('406fd9a8', 1), ('7efd2e76', 1), ('2d014bcb', 1)], ecrire=[],
  note="4 de l'existant + les 7 neufs évaluables de la partie (vrai/faux, 2 méthodes, 2 outil numérique, 2 problèmes) → ~11. Rangé sous « Généralités sur les fonctions », nœud commun aux deux groupes."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5", "4", "3"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Image et antécédent', m=[('d820232a', 3), ('6ad254b4', 2)],
  note="5 questions de 3e : image et antécédents lus dans un tableau de valeurs et sur une courbe ; compléter un tableau de valeurs (formule, courbe)."),
 dict(titre='Formules et grandeurs', m=[('fa0c8afd', 1), ('cb545bd7', 2), ('e678f1d0', 2)],
  note="5 questions de 5e et 4e : « en fonction de » ; écrire une formule (taxi, aire, réservoir) ; passer d'une formule à un tableau ou un graphique."),
]

# Écartés, avec la raison.
ECARTES = [
 ('2a249385', "f(x) = k en se ramenant à une fonction de référence : chapitre 10"),
 ('d86c9577', "f(x) < k en se ramenant à une fonction de référence : chapitre 10"),
 ('1be27ddc', "reconnaître la famille d'une courbe : chapitre 10 (répertoire de courbes)"),
 ('5eec6d7d', "relier une courbe à sa fonction de référence : chapitre 10"),
 ('4ce02817', "fonction Python qui renvoie une moyenne : chapitre 9"),
 ('f77e86cf', "fonction Python qui renvoie un écart type : chapitre 9"),
]

# Questions à David
QUESTIONS = [
 "1. Écarter vers le chapitre 10 les quatre modèles de fonctions de référence (2a249385, d86c9577, 1be27ddc, 5eec6d7d) ? Recommandation : oui.",
 "2. Emprunter deux modèles de 3e dans les séries (6897aa8b en Cours, 7c7b7593 en Applications), donc niveauxAcceptes: [\"3\"] ? Recommandation : oui.",
 "3. Bilan de la partie 1 rangé sous « Généralités sur les fonctions » (le groupe Python est rangé en Algorithmique, mais le bilan n'a aucun programme) ? Recommandation : oui.",
 "4. Préparation : deux séries du collège (image et antécédent, 3e ; formules et grandeurs, 5e et 4e), niveauxPreparation: [\"5\", \"4\", \"3\"] ? Recommandation : oui.",
]
