# Découpage et composition des séries de « Raisonner sur les entiers : multiples et diviseurs » (2de)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Multiples, diviseurs, fractions', 'Propositions et raisonnements'
S = [
 dict(p=P1, g='Multiples et diviseurs', r='multiples et diviseurs', t='Cours', m=[('be39c27d', 1, [2])], ecrire=[
  "Carte : a est un multiple de b s'il existe un entier k tel que a = kb ; on dit aussi que b est un diviseur de a, que b divise a ; reste nul dans la division euclidienne ; notations ℕ et ℤ ; 0 est multiple de tout entier ; les diviseurs vont par paires (36 = 4 × 9) — 2-236",
  "Vrai ou faux : « 0 est un multiple de 7 », « 1 divise tout entier », « −12 est un multiple de 4 », « si a est un multiple de b, alors b est un multiple de a », « 7 est un diviseur de 7 », « 2,5 × 4 = 10, donc 10 est un multiple de 2,5 » (vrai/faux, 6 var.) ×2 — 2-418"],
  note="~4 questions. be39c27d (∈ ℕ, ∈ ℤ : affirmations à cocher), variation 3 seule : le point 2-235 (notations ℕ et ℤ) est de ce chapitre ; les deux autres variations (compter les entiers d'un intervalle) sont déjà dans le chapitre 1."),
 dict(p=P1, g='Multiples et diviseurs', r='multiples et diviseurs', t='Méthodes', m=[], ecrire=[
  "Quelle démarche ? montrer que 6n + 15 est un multiple de 3 → factoriser par 3 ; savoir si 1 001 est un multiple de 7 → division euclidienne, reste nul ; montrer que 100 n'est pas un multiple de 7 → un reste non nul ; trouver tous les diviseurs de 84 → tester jusqu'à 9 (9² > 84), par paires (pièges : vérifier sur des exemples de n, s'arrêter à 84 / 2, oublier le diviseur associé) (choix simple, 4 var.) ×3 — 2-236"],
  note="~3 questions, sans calcul : choisir comment prouver qu'un nombre (ou une expression littérale) est, ou n'est pas, un multiple."),
 dict(p=P1, g='Multiples et diviseurs', r='multiples et diviseurs', t='Applications', m=[('fa65910d', 4, [0, 1, 2, 3, 4]), ('2be2c495', 3), ('943033bf', 2), ('5e6ce5a3', 1)], ecrire=[],
  note="10 questions : a = k × b (trouver k, est-ce un multiple, 6n + 15 = 3 × (…), cocher les multiples) ; division euclidienne (égalité, sachets, équipes) ; critères de divisibilité (cocher, chiffre manquant) ; tous les diviseurs par paires. fa65910d sans sa variation 6 (labyrinthe, déjà fait au cycle 3)."),
 dict(p=P1, g='Pair, impair', r='pair ou impair', t='Cours', m=[], ecrire=[
  "Carte : n est pair s'il existe un entier k tel que n = 2k, impair s'il existe un entier k tel que n = 2k + 1 ; deux entiers consécutifs n et n + 1 : l'un est pair ; pair + pair, impair + impair, pair × entier sont pairs — 2-419",
  "Vrai ou faux : « la somme de deux impairs est impaire », « le produit d'un pair par n'importe quel entier est pair », « n(n + 1) est toujours pair », « 2k + 1 est impair pour tout entier k », « 3n est toujours impair » (vrai/faux, 5 var.) ×2 — 2-419"],
  note="~3 questions."),
 dict(p=P1, g='Pair, impair', r='pair ou impair', t='Applications', m=[('d264f7aa', 4)], ecrire=[],
  note="4 questions : parité de an + b ; montrer qu'une somme, un produit est pair (2 × (…)) ; impair (2 × (…) + 1) ; parité de n² + n, n(n + 1), n² + 1 selon la parité de n. Pas de Méthodes : la démarche (écrire 2 × (entier)) est dans la carte et dans les cases."),
 dict(p=P1, g='Fractions irréductibles', r='simplification', t='Cours', m=[('2e1902bf', 1, [0]), ('37ffa268', 2)], ecrire=[],
  note="3 questions de 3e : carte « fraction irréductible, simplifier » ; vrai/faux « cette fraction est-elle irréductible ? » (15/28, 21/35, 91/65). Le point 2-238 (présenter les fractions sous forme irréductible) reprend le cycle 4 ; aucun Cours de 2de."),
 dict(p=P1, g='Fractions irréductibles', r='simplification', t='Méthodes', m=[('cd02a2c3', 1), ('f15363a0', 2)], ecrire=[],
  note="3 questions de 3e : diviser par le produit des facteurs premiers communs ; vérifier qu'une fraction est irréductible (décomposer ; « 91/65 : ni 2, ni 3, ni 5 » ne suffit pas)."),
 dict(p=P1, g='Fractions irréductibles', r='simplification', t='Applications', m=[('73bceb97', 3), ('b0c57a57', 2), ('c8b439d7', 2)], ecrire=[],
  note="7 questions : nombre premier, décomposition en facteurs premiers (73bceb97, 2de, sans point : à relier à 2-238 ?) ; fraction irréductible à grands nombres (b0c57a57) ; calculer et donner un résultat irréductible (c8b439d7, 3e)."),
 dict(p=P1, g='Multiples et parité', r='Divisibilité', t='Démonstrations', m=[('83082954', 3), ('ae8fc470', 3)], ecrire=[],
  note="6 questions, les deux démonstrations du BO : la somme de deux multiples de a est un multiple de a ; le carré d'un impair est impair (compléter, justifier, ranger les étapes)."),
 dict(p=P1, g='Multiples en Python', r='multiples et diviseurs', t='Algorithmes', m=[('76ada660', 3), ('2806f748', 3), ('5bd3323d', 2), ('e2cc8a48', 2)], ecrire=[],
  note="10 questions : les deux exemples d'algorithme du BO (est-ce un multiple ? avec % puis sans ; plus grand multiple de a inférieur ou égal à b, avec une boucle puis sans) ; instruction conditionnelle (exécuter un if / elif / else ; écrire la condition « pair », « multiple de d », « moins de n ans »). Exécuter puis écrire : une progression, on garde tout."),
 dict(p=P1, g='Problèmes sur les entiers', r='Divisibilité', t='Problèmes', m=[('53c55b4a', 3), ('0bd51758', 4), ('f4a88e1a', 2)], ecrire=[],
  note="9 questions : entiers consécutifs, escalier 2 par 2 et 3 par 3 (53c55b4a) ; sachets identiques, rubans, phares (0bd51758, PGCD et PPCM sans le mot) ; engrenages, bus qui repartent ensemble (f4a88e1a, 3e)."),
 dict(p=P1, g=None, r='Arithmétique', t='Bilan', m=[('be39c27d', 1, [2]), ('fa65910d', 1, [0, 1, 2, 3, 4]), ('2be2c495', 1), ('943033bf', 1), ('5e6ce5a3', 1), ('d264f7aa', 2), ('37ffa268', 1), ('cd02a2c3', 1), ('f15363a0', 1), ('73bceb97', 1), ('b0c57a57', 1), ('c8b439d7', 1), ('53c55b4a', 1), ('0bd51758', 1), ('f4a88e1a', 1)], ecrire=[],
  note="16 de l'existant + les 3 neufs évaluables (deux vrai/faux, une Méthode) → ~19. Aucun programme, aucune démonstration : ni 83082954, ni ae8fc470, ni la série Python. Rangé sous « Arithmétique », nœud commun à Divisibilité et à simplification (voir la question 2)."),
 dict(p=P2, g='Propositions', r='Proposition mathématique', t='Cours', m=[('fa39b703', 2), ('9207c6e6', 2)], ecrire=[
  "Carte : une proposition mathématique est une phrase dont on peut dire si elle est vraie ou fausse ; « 3x + 1 » ou « résoudre … » n'en sont pas ; une lettre peut désigner une variable (« soit n un entier ») ; « n est pair » s'écrit « il existe un entier k tel que n = 2k » — 2-208"],
  note="5 questions : la carte ; proposition ou non, vraie ou fausse (fa39b703) ; traduire une phrase avec une variable (9207c6e6). Tout est « à savoir » à choix : Cours."),
 dict(p=P2, g='Pour tout, il existe, négation', r='Quantificateurs et négation', t='Cours', m=[('c4e19f99', 2)], ecrire=[
  "Carte : « pour tout x, … » est vraie si elle l'est pour chaque x, fausse dès qu'un x la met en défaut (contre-exemple) ; « il existe x tel que … » est vraie dès qu'un x convient ; négation de x > a : x ⩽ a ; négation de « n est pair » : « n est impair » ; la négation de « pour tout x, P » est « il existe x tel que non P » — 2-215",
  "Vrai ou faux : « pour montrer qu'une proposition « pour tout » est fausse, un contre-exemple suffit », « pour montrer qu'elle est vraie, la vérifier sur cinq exemples suffit », « pour montrer une proposition « il existe », un exemple suffit », « la négation de x < 3 est x > 3 » (vrai/faux, 4 var.) ×2 — 2-412"],
  note="~5 questions. c4e19f99 (négation de x > a, d'une phrase) : à choix, en Cours."),
 dict(p=P2, g='Pour tout, il existe, négation', r='Quantificateurs et négation', t='Applications', m=[('61d0571e', 2), ('24fd6a10', 2)], ecrire=[],
  note="4 questions : une proposition « pour tout » est-elle vraie (x² ⩾ 0, x² ⩾ x, (x + a)²…) ; n² + n + 41 vérifié pour cinq valeurs ne suffit pas ; « il existe » vraie ou fausse, donner un tel entier."),
 dict(p=P2, g='Réciproque et contraposée', r='Implication et équivalence', t='Cours', m=[], ecrire=[
  "Carte : « si P, alors Q » ; réciproque : « si Q, alors P » ; contraposée : « si non Q, alors non P » ; une implication et sa contraposée sont vraies ou fausses ensemble ; la réciproque d'une implication vraie peut être fausse (si n est multiple de 4, alors n est pair) — 2-214",
  "Vrai ou faux : « la réciproque d'une implication vraie est vraie », « une implication et sa contraposée sont toujours vraies ou fausses ensemble », « la contraposée de « si P, alors Q » est « si Q, alors P » », « la réciproque de « si n est un multiple de 4, alors n est pair » est vraie » (vrai/faux, 4 var.) ×2 — 2-411"],
  note="~3 questions."),
 dict(p=P2, g='Réciproque et contraposée', r='Implication et équivalence', t='Applications', m=[('5426cead', 2), ('bed58c24', 1)], ecrire=[],
  note="3 questions : formuler la réciproque, dire si elle est vraie ; formuler la contraposée. Les points d'implication (2-213, 409, 410 : formuler, vraie ?, équivalence) sont au chapitre 7 : 214f7500, e05203b0, 75d0fc89 y vont."),
 dict(p=P2, g='Contre-exemple, disjonction des cas', r='Raisonnements', t='Méthodes', m=[], ecrire=[
  "Quelle démarche ? « pour tout réel x, x² ⩾ x » est fausse → un contre-exemple ; « pour tout entier n, n² + n est pair » → disjonction des cas, n pair ou impair ; « il existe un entier n tel que n² = 2n » → un exemple ; « pour tout entier n, 2n + 1 est impair » → une démonstration générale (pièges : vérifier sur quelques valeurs ; un contre-exemple pour une proposition vraie) (choix simple, 4 var.) ×3 — 2-212"],
  note="~3 questions, sans calcul : la démarche de toute la partie 2."),
 dict(p=P2, g='Contre-exemple, disjonction des cas', r='Raisonnements', t='Applications', m=[('f98164b1', 3), ('6cd78094', 3)], ecrire=[],
  note="6 questions : donner un contre-exemple (x² ⩾ ax, (x + a)², multiples, 1/x) ; disjonction des cas sur n(n + 1) + 2c (quels cas, compléter, ranger)."),
 dict(p=P2, g=None, r='Logique', t='Bilan', m=[('fa39b703', 1), ('9207c6e6', 1), ('c4e19f99', 1), ('61d0571e', 1), ('24fd6a10', 1), ('5426cead', 1), ('bed58c24', 1), ('f98164b1', 1), ('6cd78094', 1)], ecrire=[],
  note="9 de l'existant + les 4 neufs évaluables (trois vrai/faux, une Méthode) → ~13. Rangé sous « Logique », nœud commun aux quatre groupes. 6cd78094 parle d'une démarche (quels cas distinguer) : ce n'est pas une démonstration du BO, il reste permis."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["5", "3"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Multiples, diviseurs, critères de divisibilité', m=[('faf57d3b', 2), ('e81493f7', 1), ('f7d51551', 2)],
  note="5 questions : est-ce un multiple, un diviseur (5e) ; divisible par 3 (5e) ; chiffre manquant pour être divisible par 9, 3, 2 et 3 (3e)."),
]

# Écartés, avec la raison.
ECARTES = [
 ('214f7500', "formuler une implication (2-213) : chapitre 7"),
 ('e05203b0', "une implication est-elle vraie ? (2-410) : chapitre 7"),
 ('75d0fc89', "implication ou équivalence ? (2-409) : chapitre 7"),
 ('0ab3faa5', "nier une proposition quantifiée : 1re spé"),
 ('ab663da7', "démontrer par contraposée : 1re spé (raisonnement par contraposée hors 2de)"),
 ('93f9ecdf', "reconnaître un type de raisonnement : 1re spé"),
 ('90dca27a', "simplifier une fraction (3e) : le chapitre a déjà b0c57a57 et c8b439d7"),
 ('49a3d8ad', "partage en lots identiques (3e) : 0bd51758 (2de) couvre la même situation"),
 ('9f9bddbd', "conditions composées en Scratch (3e) : le chapitre est en Python"),
]

# Modèles publiés retenus à compléter (aucune erreur prévue sur une case d'écriture, selon question:specs) :
A_COMPLETER = ['83082954', 'ae8fc470', '76ada660', '2806f748', '5bd3323d', '53c55b4a', 'b0c57a57', '6cd78094']

# Questions à David
QUESTIONS = [
 "1. Emprunter des modèles de 3e (fractions irréductibles : 2e1902bf, 37ffa268, cd02a2c3, f15363a0, c8b439d7 ; problèmes : f4a88e1a), donc niveauxAcceptes: [\"3\"] ? Recommandation : oui (aucun Cours ni Méthode de 2de sur les fractions).",
 "2. Bilan de la partie 1 rangé sous « Arithmétique » (nœud commun à Divisibilité et à « simplification », qui est sous Fractions) ? Recommandation : oui.",
 "3. Série Algorithmes rangée sous « multiples et diviseurs », alors que deux de ses modèles (5bd3323d, e2cc8a48) sont rangés sous « instructions conditionnelles » ? Recommandation : oui (les conditions servent ici à tester un multiple).",
 "4. Préparation : une série du collège (multiples, diviseurs, critères), niveauxPreparation: [\"5\", \"3\"] ? Recommandation : oui.",
 "5. Les points d'implication (2-213, 409, 410) sont au chapitre 7, la réciproque et la contraposée (2-214, 411) ici : la carte de réciproque et contraposée rappelle donc ce qu'est « si P, alors Q ». Garder la répartition ? Recommandation : oui.",
]
