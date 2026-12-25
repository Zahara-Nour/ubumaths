On compare d'abord les fortunes en moyenne, puis les satisfactions. Comme la fonction ~u~ est concave, le risque diminue la satisfaction moyenne : le marchand accepte de payer pour l'éviter.

1. La fortune finale ~X~ vaut ~36+64=100~ avec la probabilité ~0.95~ et ~36~ avec la probabilité ~0.05~. Donc $E(X)=100\times0.95+36\times0.05=95+1.8$, soit **$E(X)=96.8$**.

   S'il s'assure, le marchand paie ~3.6~ et retrouve dans tous les cas la valeur de sa cargaison. Sa fortune finale est certaine : ~100-3.6=96.4~. Elle est inférieure à ~96.8~. **En moyenne, il n'a pas intérêt à accepter le contrat** : il y perd ~0.4~ millier de roubles.

2. Pour ~x>0~, $u'(x)=\dfrac{1}{2\sqrt{x}}$. On dérive encore, avec la dérivée d'un inverse :

   $$\begin{align*} u''(x) &= \dfrac{1}{2}\times\dfrac{-\frac{1}{2\sqrt{x}}}{\left(\sqrt{x}\right)^2} \\ &= -\dfrac{1}{4x\sqrt{x}} \end{align*}$$

   Pour ~x>0~, ce nombre est strictement négatif : **~u~ est concave sur $]0\,;+\infty[$**.

   La satisfaction finale ~S~ vaut ~10~ avec la probabilité ~0.95~ et ~6~ avec la probabilité ~0.05~. Donc $E(S)=9.5+0.3=9.8$, et ~K~ a pour coordonnées $(96.8\,;9.8)$.

   La droite $(AB)$ a pour coefficient directeur $\dfrac{10-6}{100-36}=\dfrac{1}{16}$ et pour équation $y=\dfrac{x}{16}+\dfrac{15}{4}$. Or $\dfrac{96.8}{16}+\dfrac{15}{4}=6.05+3.75=9.8$ et ~36<=96.8<=100~. **Donc ~K~ est sur le segment $[AB]$.**

   Les points ~A~ et ~B~ sont sur la courbe de ~u~, et la courbe d'une fonction concave est au-dessus de ses cordes. Au point d'abscisse ~96.8~, la courbe est donc au-dessus de ~K~ : **$u(E(X))\geqslant E(S)$**.

   Une fortune certaine de ~96.8~ donne au moins autant de satisfaction que la fortune ~X~, égale à ~96.8~ en moyenne mais incertaine. **À fortune moyenne égale, le marchand préfère la certitude au risque.**

   ```courbe
   x: 0 ; 120
   y: 0 ; 12
   grille: 20 ; 2
   u(x) = sqrt(x) sur ]0 ; 120]   bleu
   w(x) = x/16+15/4 sur [36 ; 100]   orange
   points: A(36 ; 6), B(100 ; 10), K(96.8 ; 9.8)
   taille: grande
   description: La courbe de la fonction racine carrée, en bleu, est au-dessus de la corde qui joint A(36 ; 6) à B(100 ; 10), en orange. Le point K(96.8 ; 9.8) est sur la corde, tout près de B et presque sur la courbe.
   ```

   Sur la figure, ~K~ paraît presque sur la courbe : l'écart est faible, car le naufrage est peu probable. La calculatrice le confirme : $u(96.8)\approx9.84$.

3. Assuré au prix ~z~, le marchand a la fortune certaine ~100-z~ et la satisfaction $\sqrt{100-z}$. Il accepte si $\sqrt{100-z}\geqslant9.8$. Les deux membres sont positifs, donc cela équivaut à ~100-z>=9.8^2~, c'est-à-dire ~100-z>=96.04~. On obtient ~z<=3.96~ : **le prix maximal est ~3.96~ milliers de roubles**.

   L'assureur verse ~64~ avec la probabilité ~0.05~, soit ~3.2~ en moyenne. Il gagne de l'argent en moyenne si ~z>3.2~. **Tous les prix ~z~ tels que ~3.2<z<=3.96~ conviennent.**

   **Le prix de ~3.6~ en fait partie** : l'assureur gagne ~0.4~ en moyenne, et le marchand accepte, car sa satisfaction passe de ~9.8~ à $\sqrt{96.4}\approx9.82$.

4.
   a. Sa fortune finale est ~225+64=289~ si le navire arrive, ~225~ sinon. Or $\sqrt{289}=17$ et $\sqrt{225}=15$. Sa satisfaction moyenne est donc ~17*0.95+15*0.05=16.9~.

      Il accepte le prix ~z~ si $\sqrt{289-z}\geqslant16.9$, donc si ~289-z>=285.61~. **Le prix maximal est ~3.39~.** Comme ~3.6>3.39~, **il ne s'assure pas**. Plus riche, il supporte mieux le risque.

   b. Il reçoit ~3.6~ dans tous les cas et verse ~64~ si le navire se perd. Sa fortune finale est ~228.6~ avec la probabilité ~0.95~ et ~164.6~ avec la probabilité ~0.05~. Sa satisfaction moyenne est :

      $$0.95\times\sqrt{228.6}+0.05\times\sqrt{164.6}\approx15.005$$

      Sans ce contrat, elle est $\sqrt{225}=15$. **Il a donc intérêt, de peu, à proposer le contrat.** Le premier marchand a intérêt à l'accepter, d'après la question 3).

      **Les deux marchands y gagnent en satisfaction : c'est la raison d'être de l'assurance.** Le risque passe à celui qui le supporte le mieux.

5. Chaque navire transporte une cargaison de valeur ~32~. Les naufrages sont indépendants : on multiplie les probabilités. Une seule arrivée est possible de deux façons, d'où ~2*0.95*0.05=0.095~.

   | Fortune finale | $36$ | $68$ | $100$ |
   | --- | --- | --- | --- |
   | Probabilité | $0.0025$ | $0.095$ | $0.9025$ |

   La fortune moyenne est ~36*0.0025+68*0.095+100*0.9025~, soit **~96.8~ : elle ne change pas**. La satisfaction moyenne est :

   $$6\times0.0025+\sqrt{68}\times0.095+10\times0.9025\approx9.823$$

   **Elle augmente : ~9.823~ au lieu de ~9.8~.** Perdre toute la cargaison devient très rare, ~0.25~ % au lieu de ~5~ %. Partager la cargaison réduit le risque sans rien coûter.

   Le nouveau prix maximal est ~100~ moins le carré de la satisfaction moyenne, soit environ ~3.50~. Comme ~3.6>3.50~, **il ne s'assure plus au prix de ~3.6~**.

   En conclusion, il y a deux façons de réduire le risque : le transmettre à quelqu'un de plus riche, ou le partager. C'est le proverbe : **« Ne pas mettre tous ses œufs dans le même panier. »**
