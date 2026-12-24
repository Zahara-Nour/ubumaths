**Partie A : études de deux fonctions**

On considère les deux fonctions $f$ et $g$ définies sur l'intervalle $[0\,;\,+\infty[$ par :

$$f(x)=0{,}06\left(-x^2+13{,}7x\right)$$

et

$$g(x)=(-0{,}15x+2{,}2)\,\mathrm{e}^{0{,}2x}-2{,}2.$$

On admet que les fonctions $f$ et $g$ sont dérivables et on note $f'$ et $g'$ leurs fonctions dérivées respectives.

1. On donne le tableau de variations complet de la fonction $f$ sur l'intervalle $[0\,;\,+\infty[$.

   ```variation
   variable: x
   domain: 0, 6.85, +inf

   variation: f(x)
     0: 0, bottom
     6.85: f(6.85), top
     +inf: -inf, bottom
   ```

   1. Justifier la limite de $f$ en $+\infty$.
   2. Justifier les variations de la fonction $f$.
   3. Résoudre l'équation $f(x)=0$.
2.
   1. Déterminer la limite de $g$ en $+\infty$.
   2. Démontrer que, pour tout réel $x$ appartenant à $[0\,;\,+\infty[$ on a :

      $$g'(x)=(-0{,}03x+0{,}29)\,\mathrm{e}^{0{,}2x}.$$
   3. Étudier les variations de la fonction $g$ et dresser son tableau de variations sur $[0\,;\,+\infty[$.

      Préciser une valeur approchée à $10^{-2}$ près du maximum de $g$.
   4. Montrer que l'équation $g(x)=0$ admet une unique solution non nulle et déterminer, à $10^{-2}$ près, une valeur approchée de cette solution.

**Partie B : trajectoires d'une balle de golf**

Pour frapper la balle, un joueur de golf utilise un instrument appelé « club » de golf.

On souhaite exploiter les fonctions $f$ et $g$ étudiées en **partie A** pour modéliser de deux façons différentes la trajectoire d'une balle de golf. On suppose que le terrain est parfaitement plat.

On admettra ici que $13{,}7$ est la valeur qui annule la fonction $f$ et une approximation de la valeur qui annule la fonction $g$.

On donne ci-dessous les représentations graphiques de $f$ et $g$ sur l'intervalle $[0\,;\,13{,}7]$.

```figure
fenetre: -1 ; 15 ; -1 ; 4
taille: grande
axes: oui
grille: 1 ; 1
graduations: non
description: Courbes de f et de g sur [0 ; 13,7]. Elles partent toutes les deux de l'origine et rejoignent l'axe des abscisses en 13,7. La courbe de f est symétrique, son sommet est à environ 2,8 pour x proche de 7. La courbe de g monte plus lentement, passe au-dessus de celle de f vers x = 8, atteint environ 3 pour x proche de 9,7, puis descend plus vite.
---
pour k de 0 a 39:
    a = 0.3425 * k
    b = a + 0.3425
    U = point(a, 0.06 * a * (13.7 - a), visible=faux)
    V = point(b, 0.06 * b * (13.7 - b), visible=faux)
    c = segment(U, V, couleur="rouge")
pour k de 0 a 39:
    a = 0.3425 * k
    b = a + 0.3425
    U = point(a, (2.2 - 0.15 * a) * exp(0.2 * a) - 2.2, visible=faux)
    V = point(b, (2.2 - 0.15 * b) * exp(0.2 * b) - 2.2, visible=faux)
    c = segment(U, V, couleur="bleu")
texte(1, -0.4, "1")
texte(-0.35, 1, "1")
texte(13.7, -0.45, "13,7")
texte(2.4, 2.5, "𝒞", couleur="rouge")
texte(2.75, 2.35, "f", couleur="rouge")
texte(12.6, 2.6, "𝒞", couleur="bleu")
texte(12.95, 2.45, "g", couleur="bleu")
```

Pour $x$ représentant la distance horizontale parcourue par la balle en dizaine de yards après la frappe (avec $0\leqslant x\leqslant13{,}7$), $f(x)$ (ou $g(x)$ selon le modèle) représente la hauteur correspondante de la balle par rapport au sol, en dizaine de yards ($1$ yard correspond à environ $0{,}914$ mètre).

On appelle « angle de décollage » de la balle, l'angle entre l'axe des abscisses et la tangente à la courbe ($\mathcal{C}_f$ ou $\mathcal{C}_g$ selon le modèle) en son point d'abscisse $0$. Une mesure de l'angle de décollage de la balle est un nombre réel $d$ tel que $\tan(d)$ est égal au coefficient directeur de cette tangente.

De même, on appelle « angle d'atterrissage » de la balle, l'angle entre l'axe des abscisses et la tangente à la courbe ($\mathcal{C}_f$ ou $\mathcal{C}_g$ selon le modèle) en son point d'abscisse $13{,}7$. Une mesure de l'angle d'atterrissage de la balle est un nombre réel $a$ tel que $\tan(a)$ est égal à l'opposé du coefficient directeur de cette tangente.

Tous les angles sont mesurés en degré.

Le schéma illustre les angles de décollage et d'atterrissage associés à la courbe $\mathcal{C}_f$.

```figure
fenetre: -0.8 ; 15 ; -1 ; 3.5
taille: grande
axes: oui
graduations: non
description: Courbe de f, avec ses tangentes aux points d'abscisses 0 et 13,7. L'angle d est entre l'axe des abscisses et la première tangente, l'angle a entre l'axe des abscisses et la seconde. Les deux angles semblent égaux.
---
pour k de 0 a 39:
    a = 0.3425 * k
    b = a + 0.3425
    U = point(a, 0.06 * a * (13.7 - a), visible=faux)
    V = point(b, 0.06 * b * (13.7 - b), visible=faux)
    c = segment(U, V, couleur="rouge")
O = point(0, 0, visible=faux)
R = point(13.7, 0, visible=faux)
T = point(2, 1.644, visible=faux)
W = point(12.7, 0.822, visible=faux)
t1 = droite(O, T)
t2 = droite(R, W)
d1 = angle(R, O, T, marque="arc", remplissage="gris")
a1 = angle(W, R, O, marque="arc", remplissage="gris")
texte(1.6, 0.45, "d")
texte(12.1, 0.45, "a")
texte(14.45, 0.38, "13,7")
texte(6.7, 2.3, "𝒞", couleur="rouge")
texte(7.05, 2.15, "f", couleur="rouge")
```

Le schéma illustre les angles de décollage et d'atterrissage associés à la courbe $\mathcal{C}_g$.

```figure
fenetre: -0.8 ; 15 ; -1 ; 3.5
taille: grande
axes: oui
graduations: non
description: Courbe de g, avec ses tangentes aux points d'abscisses 0 et 13,7. L'angle d, entre l'axe des abscisses et la première tangente, est petit ; l'angle a, entre l'axe des abscisses et la seconde tangente, est bien plus grand.
---
pour k de 0 a 39:
    a = 0.3425 * k
    b = a + 0.3425
    U = point(a, (2.2 - 0.15 * a) * exp(0.2 * a) - 2.2, visible=faux)
    V = point(b, (2.2 - 0.15 * b) * exp(0.2 * b) - 2.2, visible=faux)
    c = segment(U, V, couleur="bleu")
O = point(0, 0, visible=faux)
R = point(13.7, 0, visible=faux)
T = point(2, 0.580, visible=faux)
W = point(12.7, 1.870, visible=faux)
t1 = droite(O, T)
t2 = droite(R, W)
d1 = angle(R, O, T, marque="arc", remplissage="gris")
a1 = angle(W, R, O, marque="arc", remplissage="gris")
texte(3.1, 0.35, "d")
texte(12.2, 0.5, "a")
texte(14.45, 0.38, "13,7")
texte(8.2, 1.5, "𝒞", couleur="bleu")
texte(8.55, 1.35, "g", couleur="bleu")
```

1. *Première modélisation :* on rappelle qu'ici, l'unité étant la dizaine de yards, $x$ représente la distance horizontale parcourue par la balle après la frappe et $f(x)$ la hauteur correspondante de la balle.

   Selon ce modèle :
   1. Quelle est la hauteur maximale, en yard, atteinte par la balle au cours de sa trajectoire ?
   2. Vérifier que $f'(0)=0{,}822$.
   3. Donner une mesure en degré de l'angle de décollage de la balle, arrondie au dixième. (On pourra éventuellement utiliser le tableau ci-dessous.)
   4. Quelle propriété graphique de la courbe $\mathcal{C}_f$ permet de justifier que les angles de décollage et d'atterrissage de la balle sont égaux ?
2. *Seconde modélisation :* on rappelle qu'ici, l'unité étant la dizaine de yards, $x$ représente la distance horizontale parcourue par la balle après la frappe et $g(x)$ la hauteur correspondante de la balle.

   Selon ce modèle :
   1. Quelle est la hauteur maximale, en yard, atteinte par la balle au cours de sa trajectoire ?

      On précise que $g'(0)=0{,}29$ et $g'(13{,}7)\approx-1{,}87$.
   2. Donner une mesure en degré de l'angle de décollage de la balle, arrondie au dixième. (On pourra éventuellement utiliser le tableau ci-dessous.)
   3. Justifier que $62$ est une valeur approchée, arrondie à l'unité près, d'une mesure en degré de l'angle d'atterrissage de la balle.

**Tableau :** extrait d'une feuille de calcul donnant une mesure en degré d'un angle quand on connait sa tangente :

|    | A | B | C | D | E | F | G |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | $\tan(\theta)$ | 0,815 | 0,816 | 0,817 | 0,818 | 0,819 | 0,82 |
| 2 | $\theta$ (°) | 39,18 | 39,21 | 39,25 | 39,28 | 39,32 | 39,35 |
| 3 |    |    |    |    |    |    |    |
| 4 | $\tan(\theta)$ | 0,285 | 0,286 | 0,287 | 0,288 | 0,289 | 0,29 |
| 5 | $\theta$ (°) | 15,91 | 15,96 | 16,01 | 16,07 | 16,12 | 16,17 |

Suite de la feuille, avec la colonne A répétée :

|    | A | H | I | J | K | L | M |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | $\tan(\theta)$ | 0,821 | 0,822 | 0,823 | 0,824 | 0,825 | 0,826 |
| 2 | $\theta$ (°) | 39,39 | 39,42 | 39,45 | 39,49 | 39,52 | 39,56 |
| 3 |    |    |    |    |    |    |    |
| 4 | $\tan(\theta)$ | 0,291 | 0,292 | 0,293 | 0,294 | 0,295 | 0,296 |
| 5 | $\theta$ (°) | 16,23 | 16,28 | 16,33 | 16,38 | 16,44 | 16,49 |

**Partie C : interrogation des modèles**

À partir d'un grand nombre d'observations des performances de joueurs professionnels, on a obtenu les résultats moyens suivants :

| Grandeur | Résultat moyen |
| :--- | :---: |
| Angle de décollage en degré | 24 |
| Hauteur maximale en yard | 32 |
| Angle d'atterrissage en degré | 52 |
| Distance horizontale en yard au point de chute | 137 |

Quel modèle, parmi les deux étudiés précédemment, semble le plus adapté pour décrire la frappe de la balle par un joueur professionnel ? La réponse sera justifiée.
