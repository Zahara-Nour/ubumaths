# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats vérifiés par le calcul ; signaler toute erreur.

## Fiche « Probabilités conditionnelles · Grands classiques » → `classiques/`

Catégorie `application`. Sections : S1 « Bien compter les issues », S2 « Une information change tout ».

- **C01 « L'erreur de d'Alembert »** (S1, A) — Histoire : en 1754, dans l'article « Croix ou pile » de l'Encyclopédie, d'Alembert se demande quelle est la
  probabilité d'obtenir au moins une fois pile en deux lancers ; il défend la réponse 2/3. Son raisonnement : si pile sort au premier lancer, la partie est
  finie ; il reste donc trois cas, P, FP, FF, dont deux favorables. (1) Deux lancers toujours effectués, 4 issues PP, PF, FP, FF, équiprobables (hypothèse : pièce
  équilibrée) : 3/4. (2) L'arbre de la partie qui s'arrête au premier pile : P 1/2, FP 1/4, FF 1/4 : trois issues, non équiprobables ; somme 1/2 + 1/4 = 3/4. (3) Départager
  par l'expérience : fonction `partie()` à compléter (renvoie 1 si pile sort au moins une fois en deux lancers, 0 sinon), puis `frequence(n)` ; n = 10 000 ; comparer à 0.75 et
  0.667 ; dire pourquoi une simulation ne démontre pas mais permet d'écarter 2/3 ; avec n = 10 la fréquence ne permet pas de trancher. (4) La même erreur ailleurs :
  « nombre de piles en deux lancers : 0, 1 ou 2, donc 1/3 chacun » : vrai : 1/4, 1/2, 1/4 ; « deux dés : la somme va de 2 à 12, 11 valeurs, donc P(7) = 1/11 » : vrai :
  6/36 = 1/6. (5) Trois lancers, arrêt au premier pile : 4 cas P, FP, FFP, FFF ; d'Alembert dirait 3/4 ; vrai : 1 − 1/8 = 7/8. Conclusion : compter les cas ne suffit pas,
  il faut des cas équiprobables.
- **C02 « Les deux enfants »** (S1, A) — Histoire : énigme popularisée par Martin Gardner en 1959. Modèle : familles de deux enfants, couples (aîné, cadet) FF, FG,
  GF, GG équiprobables (hypothèse ; en réalité il naît un peu plus de garçons). D « deux filles », A « l'aîné est une fille », M « au moins une fille ». (1) P(D) = 1/4 ;
  P_A(D) = 1/2 ; P_M(D) = 1/3 (P(M) = 3/4). Tableau de 400 familles, 100 de chaque type : retrouver 100/200 et 100/300. Expliquer : A et M ne gardent pas les mêmes familles. (2) Tout
  dépend de la façon dont on apprend l'information : on sonne chez une famille choisie au hasard, l'un des deux enfants, au hasard, ouvre ; c'est une fille (O).
  Arbre ou effectifs : sur 400 familles, une fille ouvre dans 100 + 50 + 50 = 200 ; deux filles : 100/200 = 1/2, et non 1/3. Expliquer : une famille FG n'envoie une fille ouvrir
  qu'une fois sur deux. (3) Simulation à compléter : parmi n familles, compter celles qui ont au moins une fille, et parmi elles celles qui en ont deux ; renvoyer le quotient ; proche
  de 1/3. (4) Le jour de naissance : « l'un des deux enfants au moins est une fille née un mardi ». Chaque enfant : 14 possibilités (sexe, jour) équiprobables ; 196 couples ; 27 avec au
  moins une fille née un mardi (14 + 14 − 1) ; parmi eux 13 avec deux filles (7 + 7 − 1) : 13/27 ≈ 0.481. Proche de 1/2 : l'information désigne presque un enfant. Dessiner
  mentalement un tableau 14 × 14 : une ligne et une colonne. Guidée seulement pour (4).
