On compare d'abord les fortunes en moyenne, puis les satisfactions. Comme la fonction ~u~ est concave, le risque diminue la satisfaction moyenne : le marchand accepte de payer pour l'éviter.

1.
   a. Si le navire arrive, la fortune finale est ~36+64=100~. Sinon, elle est ~36~. La loi de ~X~ est :

      | Fortune finale | $36$ | $100$ |
      | --- | --- | --- |
      | Probabilité | $0.05$ | $0.95$ |

      Donc $E(X)=36\times0.05+100\times0.95=1.8+95$, soit **$E(X)=96.8$**. Sur un grand nombre de voyages, le marchand finirait en moyenne avec ~96.8~ milliers de roubles.

   b. Sans naufrage, il aurait ~100~. Il perd donc en moyenne ~100-96.8=3.2~, ce qui est aussi ~64*0.05~. **La perte moyenne est ~3.2~ ; le contrat coûte ~3.6~, donc ~0.4~ de plus.**
   c. Le marchand paie ~3.6~. Que le navire arrive ou non, il retrouve la valeur de sa cargaison. **Sa fortune finale est certaine : ~100-3.6=96.4~.** Elle est inférieure à ~96.8~. **En moyenne, il n'a pas intérêt à s'assurer** : le contrat lui coûte ~0.4~ millier de roubles. Il faut une autre raison pour l'accepter.

2.
   a. Pour ~x>0~, $u'(x)=\dfrac{1}{2\sqrt{x}}>0$ : **~u~ est strictement croissante**. On dérive $\dfrac{1}{2}\times\dfrac{1}{\sqrt{x}}$ avec la dérivée d'un inverse :

      $$\begin{align*} u''(x) &= \dfrac{1}{2}\times\dfrac{-\frac{1}{2\sqrt{x}}}{\left(\sqrt{x}\right)^2} \\ &= -\dfrac{1}{4x\sqrt{x}} \end{align*}$$

      Pour ~x>0~, ce nombre est strictement négatif : **~u~ est concave sur $]0\,;+\infty[$**.

   b. En possédant ~36~, on passe à ~100~ : la satisfaction augmente de $\sqrt{100}-\sqrt{36}=10-6$, soit **~4~**. En possédant ~100~, on passe à ~164~ : elle augmente de **$\sqrt{164}-10\approx2.81$**. **Le même gain apporte moins de satisfaction à celui qui est déjà plus riche.**
   c. Le coefficient directeur est $\dfrac{10-6}{100-36}=\dfrac{4}{64}=\dfrac{1}{16}$. L'ordonnée à l'origine est $6-\dfrac{36}{16}=\dfrac{15}{4}$. Une équation de $(AB)$ est **$y=\dfrac{x}{16}+\dfrac{15}{4}$**.
   d. La satisfaction finale ~S~ vaut ~6~ avec la probabilité ~0.05~ et ~10~ avec la probabilité ~0.95~. Donc $E(S)=6\times0.05+10\times0.95=0.3+9.5$, soit **$E(S)=9.8$**.

      Le point ~K~ a pour coordonnées $(96.8\,;9.8)$. Or :

      $$\dfrac{96.8}{16}+\dfrac{15}{4}=6.05+3.75=9.8$$

      Donc ~K~ est sur la droite $(AB)$. Comme ~36<=96.8<=100~, **~K~ est sur le segment $[AB]$**.

   e. La courbe d'une fonction concave est au-dessus de ses cordes. Au point d'abscisse ~96.8~, la courbe est donc au-dessus du point ~K~ de la corde $[AB]$ : ~u(96.8)>=9.8~, c'est-à-dire **$u(E(X))\geqslant E(S)$**.

      Une fortune certaine de ~96.8~ donne au moins autant de satisfaction que la fortune ~X~, qui vaut ~96.8~ en moyenne mais dépend du naufrage. **À fortune moyenne égale, le marchand préfère la certitude au risque.**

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

3.
   a. S'il s'assure au prix ~z~, sa fortune finale est certaine et vaut ~100-z~. **Sa satisfaction est $\sqrt{100-z}$.** Il accepte si $\sqrt{100-z}\geqslant9.8$. Les deux membres sont positifs et la fonction carré est croissante sur $[0\,;+\infty[$. Cela équivaut donc à ~100-z>=9.8^2~, avec ~9.8^2=96.04~. On obtient ~z<=3.96~. **Le prix maximal est ~3.96~ milliers de roubles.**
   b. Comme ~3.6<=3.96~, **il accepte le contrat**. Il paie plus que sa perte moyenne, mais il gagne en satisfaction : $\sqrt{96.4}\approx9.82$ au lieu de ~9.8~.
   c. L'assureur reçoit ~z~ et verse en moyenne ~3.2~. Il gagne en moyenne si ~z>3.2~. Le marchand accepte si ~z<=3.96~. **Tous les prix ~z~ tels que ~3.2<z<=3.96~ conviennent.** L'assureur gagne alors de l'argent en moyenne, et le marchand n'y perd pas en satisfaction.

4.
   a. La satisfaction vaut ~6~ avec la probabilité ~p~ et ~10~ avec la probabilité ~1-p~. Donc $E(S)=6p+10(1-p)$, soit **$E(S)=10-4p$**.
   b. Comme à la question 3) a), le marchand accepte le prix ~z~ si $\sqrt{100-z}\geqslant10-4p$. Comme ~10-4p~ est positif, cela équivaut à $100-z\geqslant(10-4p)^2$. Le prix maximal est donc :

      $$\begin{align*} m(p) &= 100-(10-4p)^2 \\ &= 100-\left(100-80p+16p^2\right) \end{align*}$$

      Donc **~m(p)=80p-16p^2~**. Pour ~p=0.05~, on retrouve ~4-0.04=3.96~.

   c. La perte moyenne est ~64p~. La marge est ~80p-16p^2-64p=16p-16p^2~, c'est-à-dire **~16p(1-p)~**. Elle est positive sur $[0\,;1]$. **Elle est nulle seulement pour ~p=0~ et ~p=1~** : l'arrivée ou le naufrage est alors certain. Sans incertitude, le marchand n'est pas prêt à payer plus que sa perte.
   d. La marge ~16p-16p^2~ est un trinôme du second degré en ~p~, de coefficient dominant négatif. Ses racines sont ~0~ et ~1~, donc son maximum est atteint au milieu : **pour $p=\dfrac{1}{2}$**. **Elle vaut alors $16\times\dfrac{1}{2}\times\dfrac{1}{2}=4$.** C'est quand l'issue est la plus incertaine que le marchand accepte de payer le plus au-delà de sa perte moyenne.

5.
   a. Sa fortune finale est ~225+64=289~ si le navire arrive, ~225~ sinon. Or $\sqrt{289}=17$ et $\sqrt{225}=15$. Sa satisfaction moyenne est donc ~17*0.95+15*0.05=16.15+0.75~, soit **~16.9~**.

      Assuré au prix ~z~, il aurait la satisfaction $\sqrt{289-z}$. Il accepte si $289-z\geqslant16.9^2$, avec ~16.9^2=285.61~. **Le prix maximal est ~289-285.61=3.39~.** Comme ~3.6>3.39~, **il ne s'assure pas**. Plus riche, il supporte mieux le risque.

   b. Il reçoit ~3.6~ dans tous les cas. Si le navire arrive, sa fortune finale est **~225+3.6=228.6~**. Si le navire se perd, il verse ~64~ : elle est **~228.6-64=164.6~**.
   c. Sa satisfaction moyenne est :

      $$0.95\times\sqrt{228.6}+0.05\times\sqrt{164.6}\approx15.005$$

      Sans ce contrat, sa satisfaction est $\sqrt{225}=15$. **Il a donc intérêt, de peu, à proposer le contrat.** Le premier marchand a intérêt à l'accepter, d'après la question 3) b).

      **Les deux marchands y gagnent en satisfaction : c'est la raison d'être de l'assurance.** Le risque passe à celui qui le supporte le mieux.

