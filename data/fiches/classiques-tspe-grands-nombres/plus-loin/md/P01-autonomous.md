L'inégalité de Bienaymé-Tchebychev majore, pour toutes les lois, la probabilité de s'écarter de l'espérance. Peut-on dire presque exactement ce que vaut cette probabilité ? Oui, quand on additionne beaucoup de variables aléatoires indépendantes de même loi : une courbe apparaît, toujours la même.

**Centrer et réduire.** Soit ~S~ une variable aléatoire d'espérance $\mu$ et d'écart type $\sigma>0$. On lui retranche $\mu$ (on la **centre**), puis on divise par $\sigma$ (on la **réduit**) :

$$Z=\dfrac{S-\mu}{\sigma}$$

~Z~ est l'écart à la moyenne, compté en nombre d'écarts types. Par exemple, si $\mu=10$ et $\sigma=2$, la valeur ~13~ de ~S~ donne la valeur ~1.5~ de ~Z~.

**Un dessin pour une pièce.** On lance ~2m~ fois une pièce équilibrée, de façon indépendante, et ~S~ est le nombre de piles. Quand ~S~ prend la valeur ~k~, ~Z~ prend la valeur $\dfrac{k-\mu}{\sigma}$. Pour chaque entier ~k~ de ~0~ à ~2m~, on trace un rectangle posé sur l'axe des abscisses, centré sur l'abscisse $\dfrac{k-\mu}{\sigma}$, de largeur $\dfrac{1}{\sigma}$ et d'aire $P(S=k)$. Deux rectangles voisins se touchent, et **une probabilité est une aire** : la probabilité que ~Z~ prenne l'une de plusieurs valeurs est la somme des aires des rectangles correspondants. L'aire totale vaut ~1~.

Par exemple, pour ~4~ lancers, l'écart type vaut ~1~. Voici le dessin ; chaque rectangle porte son aire, et les abscisses sont les valeurs de ~Z~.

```figure
fenetre: -3.2 ; 3.2 ; -0.6 ; 2.9
taille: moyenne
description: Cinq rectangles côte à côte, de largeur 1, centrés sur les abscisses -2, -1, 0, 1 et 2. Leurs aires sont 1/16, 1/4, 3/8, 1/4 et 1/16.
---
segment(point(-3.1, 0, visible=faux), point(3.1, 0, visible=faux), couleur="noir")
polygone(point(-2.5, 0, visible=faux), point(-1.5, 0, visible=faux), point(-1.5, 0.375, visible=faux), point(-2.5, 0.375, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(-1.5, 0, visible=faux), point(-0.5, 0, visible=faux), point(-0.5, 1.5, visible=faux), point(-1.5, 1.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(-0.5, 0, visible=faux), point(0.5, 0, visible=faux), point(0.5, 2.25, visible=faux), point(-0.5, 2.25, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(0.5, 0, visible=faux), point(1.5, 0, visible=faux), point(1.5, 1.5, visible=faux), point(0.5, 1.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
polygone(point(1.5, 0, visible=faux), point(2.5, 0, visible=faux), point(2.5, 0.375, visible=faux), point(1.5, 0.375, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
texte(-2, 0.675, "1/16", couleur="bleu")
texte(-2, -0.3, "-2")
texte(-1, 1.8, "1/4", couleur="bleu")
texte(-1, -0.3, "-1")
texte(0, 2.55, "3/8", couleur="bleu")
texte(0, -0.3, "0")
texte(1, 1.8, "1/4", couleur="bleu")
texte(1, -0.3, "1")
texte(2, 0.675, "1/16", couleur="bleu")
texte(2, -0.3, "2")
```

