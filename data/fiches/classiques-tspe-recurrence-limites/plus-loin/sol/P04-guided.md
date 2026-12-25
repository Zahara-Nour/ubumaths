On sait mettre les entiers relatifs et les fractions en liste. Pour les réels de $[0\,;1]$, on fabrique, à partir de n'importe quelle liste, un réel qu'elle a oublié.

1.
   a. Les entiers strictement positifs occupent les rangs pairs : ~1~ a le numéro ~2~, ~2~ a le numéro ~4~, ~3~ a le numéro ~6~. L'entier ~100~ a donc le numéro **~200~**. Son opposé vient juste après : ~-100~ a le numéro **~201~**.

   b. Pour ~k>=1~, **~x_{2k}=k~**. Pour ~k>=0~, **~x_{2k+1}=-k~**.

      Soit ~m~ un entier relatif. Si ~m>0~, il a le numéro ~2m~. Si $m\leqslant0$, on pose ~k=-m~, avec ~k>=0~ : il a le numéro ~2k+1~. Chaque entier relatif apparaît donc dans la suite : on a bien **numéroté l'ensemble des entiers relatifs**.

2.
   a. Après la somme ~4~ vient la somme ~5~, avec les numérateurs de ~1~ à ~4~ :

      $$\dfrac{1}{4},\ \dfrac{2}{3},\ \dfrac{3}{2},\ \dfrac{4}{1}$$

   b. Si ~p+q=s~, alors ~q=s-p~. La condition ~q>=1~ équivaut à $p\leqslant s-1$. Le numérateur ~p~ prend donc toutes les valeurs entières de ~1~ à ~s-1~, et chacune donne une seule fraction : il y a **~s-1~ fractions** de somme ~s~.

   c. Avant les fractions de somme ~s~, la liste contient celles de somme ~2~, ~3~, …, ~s-1~. D'après la question 2) b), leur nombre est :

      $$1+2+\ldots+(s-2)=\dfrac{(s-2)(s-1)}{2}$$

      Cette formule est encore juste pour ~s=2~ : il n'y a alors aucune fraction avant. Parmi les fractions de somme ~s~, rangées par numérateur croissant, $\dfrac{p}{q}$ est la ~p~-ième. Son numéro est donc :

      $$\dfrac{(s-1)(s-2)}{2}+p$$

   d. Pour $\dfrac{3}{4}$, ~s=7~ et ~p=3~ :

      $$\dfrac{6\times5}{2}+3=18$$

      La fraction $\dfrac{3}{4}$ a le numéro **~18~**.

      Pour ~s=11~, il y a $\dfrac{10\times9}{2}=45$ fractions avant celles de somme ~11~, et il y a ~10~ fractions de somme ~11~ : elles ont les numéros de ~46~ à ~55~. La 50e est celle de numérateur ~p=50-45=5~, et son dénominateur est ~11-5=6~. C'est **$\dfrac{5}{6}$**.

   e. Un nombre rationnel strictement positif s'écrit $\dfrac{p}{q}$ avec ~p~ et ~q~ entiers supérieurs ou égaux à ~1~. Cette fraction a un numéro, donné par la question 2) c). Chaque rationnel strictement positif apparaît donc dans la liste : **ils se numérotent**. Certains apparaissent plusieurs fois, comme $\dfrac{1}{1}$ et $\dfrac{2}{2}$, mais la définition le permet.

