On considère une pyramide à base carrée formée de boules identiques empilées les unes sur les autres :

```figure
fenetre: -0.2 ; 16.7 ; 0 ; 11.4
taille: moyenne
description: Pyramide de boules grises posée sur un sol carré gris clair. Elle a six étages. Le dernier étage, en bas, compte 6 boules sur 6 ; celui du haut compte une seule boule.
---
sol = polygone(point(0.1, 6.1, visible=faux), point(13, 7.7, visible=faux), point(16.4, 1.8, visible=faux), point(3.7, 0.2, visible=faux), couleur="#d4d4d4", remplissage="#d4d4d4", opacite_fond=1)
pour m de 0 a 5:
    pour k de 0 a 5 - m:
        p = 5 - m - k
        pour i de 0 a 5 - m:
            x = 5.27 + 1.66 * i - 0.454 * p + 0.605 * m
            y = 2.35 + 0.2 * i + 0.77 * p + 1.55 * m
            b = cercle(point(x, y, visible=faux), rayon=0.84, couleur="#8a8a8a", epaisseur=0.8, remplissage="#a3a3a3", opacite_fond=1)
            r = cercle(point(x - 0.27, y + 0.3, visible=faux), rayon=0.22, couleur="#e5e5e5", epaisseur=0.5, remplissage="#e5e5e5", opacite_fond=1)
```

- le 1er étage, situé au niveau le plus haut, est composé de 1 boule ;
- le 2e étage, niveau juste en dessous, est composé de 4 boules ;
- le 3e étage possède 9 boules ;
- …
- le $n$-ième étage possède $n^2$ boules.

Pour tout entier $n\geqslant1$, on note $u_n$ le nombre de boules qui composent le $n$-ième étage en partant du haut de la pyramide. Ainsi, $u_n=n^2$.

1. Calculer le nombre total de boules d'une pyramide de 4 étages.
2. On considère la suite $(S_n)$ définie pour tout entier $n\geqslant1$ par

   $$S_n=u_1+u_2+\ldots+u_n.$$

   1. Calculer $S_5$ et interpréter ce résultat.
   2. On considère la fonction `pyramide` ci-dessous écrite de manière incomplète en langage Python.

      Recopier et compléter sur la copie le cadre ci-dessous de sorte que, pour tout entier naturel non nul $n$, l'instruction `pyramide(n)` renvoie le nombre de boules composant une pyramide de $n$ étages.

      ```python
      def pyramide(n):
          S = 0
          for i in range(1, n+1):
              S = ...
          return ...
      ```
   3. Vérifier que pour tout entier naturel $n$ :

      $$\begin{array}{l}\dfrac{n(n+1)(2n+1)}{6}+(n+1)^2\\
      \;\\
      \quad=\dfrac{(n+1)(n+2)[2(n+1)+1]}{6}\end{array}$$
   4. Démontrer par récurrence que pour tout entier $n\geqslant1$ :

      $$S_n=\dfrac{n(n+1)(2n+1)}{6}.$$
3. Un marchand souhaite disposer des oranges en pyramide à base carrée. Il possède 200 oranges. Combien d'oranges utilise-t-il pour construire la plus grande pyramide possible ?