1. **L'équation de la courbe.** Exprimer $\mu$ et $\sigma^2$ en fonction de ~m~, et la hauteur du rectangle de la valeur ~k~ en fonction de $\sigma$ et de $P(S=k)$.

   On donne, pour tout entier ~j~ tel que $-m\leqslant j\leqslant m-1$ :

   $$\dfrac{P(S=m+j+1)}{P(S=m+j)}=\dfrac{m-j}{m+j+1}$$

   Quand une hauteur passe de $y_1$ à $y_2$, sa **variation relative** est $\dfrac{y_2-y_1}{y_1}$. Le **pas** est l'écart $\dfrac{1}{\sigma}$ entre deux centres voisins. On note $z=\dfrac{j}{\sigma}$ l'abscisse du centre du rectangle de la valeur ~m+j~. Exprimer, en fonction de ~z~ et de $\sigma$ seulement, la variation relative de la hauteur entre ce rectangle et le suivant, divisée par le pas. Montrer que, pour ~z~ fixé, cette expression tend vers $-z$ quand $\sigma$ tend vers $+\infty$.
2. **La courbe en cloche.** On admet que, quand le nombre de lancers augmente, les sommets des rectangles se rapprochent de la courbe d'une fonction ~f~, dérivable et strictement positive sur $\mathbb{R}$. Une variation de hauteur divisée par le pas est un taux de variation : elle se rapproche de $f'(z)$. La question 1) conduit donc à cette égalité, que l'on admet pour tout réel ~z~ :

   $$f'(z)=-zf(z)$$

   Déterminer toutes les fonctions ~f~ possibles, à l'aide de la fonction ~g~ définie par $g(z)=f(z)e^{\frac{z^2}{2}}$. On admet que l'aire totale sous la courbe vaut ~1~, comme celle des rectangles, et que cela impose $f(0)=\dfrac{1}{\sqrt{2\pi}}$. Étudier ~f~ (parité, limites, variations, points d'inflexion) et tracer sa courbe. Pour ~100~ lancers, comparer $f(0)$, $f(1)$ et $f(2)$ avec les hauteurs des rectangles de mêmes abscisses.
3. **Cent dés.** Soit $X_1$, $X_2$, …, $X_n$ un échantillon d'une loi quelconque, d'écart type non nul. On note $S_n$ la somme de ces variables, $\mu_n$ son espérance, $\sigma_n$ son écart type, et $Z_n=\dfrac{S_n-\mu_n}{\sigma_n}$. On admet le **théorème central limite** : pour tous réels ~a~ et ~b~ tels que ~a<b~,

   $$\lim\limits_{n \to +\infty} P(a\leqslant Z_n\leqslant b)=\int_a^b f(z)\,dz$$

   Quand ~n~ est grand, cette probabilité est donc presque égale à l'aire sous la courbe de ~f~ entre ~a~ et ~b~, quelle que soit la loi de départ. Aucune primitive de ~f~ ne s'écrit avec les fonctions connues (on l'admet).

   Écrire une fonction Python `aire(a, b)` qui calcule une valeur approchée de cette aire, en la découpant en ~10000~ rectangles de même largeur. On lance ~100~ dés équilibrés, de façon indépendante. Estimer, avec le théorème, la probabilité que la somme s'écarte de ~350~ d'au moins ~30~. Comparer avec le majorant de Bienaymé-Tchebychev et avec la valeur exacte, qui est environ ~0.084~.
4. **La taille d'un sondage.** On interroge ~n~ personnes au hasard dans une très grande population. Chacune est favorable à un projet avec la probabilité ~p~, où ~0<p<1~, indépendamment des autres. On note $F_n$ la fréquence des personnes favorables. L'aire sous la courbe de ~f~ entre ~-1.96~ et ~1.96~ est environ ~0.95~. En supposant ~n~ grand, trouver un nombre de personnes qui suffit, quel que soit ~p~, pour que $F_n$ soit à ~0.03~ près de ~p~ avec une probabilité d'au moins ~0.95~ environ. Comparer avec le nombre que donne l'inégalité de Bienaymé-Tchebychev.
