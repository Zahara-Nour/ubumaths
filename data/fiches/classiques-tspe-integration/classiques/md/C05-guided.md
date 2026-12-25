Pour tout entier $n\geqslant1$, on pose $H_n=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$. Additionner un million de fractions à la main est impossible. Une intégrale donne pourtant une très bonne idée du résultat. La figure montre la courbe de la fonction $x\mapsto\dfrac{1}{x}$ et, sur chaque intervalle $[k\,;k+1]$, deux rectangles de hauteurs $\dfrac{1}{k}$ et $\dfrac{1}{k+1}$.

```figure
fenetre: -0.6 ; 8.2 ; -0.7 ; 5.2
taille: moyenne
description: La courbe y = 1/x, décroissante. Sur chacun des intervalles de 1 à 2, de 2 à 3, de 3 à 4 et de 4 à 5, un rectangle bleu dépasse la courbe et un rectangle orange reste en dessous.
---
polygone(point(1.4, 0, visible=faux), point(2.8, 0, visible=faux), point(2.8, 4, visible=faux), point(1.4, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(1.4, 0, visible=faux), point(2.8, 0, visible=faux), point(2.8, 2, visible=faux), point(1.4, 2, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
polygone(point(2.8, 0, visible=faux), point(4.2, 0, visible=faux), point(4.2, 2, visible=faux), point(2.8, 2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(2.8, 0, visible=faux), point(4.2, 0, visible=faux), point(4.2, 1.333, visible=faux), point(2.8, 1.333, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
polygone(point(4.2, 0, visible=faux), point(5.6, 0, visible=faux), point(5.6, 1.333, visible=faux), point(4.2, 1.333, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(4.2, 0, visible=faux), point(5.6, 0, visible=faux), point(5.6, 1, visible=faux), point(4.2, 1, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
polygone(point(5.6, 0, visible=faux), point(7, 0, visible=faux), point(7, 1, visible=faux), point(5.6, 1, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12)
polygone(point(5.6, 0, visible=faux), point(7, 0, visible=faux), point(7, 0.8, visible=faux), point(5.6, 0.8, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
segment(point(1.19, 4.706, visible=faux), point(1.349, 4.15, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.349, 4.15, visible=faux), point(1.509, 3.712, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.509, 3.712, visible=faux), point(1.668, 3.358, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.668, 3.358, visible=faux), point(1.827, 3.065, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.827, 3.065, visible=faux), point(1.986, 2.819, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.986, 2.819, visible=faux), point(2.146, 2.61, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.146, 2.61, visible=faux), point(2.305, 2.43, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.305, 2.43, visible=faux), point(2.464, 2.273, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.464, 2.273, visible=faux), point(2.623, 2.135, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.623, 2.135, visible=faux), point(2.783, 2.013, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.783, 2.013, visible=faux), point(2.942, 1.904, visible=faux), couleur="noir", epaisseur=2)
segment(point(2.942, 1.904, visible=faux), point(3.101, 1.806, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.101, 1.806, visible=faux), point(3.26, 1.718, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.26, 1.718, visible=faux), point(3.42, 1.638, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.42, 1.638, visible=faux), point(3.579, 1.565, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.579, 1.565, visible=faux), point(3.738, 1.498, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.738, 1.498, visible=faux), point(3.897, 1.437, visible=faux), couleur="noir", epaisseur=2)
segment(point(3.897, 1.437, visible=faux), point(4.057, 1.381, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.057, 1.381, visible=faux), point(4.216, 1.328, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.216, 1.328, visible=faux), point(4.375, 1.28, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.375, 1.28, visible=faux), point(4.534, 1.235, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.534, 1.235, visible=faux), point(4.694, 1.193, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.694, 1.193, visible=faux), point(4.853, 1.154, visible=faux), couleur="noir", epaisseur=2)
segment(point(4.853, 1.154, visible=faux), point(5.012, 1.117, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.012, 1.117, visible=faux), point(5.171, 1.083, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.171, 1.083, visible=faux), point(5.331, 1.051, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.331, 1.051, visible=faux), point(5.49, 1.02, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.49, 1.02, visible=faux), point(5.649, 0.991, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.649, 0.991, visible=faux), point(5.808, 0.964, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.808, 0.964, visible=faux), point(5.968, 0.938, visible=faux), couleur="noir", epaisseur=2)
segment(point(5.968, 0.938, visible=faux), point(6.127, 0.914, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.127, 0.914, visible=faux), point(6.286, 0.891, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.286, 0.891, visible=faux), point(6.445, 0.869, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.445, 0.869, visible=faux), point(6.604, 0.848, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.604, 0.848, visible=faux), point(6.764, 0.828, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.764, 0.828, visible=faux), point(6.923, 0.809, visible=faux), couleur="noir", epaisseur=2)
segment(point(6.923, 0.809, visible=faux), point(7.082, 0.791, visible=faux), couleur="noir", epaisseur=2)
segment(point(7.082, 0.791, visible=faux), point(7.242, 0.773, visible=faux), couleur="noir", epaisseur=2)
segment(point(7.242, 0.773, visible=faux), point(7.401, 0.757, visible=faux), couleur="noir", epaisseur=2)
segment(point(7.401, 0.757, visible=faux), point(7.56, 0.741, visible=faux), couleur="noir", epaisseur=2)
vecteur(point(0, 0, visible=faux), point(7.98, 0, visible=faux), couleur="gris")
vecteur(point(0, 0, visible=faux), point(0, 5, visible=faux), couleur="gris")
segment(point(0, 4, visible=faux), point(1.4, 4, visible=faux), couleur="gris", trait="tirets")
texte(1.4, -0.35, "1")
texte(2.8, -0.35, "2")
texte(4.2, -0.35, "3")
texte(5.6, -0.35, "4")
texte(7, -0.35, "5")
texte(-0.3, 4, "1")
texte(-0.25, -0.35, "0")
```

