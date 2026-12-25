Les premiers cas suggèrent une formule fausse. Pour trouver la vraie, on compte les cordes et leurs croisements.

1.
   a. Avec ~2~ points, une corde partage le disque en deux : **$R(2)=2$**. Avec ~3~ points, on compte un triangle et ~3~ régions au bord : **$R(3)=4$**. Avec ~4~ points, on compte ~4~ triangles autour du croisement et ~4~ régions au bord : **$R(4)=8$**.
   b. On compte ~16~ régions : ~5~ au bord et ~11~ à l'intérieur du pentagone. **$R(5)=16$.**

      ```figure
      fenetre: -2.2 ; 2.2 ; -2.2 ; 2.2
      taille: moyenne
      description: Un cercle, 5 points sur ce cercle et les 10 cordes qui les relient. Les 5 croisements à l'intérieur du disque sont marqués en orange.
      ---
      cercle(point(0, 0, visible=faux), rayon=2, couleur="noir")
      segment(point(0.908, 1.782, visible=faux), point(-1.364, 1.463, visible=faux), couleur="bleu")
      segment(point(0.908, 1.782, visible=faux), point(-1.766, -0.939, visible=faux), couleur="bleu")
      segment(point(0.908, 1.782, visible=faux), point(0.45, -1.949, visible=faux), couleur="bleu")
      segment(point(0.908, 1.782, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
      segment(point(-1.364, 1.463, visible=faux), point(-1.766, -0.939, visible=faux), couleur="bleu")
      segment(point(-1.364, 1.463, visible=faux), point(0.45, -1.949, visible=faux), couleur="bleu")
      segment(point(-1.364, 1.463, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
      segment(point(-1.766, -0.939, visible=faux), point(0.45, -1.949, visible=faux), couleur="bleu")
      segment(point(-1.766, -0.939, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
      segment(point(0.45, -1.949, visible=faux), point(1.995, -0.14, visible=faux), couleur="bleu")
      A1 = point(0.908, 1.782, etiquette="aucune", couleur="noir")
      A2 = point(-1.364, 1.463, etiquette="aucune", couleur="noir")
      A3 = point(-1.766, -0.939, etiquette="aucune", couleur="noir")
      A4 = point(0.45, -1.949, etiquette="aucune", couleur="noir")
      A5 = point(1.995, -0.14, etiquette="aucune", couleur="noir")
      C1 = point(-0.676, 0.17, etiquette="aucune", couleur="orange")
      C2 = point(-0.031, 0.827, etiquette="aucune", couleur="orange")
      C3 = point(0.745, 0.457, etiquette="aucune", couleur="orange")
      C4 = point(0.637, -0.428, etiquette="aucune", couleur="orange")
      C5 = point(-0.257, -0.618, etiquette="aucune", couleur="orange")
      ```

   c. Les valeurs 1, 2, 4, 8, 16 doublent à chaque fois : on conjecture $R(n)=2^{n-1}$. Cette formule prévoit ~32~ régions pour ~6~ points. **Or on n'en trouve que ~31~** : ~6~ au bord et ~25~ à l'intérieur de l'hexagone. Sur la figure, les croisements sont marqués en orange.

      ```figure
      fenetre: -2.2 ; 2.2 ; -2.2 ; 2.2
      taille: grande
      description: Un cercle, 6 points sur ce cercle et les 15 cordes qui les relient. Les 15 croisements à l'intérieur du disque sont marqués en orange.
      ---
      cercle(point(0, 0, visible=faux), rayon=2, couleur="noir")
      segment(point(1.992, 0.174, visible=faux), point(1.089, 1.677, visible=faux), couleur="bleu")
      segment(point(1.992, 0.174, visible=faux), point(-1.286, 1.532, visible=faux), couleur="bleu")
      segment(point(1.992, 0.174, visible=faux), point(-2, 0, visible=faux), couleur="bleu")
      segment(point(1.992, 0.174, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
      segment(point(1.992, 0.174, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
      segment(point(1.089, 1.677, visible=faux), point(-1.286, 1.532, visible=faux), couleur="bleu")
      segment(point(1.089, 1.677, visible=faux), point(-2, 0, visible=faux), couleur="bleu")
      segment(point(1.089, 1.677, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
      segment(point(1.089, 1.677, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
      segment(point(-1.286, 1.532, visible=faux), point(-2, 0, visible=faux), couleur="bleu")
      segment(point(-1.286, 1.532, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
      segment(point(-1.286, 1.532, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
      segment(point(-2, 0, visible=faux), point(-0.749, -1.854, visible=faux), couleur="bleu")
      segment(point(-2, 0, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
      segment(point(-0.749, -1.854, visible=faux), point(0.97, -1.749, visible=faux), couleur="bleu")
      A1 = point(1.992, 0.174, etiquette="aucune", couleur="noir")
      A2 = point(1.089, 1.677, etiquette="aucune", couleur="noir")
      A3 = point(-1.286, 1.532, etiquette="aucune", couleur="noir")
      A4 = point(-2, 0, etiquette="aucune", couleur="noir")
      A5 = point(-0.749, -1.854, etiquette="aucune", couleur="noir")
      A6 = point(0.97, -1.749, etiquette="aucune", couleur="noir")
      C1 = point(-0.09, 1.037, etiquette="aucune", couleur="orange")
      C2 = point(0.606, 0.749, etiquette="aucune", couleur="orange")
      C3 = point(1.05, 0.564, etiquette="aucune", couleur="orange")
      C4 = point(0.268, 0.099, etiquette="aucune", couleur="orange")
      C5 = point(1.035, 0.133, etiquette="aucune", couleur="orange")
      C6 = point(1.011, -0.552, etiquette="aucune", couleur="orange")
      C7 = point(-1.049, 0.042, etiquette="aucune", couleur="orange")
      C8 = point(-0.284, 0.075, etiquette="aucune", couleur="orange")
      C9 = point(0.438, -0.976, etiquette="aucune", couleur="orange")
      C10 = point(0.092, -1.232, etiquette="aucune", couleur="orange")
      C11 = point(-1.119, 0.479, etiquette="aucune", couleur="orange")
      C12 = point(-0.713, 0.699, etiquette="aucune", couleur="orange")
      C13 = point(0.023, -0.371, etiquette="aucune", couleur="orange")
      C14 = point(-0.304, -0.999, etiquette="aucune", couleur="orange")
      C15 = point(-0.944, -0.622, etiquette="aucune", couleur="orange")
      ```

      Si l'on place les ~6~ points régulièrement, trois cordes passent par le centre, et on compte une région de moins : ce cas est exclu par l'énoncé.