3.
   a. **Première étape.** Le premier tiers de $[0\,;1]$ est $\left[0\,;\dfrac{1}{3}\right]$. Il ne contient pas ~0.5~, donc on le garde :

      $$I_1=\left[0\,;\dfrac{1}{3}\right]$$

      **Deuxième étape.** Le premier tiers de ~I_1~ est $\left[0\,;\dfrac{1}{9}\right]$. Comme $\dfrac{1}{9}<0.2$, il ne contient pas ~0.2~, donc on le garde :

      $$I_2=\left[0\,;\dfrac{1}{9}\right]$$

      **Troisième étape.** Le premier tiers de ~I_2~ est $\left[0\,;\dfrac{1}{27}\right]$. Il contient ~0~, donc on garde le dernier tiers :

      $$I_3=\left[\dfrac{2}{27}\,;\dfrac{1}{9}\right]$$

      ```figure
      fenetre: -0.8 ; 9.9 ; -0.7 ; 5
      description: Trois segments l'un sous l'autre. Sur le premier, de 0 à 1, le premier tiers est en couleur et x₁ est au milieu. Sur le deuxième, de 0 à un tiers, le premier tiers est en couleur et x₂ est à droite de ce tiers. Sur le troisième, de 0 à un neuvième, le dernier tiers est en couleur et x₃ est à l'extrémité gauche.
      ---
      A0 = point(0, 4, visible=faux)
      B0 = point(9, 4, visible=faux)
      A1 = point(3, 4, visible=faux)
      segment(A0, B0, couleur="gris")
      segment(A0, A1, couleur="bleu", epaisseur=4)
      X1 = point(4.5, 4, couleur="orange", etiquette="aucune")
      texte(4.5, 4.55, "x₁", couleur="orange")
      texte(1.5, 4.55, "I₁", couleur="bleu")
      C0 = point(0, 2, visible=faux)
      D0 = point(3, 2, visible=faux)
      C1 = point(1, 2, visible=faux)
      segment(C0, D0, couleur="gris")
      segment(C0, C1, couleur="bleu", epaisseur=4)
      X2 = point(1.8, 2, couleur="orange", etiquette="aucune")
      texte(1.8, 2.55, "x₂", couleur="orange")
      texte(0.5, 2.55, "I₂", couleur="bleu")
      E0 = point(0, 0, visible=faux)
      F0 = point(1, 0, visible=faux)
      E1 = point(0.6667, 0, visible=faux)
      segment(E0, F0, couleur="gris")
      segment(E1, F0, couleur="bleu", epaisseur=4)
      X3 = point(0, 0, couleur="orange", etiquette="aucune")
      texte(0, 0.55, "x₃", couleur="orange")
      texte(0.9, 0.55, "I₃", couleur="bleu")
      texte(6, 3.4, "étape 1 : de 0 à 1", couleur="noir")
      texte(5.6, 2, "étape 2 : de 0 à 1/3", couleur="noir")
      texte(4, 0, "étape 3 : de 0 à 1/9", couleur="noir")
      ```

   b. Entre le premier et le dernier des trois intervalles se trouve celui du milieu, dont la longueur n'est pas nulle. Tous les nombres du premier sont donc strictement inférieurs à tous ceux du dernier : **aucun nombre n'appartient aux deux**.

      Si le premier intervalle ne contient pas ~x_{n+1}~, on le garde, et ~x_{n+1}~ n'est pas dans ~I_{n+1}~. Si le premier intervalle contient ~x_{n+1}~, alors le dernier ne le contient pas ; c'est le dernier qu'on garde. Dans les deux cas, **~x_{n+1}~ n'appartient pas à ~I_{n+1}~**.

   c. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « ~I_n~ a pour longueur $\dfrac{1}{3^n}$ ».

      **Initialisation.** L'intervalle $I_0=[0\,;1]$ a pour longueur ~1~, et $\dfrac{1}{3^0}=1$ : ~P(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie. L'intervalle ~I_{n+1}~ est l'un des trois morceaux égaux de ~I_n~. Sa longueur est :

      $$\dfrac{1}{3}\times\dfrac{1}{3^n}=\dfrac{1}{3^{n+1}}$$

      ~P(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : pour tout entier naturel ~n~, **~I_n~ a pour longueur $\dfrac{1}{3^n}$**.

4.
   a. L'intervalle ~I_{n+1}~ est contenu dans ~I_n~. Son extrémité gauche n'est donc pas à gauche de ~a_n~, et son extrémité droite n'est pas à droite de ~b_n~ :

      $$a_n\leqslant a_{n+1}$$

      $$b_{n+1}\leqslant b_n$$

      La suite ~(a_n)~ est **croissante** et la suite ~(b_n)~ est **décroissante**. D'après la question 3) c), $b_n-a_n=\dfrac{1}{3^n}>0$, donc $a_n\leqslant b_n$. Enfin, ~(b_n)~ est décroissante et ~b_0=1~, donc $b_n\leqslant1$.

      La suite ~(a_n)~ est croissante et majorée par ~1~ : **elle converge**.

   b. Soit ~m>=n~. Comme ~(a_n)~ est croissante, $a_n\leqslant a_m$. D'après la question 4) a), $a_m\leqslant b_m$ et, comme ~(b_n)~ est décroissante, $b_m\leqslant b_n$. Donc :

      $$a_n\leqslant a_m\leqslant b_n$$

      On fait tendre ~m~ vers $+\infty$ : ~a_m~ tend vers $\ell$, tandis que ~a_n~ et ~b_n~ ne changent pas. En passant à la limite dans ces inégalités larges :

      $$a_n\leqslant\ell\leqslant b_n$$

      **Le nombre $\ell$ appartient à ~I_n~.**

   c. Soit ~n>=1~. D'après la question 3) b), appliquée au rang ~n-1~, ~x_n~ n'appartient pas à ~I_n~. Or $\ell$ appartient à ~I_n~. Donc $\ell$ est différent de ~x_n~, et cela pour tout entier ~n>=1~.

      Le nombre $\ell$ appartient à $I_0=[0\,;1]$ : c'est un réel de $[0\,;1]$ qui n'est pas dans la suite ~(x_n)~. C'est une contradiction, car on a supposé que cette suite les contient tous. **Les réels de $[0\,;1]$ ne se numérotent pas.** On ne peut donc pas non plus numéroter tous les réels : en ne gardant dans la liste que ceux de $[0\,;1]$, on numéroterait $[0\,;1]$.

5.
   a. On parcourt la liste de la question 2) et on ne garde que les fractions inférieures ou égales à ~1~. Il en reste une infinité, dans le même ordre. On place ensuite ~0~ en tête :

      $$0,\ \dfrac{1}{1},\ \dfrac{1}{2},\ \dfrac{1}{3},\ \dfrac{2}{2},\ \dfrac{1}{4},\ \dfrac{2}{3},\ \ldots$$

      Tout rationnel de $[0\,;1]$ est soit ~0~, soit une fraction gardée : il apparaît dans cette nouvelle liste. **Les rationnels de $[0\,;1]$ se numérotent.**

   b. On note ~(z_n)~ la suite obtenue à la question 5) a), définie pour ~n>=1~. On alterne ses termes avec ceux de ~(y_n)~ :

      $$z_1,\ y_1,\ z_2,\ y_2,\ z_3,\ y_3,\ \ldots$$

      Le terme de rang ~2n-1~ est ~z_n~ et celui de rang ~2n~ est ~y_n~. Tout réel de $[0\,;1]$ est rationnel ou irrationnel, donc il apparaît dans cette liste : on aurait numéroté les réels de $[0\,;1]$. C'est impossible d'après la question 4) c).

      **Les irrationnels de $[0\,;1]$ ne se numérotent pas.** Les rationnels tiennent dans une liste, les irrationnels non : en ce sens, il y a « beaucoup plus » d'irrationnels que de rationnels.