1. L'encadrement de $H_n$.
   a. Soit ~k~ un entier, $k\geqslant1$. Montrer que :

      $$\dfrac{1}{k+1}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant\dfrac{1}{k}$$

   b. En déduire que, pour tout $n\geqslant1$, $\ln(n+1)\leqslant H_n\leqslant1+\ln(n)$.
2. Des conséquences.
   a. Déterminer la limite de $H_n$, puis celle de $\dfrac{H_n}{\ln(n)}$.
   b. Encadrer $H_n$ pour $n=10^6$, avec des bornes arrondies au dixième.
   c. À partir de quel entier l'encadrement garantit-il que $H_n\geqslant20$ ? Montrer que $H_n<20$ si $n<\mathrm{e}^{19}$.
3. La même méthode, avec d'autres sommes.
   a. On pose $R_n=1+\dfrac{1}{\sqrt{2}}+\ldots+\dfrac{1}{\sqrt{n}}$. Montrer que $2\sqrt{n+1}-2\leqslant R_n\leqslant2\sqrt{n}-1$. Que peut-on dire de $R_n$ pour $n=10^6$ ?
   b. On pose $U_n=1+\dfrac{1}{2^2}+\ldots+\dfrac{1}{n^2}$. Montrer que $U_n\leqslant2-\dfrac{1}{n}$. En déduire que la suite $(U_n)$ converge.
4. Une tranche de la somme. Pour tout $n\geqslant1$, on pose $T_n=\dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n}$. Montrer que $\ln\left(\dfrac{2n+1}{n+1}\right)\leqslant T_n\leqslant\ln(2)$. En déduire la limite de $T_n$.
5. Une somme alternée. Pour tout $n\geqslant1$, on pose :

   $$A_n=1-\dfrac{1}{2}+\dfrac{1}{3}-\dfrac{1}{4}+\ldots+\dfrac{1}{2n-1}-\dfrac{1}{2n}$$

   a. Montrer que $A_n=H_{2n}-H_n$, puis que $A_n=T_n$. En déduire la limite de $A_n$.
   b. Compléter la fonction suivante, qui renvoie $A_n$. L'exécuter pour $n=1\,000$ et comparer à la limite.

      ```python
      def alternee(n):
          A = 0
          for k in range(1, n + 1):
              A = A + ......... - .........
          return A
      ```