6.
   a. Chaque navire transporte une cargaison de valeur ~32~. La fortune finale est ~100~ si les deux arrivent, ~68~ si un seul arrive, ~36~ si les deux se perdent. Les naufrages sont indépendants, donc on multiplie les probabilités :

      - deux arrivées : ~0.95^2=0.9025~ ;
      - une seule arrivée, l'un ou l'autre navire : ~2*0.95*0.05=0.095~ ;
      - deux naufrages : ~0.05^2=0.0025~.

      | Fortune finale | $36$ | $68$ | $100$ |
      | --- | --- | --- | --- |
      | Probabilité | $0.0025$ | $0.095$ | $0.9025$ |

      On a ~36*0.0025=0.09~, ~68*0.095=6.46~ et ~100*0.9025=90.25~. Donc :

      $$E(Y)=0.09+6.46+90.25=96.8$$

      **On a bien $E(Y)=E(X)$** : en moyenne, partager la cargaison ne change rien.

   b. La nouvelle satisfaction moyenne est :

      $$6\times0.0025+\sqrt{68}\times0.095+10\times0.9025\approx9.823$$

      **Elle est supérieure à ~9.8~.** La fortune moyenne est la même, mais perdre toute la cargaison devient très rare : ~0.25~ % au lieu de ~5~ %. Partager la cargaison réduit le risque sans rien coûter.

   c. Le prix maximal est ~100~ moins le carré de la satisfaction moyenne. Avec la valeur non arrondie, on trouve environ **~3.50~**. Comme ~3.6>3.50~, **il ne s'assure plus au prix de ~3.6~**.

      Conseil au marchand : partager sa cargaison entre plusieurs navires. C'est le proverbe : **« Ne pas mettre tous ses œufs dans le même panier. »**