2.
   a. Une corde est fixée par ses deux extrémités, sans ordre : c'est une combinaison de ~2~ points parmi ~n~. **Il y a $\dbinom{n}{2}$ cordes.**
   b. Quatre points du cercle forment un quadrilatère. Parmi les ~6~ cordes qui les relient, les ~4~ côtés ne se coupent pas à l'intérieur du disque, et les ~2~ diagonales se coupent en un point : il y a **exactement ~1~ croisement**.

      Réciproquement, un croisement est l'intersection de deux cordes, et de deux seulement d'après l'énoncé. Leurs ~4~ extrémités sont différentes, car deux cordes qui ont une extrémité commune ne se coupent pas ailleurs. À chaque croisement correspond donc un seul groupe de ~4~ points. **Il y a $\dbinom{n}{4}$ croisements.**

3.
   a. Les ~j~ points partagent la nouvelle corde en **~j+1~ morceaux**. Chaque morceau traverse une région déjà présente et la coupe en deux. Ces ~j+1~ régions sont différentes : les régions sont convexes, donc une droite ne peut pas entrer deux fois dans la même. **Le nombre de régions augmente donc de ~j+1~.**
   b. Au départ, il y a ~1~ région. Chaque corde ajoute ~1~ région, plus ~1~ par croisement avec une corde déjà tracée. Quand toutes les cordes sont tracées, on a donc ajouté ~1~ par corde, soit $\dbinom{n}{2}$ en tout. On a aussi ajouté ~1~ par croisement : chacun est compté une seule fois, au moment où l'on trace la seconde de ses deux cordes. Cela fait $\dbinom{n}{4}$ en tout. **On obtient :**

      $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

      Avec la convention, la formule est vraie aussi pour ~n=1~, ~n=2~ et ~n=3~ : s'il y a moins de ~4~ points, il n'y a aucun croisement ; s'il n'y a qu'un point, il n'y a aucune corde.
   c. On calcule :

      $$\begin{align*} R(6) &= 1+15+15=31 \\ R(7) &= 1+21+35=57 \\ R(8) &= 1+28+70=99 \end{align*}$$

      La conjecture prévoyait ~32~, ~64~ et ~128~. **Elle est fausse dès ~n=6~.**

