Les premiers cas suggèrent une formule fausse. Pour trouver la vraie, on compte les cordes et leurs croisements.

1. On compte sur les figures : **$R(2)=2$, $R(3)=4$, $R(4)=8$ et $R(5)=16$**.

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

   Les valeurs 1, 2, 4, 8, 16 doublent à chaque fois : on conjecture $R(n)=2^{n-1}$. Cette formule prévoit ~32~ régions pour ~6~ points. **Or on n'en trouve que ~31~** : ~6~ au bord et ~25~ à l'intérieur de l'hexagone. Sur la figure, les croisements sont marqués en orange.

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

   **La conjecture est fausse.** Si l'on place les ~6~ points régulièrement, trois cordes passent par le centre, et on compte même une région de moins : ce cas est exclu par l'énoncé.

2. **Nombre de cordes.** Une corde est fixée par ses deux extrémités, sans ordre : c'est une combinaison de ~2~ points parmi ~n~. Il y a $\dbinom{n}{2}$ cordes, et aucune si ~n=1~.

   **Nombre de croisements à l'intérieur du disque.** Quatre points du cercle forment un quadrilatère : ses côtés ne se coupent pas à l'intérieur du disque, et ses deux diagonales se coupent en un point. Ils donnent donc exactement un croisement. Réciproquement, un croisement est l'intersection de deux cordes, et de deux seulement d'après l'énoncé. Leurs ~4~ extrémités sont différentes, car deux cordes qui ont une extrémité commune ne se coupent pas ailleurs. Il y a donc autant de croisements que de groupes de ~4~ points : $\dbinom{n}{4}$, et aucun s'il y a moins de ~4~ points.

   **Nombre de régions.** On part du disque sans corde : ~1~ région. On trace les cordes une à une. Supposons qu'une nouvelle corde coupe ~j~ cordes déjà tracées, en ~j~ points distincts. Ces points la partagent en ~j+1~ morceaux, et chaque morceau coupe en deux une région déjà présente. Ces ~j+1~ régions sont différentes : les régions sont convexes, donc une droite ne peut pas entrer deux fois dans la même. Le nombre de régions augmente de ~j+1~.

   Chaque corde ajoute donc ~1~ région, plus ~1~ par croisement avec une corde déjà tracée. Chaque croisement est compté une seule fois, au moment où l'on trace la seconde de ses deux cordes. **À la fin :**

   $$R(n)=1+\dbinom{n}{2}+\dbinom{n}{4}$$

   En particulier, $R(6)=1+15+15=31$.

3.
   a. Soit $n\geqslant2$. On a $\dbinom{n-1}{0}=1$. D'après la relation de Pascal, qui reste vraie avec la convention :

      $$\begin{align*} \dbinom{n}{2} &= \dbinom{n-1}{1}+\dbinom{n-1}{2} \\ \dbinom{n}{4} &= \dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

      En ajoutant, on trouve que $R(n)$ est la somme :

      $$\begin{align*} &\dbinom{n-1}{0}+\dbinom{n-1}{1}+\dbinom{n-1}{2} \\ &+\dbinom{n-1}{3}+\dbinom{n-1}{4} \end{align*}$$

      La somme de **toute** la ligne ~n-1~ est $2^{n-1}$, le nombre de parties d'un ensemble à ~n-1~ éléments. Si $n\leqslant5$, alors $n-1\leqslant4$ : les cinq termes contiennent toute la ligne, et les termes en trop sont nuls. **La conjecture est donc vraie jusqu'à ~n=5~** (pour ~n=1~, $R(1)=1=2^0$).

      Pour ~n=6~, la ligne ~5~ a six termes. **Il manque le dernier, $\dbinom{5}{5}=1$** : $R(6)=2^5-1=31$.
   b. On trouve $R(10)=1+45+210=256$, et $256=2^8$. La ligne ~9~ a dix termes, de somme $2^9$. Par symétrie, $\dbinom{9}{k}=\dbinom{9}{9-k}$ : les cinq premiers termes ont la même somme que les cinq derniers. **$R(10)$ est donc la moitié de $2^9$, c'est-à-dire $2^8$.** Une puissance de ~2~ revient, mais la conjecture prévoyait $2^9=512$.

      **À retenir : cinq vérifications ne sont pas une preuve.** Une conjecture peut être vraie pour les premiers cas et fausse ensuite ; seule une démonstration permet de conclure.