- **C03 « Les trois coffrets de Bertrand »** (S2, A) — Histoire : Joseph Bertrand, « Calcul des probabilités », 1889. Trois coffrets à deux tiroirs, une pièce par tiroir :
  coffret 1 or-or, coffret 2 argent-argent, coffret 3 or-argent. On choisit un coffret au hasard, puis un tiroir au hasard : la pièce est en or (R). Probabilité que l'autre pièce du
  coffret soit en or ? Raisonnement faux : « le coffret 2 est exclu, il en reste deux, donc 1/2 ». (1) Six pièces équiprobables ; trois en or, dont deux dans le
  coffret 1 : 2/3. (2) Avec l'arbre : P(C₁ ∩ R) = 1/3, P(C₃ ∩ R) = 1/6, P(R) = 1/2, P_R(C₁) = 2/3, P_R(C₃) = 1/3. Le coffret 1 montre toujours de l'or, le coffret 3 une fois sur
  deux. (3) Tableau de 600 parties : coffret 1 : 200 or, 0 argent ; coffret 2 : 0, 200 ; coffret 3 : 100, 100. 200/300. (4) L'argument de Bertrand par l'absurde : si, après une pièce d'or comme
  après une pièce d'argent, l'autre était du même métal une fois sur deux, sur 600 parties il y aurait 150 + 150 = 300 parties à métaux identiques ; or il y en a 400
  (coffrets 1 et 2). Contradiction. (5) Variante : dix coffrets, un seul or-or, neuf or-argent ; une pièce d'or sort : 20 pièces, 11 en or, 2 dans le coffret or-or : 2/11 ≈ 0.18
  (était 1/10). Avec un coffret or-or et m coffrets or-argent : 2/(m + 2) ; moins de 0.01 : m > 198, donc m ≥ 199.