4.
   a. Soit $n\geqslant2$. On a $\dbinom{n-1}{0}=1$. D'après la relation de Pascal, qui reste vraie avec la convention de la question 3) b) :

      $$\begin{align*} \dbinom{n}{2} &= \dbinom{n-1}{1}+\dbinom{n-1}{2} \\ \dbinom{n}{4} &= \dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

      On ajoute ces trois égalités : **on obtient la somme annoncée**.
   b. La somme de **toute** la ligne ~n-1~ du triangle de Pascal est $2^{n-1}$ : c'est le nombre de parties d'un ensemble à ~n-1~ éléments. Si $n\leqslant5$, alors $n-1\leqslant4$ : les cinq termes contiennent toute la ligne, et les termes en trop sont nuls. **Donc $R(n)=2^{n-1}$ pour ~n~ de ~2~ à ~5~.**

      Pour ~n=6~, la ligne ~5~ a six termes : 1, 5, 10, 10, 5, 1. **Il manque le dernier, $\dbinom{5}{5}=1$** : $R(6)=2^5-1=31$.
   c. On trouve $R(10)=1+45+210=256$, et $256=2^8$. La ligne ~9~ a dix termes, $\dbinom{9}{0}$, …, $\dbinom{9}{9}$, de somme $2^9$. Par symétrie, $\dbinom{9}{k}=\dbinom{9}{9-k}$ : les cinq premiers termes ont la même somme que les cinq derniers. **$R(10)$ est donc la moitié de $2^9$, c'est-à-dire $2^8$.** Une puissance de ~2~ revient, mais ce n'est pas celle de la conjecture, qui prévoyait $2^9=512$.

5.
   a. Pour $n\geqslant4$, on remplace les coefficients binomiaux par leurs expressions :

      $$R(n)=1+\dfrac{n(n-1)}{2}+\dfrac{n(n-1)(n-2)(n-3)}{24}$$

      Cette égalité est encore vraie pour ~n~ de ~1~ à ~3~, car le dernier produit est alors nul, comme $\dbinom{n}{4}$ ; et, pour ~n=1~, le premier aussi. On développe :

      $$\begin{align*} &n(n-1)(n-2)(n-3) \\ &= (n^2-n)(n^2-5n+6) \\ &= n^4-6n^3+11n^2-6n \end{align*}$$

      On met tout sur ~24~, avec $12n(n-1)=12n^2-12n$ :

      $$\begin{align*} R(n) &= \dfrac{24+12n^2-12n+n^4-6n^3+11n^2-6n}{24} \\ &= \dfrac{n^4-6n^3+23n^2-18n+24}{24} \end{align*}$$

   b. On met $n^4$ en facteur au numérateur, et on utilise $2^{n-1}=\dfrac{2^n}{2}$ :

      $$\dfrac{R(n)}{2^{n-1}}=\dfrac{1}{12}\times\dfrac{n^4}{2^n}\times\left(1-\dfrac{6}{n}+\dfrac{23}{n^2}-\dfrac{18}{n^3}+\dfrac{24}{n^4}\right)$$

      La parenthèse tend vers ~1~. On pose $x=n\ln(2)$, qui tend vers $+\infty$ avec ~n~. Alors $2^n=\mathrm{e}^x$ et $n^4=\dfrac{x^4}{(\ln(2))^4}$, donc :

      $$\dfrac{n^4}{2^n}=\dfrac{1}{(\ln(2))^4}\times\dfrac{x^4}{\mathrm{e}^x}$$

      Ce quotient tend vers ~0~. **Par produit, $\dfrac{R(n)}{2^{n-1}}$ tend vers ~0~** : la formule conjecturée devient immensément trop grande.

      **À retenir : cinq vérifications ne sont pas une preuve.** Une conjecture peut être vraie pour les premiers cas et fausse ensuite ; seule une démonstration permet de conclure.