- **C04 « Le problème de Monty Hall »** (S2, A) — Histoire : jeu inspiré d'une émission de télévision américaine ; posé en 1975 par le statisticien Steve Selvin, célèbre depuis 1990.
  Trois portes : une voiture derrière l'une, au hasard, une chèvre derrière les deux autres. On choisit la porte 1. L'animateur, qui sait où est la voiture, ouvre une autre porte
  et montre une chèvre (s'il a le choix, au hasard). Il propose de changer de porte. (1) Raisonner sur la stratégie, avant l'ouverture : garder gagne si le premier choix
  est bon : 1/3 ; changer gagne si le premier choix est mauvais : 2/3. (2) Raisonner après : il a ouvert la porte 3. Vᵢ « la voiture est derrière la porte i », O₂, O₃ « il ouvre la
  porte 2, 3 ». Arbre : V₁ → O₂ 1/2, O₃ 1/2 ; V₂ → O₃ 1 ; V₃ → O₂ 1. P(V₁∩O₃) = 1/6, P(V₂∩O₃) = 1/3, P(O₃) = 1/2 ; P_{O₃}(V₁) = 1/3, P_{O₃}(V₂) = 2/3. (3) Simulation :
  `partie(changer)` à compléter, 10 000 parties pour chaque stratégie. (4) L'animateur distrait : il ne sait pas où est la voiture, ouvre au hasard l'une des portes 2 et 3, et
  montre par chance une chèvre. Arbre : P(chèvre) = 2/3, P(V₁ et chèvre) = 1/3 : garder ou changer, 1/2. Même porte ouverte, même chèvre, autre probabilité : compte la façon dont on
  obtient l'information. (5) Cent portes, l'animateur en ouvre 98, toutes avec une chèvre : changer gagne avec 99/100. Avec n portes (n − 2 ouvertes) : garder 1/n, changer (n − 1)/n.
- **C05 « L'erreur du procureur »** (S2, A) — Histoire : en 1904, les mathématiciens Appell, Darboux et Poincaré ont dénoncé dans un rapport un mauvais usage des probabilités dans l'affaire
  Dreyfus. Affaire imaginaire : une trace est relevée ; elle correspond au coupable à coup sûr, et à une personne innocente prise au hasard avec la probabilité 1/10 000. La ville compte
  200 001 personnes : le coupable (un seul, il en fait partie) et 200 000 innocents. Un fichier donne une personne dont la trace correspond ; on n'a aucun autre indice : on suppose
  qu'elle est un habitant pris au hasard, dont on sait seulement que la trace correspond. Procureur : « une personne innocente n'avait qu'une chance sur 10 000 de correspondre ; la probabilité que l'accusé soit innocent est
  donc 1/10 000 ». T « la trace correspond », I « la personne est innocente ». (1) Traduire : P_I(T) = 1/10 000 ; le procureur parle de P_T(I). (2) Tableau d'effectifs attendus (en moyenne) : innocents
  20 correspondent, 199 980 non ; coupable 1, 0 ; total 21, 199 980. P_T(I) = 20/21 ≈ 0.952. (3) L'erreur de la défense : « 21 personnes correspondent, donc la trace ne
  sert à rien » : avant 1/200 001, après 1/21 : multipliée par 200 001/21 = 66 667/7 ≈ 9 524. (4) D'autres indices réduisent les suspects au coupable et N innocents : N/10 000 innocents attendus,
  P_T(I) = N/(N + 10 000). N = 10 000 : 1/2. P_T(I) ≤ 0.01 ⇔ 0.99N ≤ 100 (N + 10 000 > 0) ⇔ N ≤ 101 (N entier ; 100/0.99 ≈ 101.01). La trace seule ne prouve rien, avec une enquête elle
  devient forte. (5) Phrases à trier : $P_A(B)$ ou $P_B(A)$ ? « presque tous les accidents ont lieu à moins de 50 km de la maison », « tous les chats ont quatre pattes » / « cet animal a quatre pattes ». Rester
  sans chiffres. Sobre : pas de vraie affaire détaillée, pas de crime décrit.

## Fiche « Probabilités conditionnelles · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. Sections : S1 « Vers la 1re », S2 « Au-delà du programme ».

- **S1 P01 « Deux tests valent-ils mieux qu'un ? »** (A) — Notion neuve : l'indépendance. Expliquer : A et B (probabilités non nulles) sont indépendants quand savoir que A est réalisé ne change pas la probabilité
  de B : P_A(B) = P(B), ce qui revient à P(A ∩ B) = P(A) × P(B). Entraînement, un dé équilibré : « pair » et « au moins 5 » : 1/6 = 1/2 × 1/3, indépendants ; « pair » et « au moins 4 » : 1/3 ≠
  1/2 × 1/2, non. Puis : maladie 1 % ; sensibilité 0.9, spécificité 0.9 ; population 10 000 : 100 malades, 9 900 non malades. Un test positif : 90 et 990, P = 90/1080 = 1/12 ≈ 0.083. Second test aux seuls
  positifs, en supposant ses erreurs indépendantes de celles du premier **parmi les malades, et parmi les non malades** : 81 et 99, P = 81/180 = 9/20. Trois : 72.9 et 9.9 en moyenne, 81/92 ≈ 0.880. Subtilité : dans
  toute la population T₁ et T₂ ne sont pas indépendants : P(T₂) = P(T₁) = 0.108 (en imaginant les deux tests faits par tous), P_{T₁}(T₂) = 180/1080 = 1/6 ; normal : un premier positif rend la maladie plus probable. L'hypothèse peut
  être fausse : si une même cause fait toujours se tromper les deux tests chez les mêmes personnes, le second redonne 90 et 990 : on reste à 1/12, il n'apprend rien. Deux règles : « positif si les deux
  tests le sont » : 19 malades manqués, 99 faux positifs ; « positif si au moins un l'est » : 1 malade manqué, 1 881 faux positifs (9 900 × 0.19). Laquelle selon la situation ? Conclusion
  nuancée : oui, si les erreurs sont indépendantes ; et le choix de la règle dépend du risque accepté.
- **S2 P02 « Le filtre antispam »** (A) — Outil neuf : la cote et la règle de mise à jour (formule de Bayes, du nom de Thomas Bayes, XVIIIe siècle). Boîte de 1 000 messages : 400 indésirables (S), 600 utiles.
  Mot « gratuit » (G) : dans 50 % des indésirables (200), 5 % des utiles (30) : P_G(S) = 200/230 = 20/23 ≈ 0.870. **Cote** de S : c = P(S)/P(S̄) = 2/3 ; après G : 200/30 = 20/3 ; elle a été multipliée par
  10 = 0.5/0.05 = P_S(G)/P_{S̄}(G). Démontrer cette règle (P(S∩G) = P(S)P_S(G), etc.). Retour : p = c/(1 + c). Mot « urgent » : 30 % des indésirables, 6 % des utiles : facteur 5. Hypothèse « naïve » : parmi les
  indésirables, et parmi les utiles, la présence d'un mot ne change pas la fréquence des autres ; alors on multiplie de nouveau : 100/3, p = 100/103 ≈ 0.971. Vérifier avec les effectifs : 60 et 1.8 en moyenne. Mot « réunion » : 2 % et 20 % :
  facteur 1/10 : 10/3, p = 10/13 ≈ 0.769. L'ordre des mots ne compte pas. Seuil : le message part à la corbeille si p ≥ 0.99 ⇔ c ≥ 99. « gratuit », « urgent » : non (100/3) ; plus « cliquez » (20 % et 5 %, facteur 4) : 400/3 ≈ 133.3, p =
  400/403 ≈ 0.993 : oui. Programme : `cote_apres(cote, s, u)` et `proba(cote)`, à compléter (sans liste). Limites : deux mots toujours ensemble (« gratuit » et « cadeau ») comptent deux fois : cote exagérée ;
  un mot jamais vu dans un indésirable donne le facteur 0 : la cote reste 0 quels que soient les autres mots ; remède : ajouter 1 à chaque effectif. Un message sans mot repéré garde ici la cote 2/3 : on ne tient pas compte des mots absents (dit dans l'énoncé).
