1.
   1. D'après l'énoncé, $p(M)=0{,}7,$ donc $p\left(\overline{M}\right)=1-0{,}7=0{,}3.$ Par définition d'une probabilité conditionnelle :

      $$\begin{array}{rcl}p_{\overline{M}}\left(\overline{G}\right)&=&\dfrac{p\left(\overline{M}\,\cap\,\overline{G}\right)}{p\left(\overline{M}\right)}\\
      \;\\
      &=&\dfrac{0{,}06}{0{,}3}=0{,}2.\end{array}$$
   2. L'énoncé donne $p(M)=0{,}7$ et $p_M(G)=0{,}6,$ et on vient de trouver $p_{\overline{M}}\left(\overline{G}\right)=0{,}2.$ Sur chaque nœud, la somme des probabilités des branches vaut $1,$ ce qui donne les autres valeurs.

      ```probtree
      M:0.7
        G:0.6
        \overline{G}:0.4
      \overline{M}:0.3
        G:0.8
        \overline{G}:0.2
      ```
   3. On cherche la probabilité de $\overline{M}\,\cap\,G$ :

      $$\begin{array}{rcl}p\left(\overline{M}\,\cap\,G\right)&=&p\left(\overline{M}\right)\times p_{\overline{M}}(G)\\
      &=&0{,}3\times0{,}8=0{,}24.\end{array}$$
   4. Les évènements $M$ et $\overline{M}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}p(G)&=&p(M\cap G)+p\left(\overline{M}\,\cap\,G\right)\\
      &=&0{,}7\times0{,}6+0{,}24\\
      &=&0{,}42+0{,}24=0{,}66.\end{array}$$
2. On cherche la probabilité qu'un client visite le musée, sachant qu'il visite la grotte :

   $$p_G(M)=\dfrac{p(M\cap G)}{p(G)}=\dfrac{0{,}42}{0{,}66}\approx0{,}636$$

   Cette probabilité est supérieure à $0{,}5$ : parmi les clients qui visitent la grotte, environ $64\,\%$ visitent aussi le musée. **L'affirmation est exacte.**
3.
   1. Un client peut ne faire aucune visite, visiter seulement la grotte, seulement le musée, ou les deux. La variable $T$ prend donc les valeurs $0,$ $5,$ $12$ et $12+5=17.$

      La probabilité de « seulement le musée » reste à calculer :

      $$p\left(M\,\cap\,\overline{G}\right)=0{,}7\times0{,}4=0{,}28$$

      Les trois autres sont déjà connues. On obtient le tableau suivant, présenté en colonnes.

      | Visites | $t$ | $p(T=t)$ |
      | :-: | :-: | :-: |
      | aucune | $0$ | $0{,}06$ |
      | grotte seule | $5$ | $0{,}24$ |
      | musée seul | $12$ | $0{,}28$ |
      | les deux | $17$ | $0{,}42$ |

      *Vérification :* $0{,}06+0{,}24+0{,}28+0{,}42=1.$
   2. On applique la définition de l'espérance. Le terme associé à $0$ est nul, donc :

      $$\begin{array}{rcl}E(T)&=&5\times0{,}24+12\times0{,}28\\
      &&{}+17\times0{,}42\\
      &=&1{,}2+3{,}36+7{,}14\\
      &=&11{,}7.\end{array}$$

      Un client dépense en moyenne $11{,}70$ euros pour ces visites.
   3. Pour $n$ clients par jour, le montant moyen des recettes est $11{,}7\,n$ euros. On veut $11{,}7\,n>700,$ c'est-à-dire :

      $$n>\dfrac{700}{11{,}7}\quad\text{avec}\quad\dfrac{700}{11{,}7}\approx59{,}8$$

      Il faut donc au moins $60$ clients par jour en moyenne pour atteindre cet objectif.
4. On note $x$ le nouveau prix, en euros, de la visite de la grotte. Un client dépense alors $x$ euros avec la probabilité $0{,}24,$ $12$ euros avec la probabilité $0{,}28$ et $12+x$ euros avec la probabilité $0{,}42.$ La nouvelle espérance est :

   $$\begin{array}{rcl}E&=&0{,}24\,x+0{,}28\times12\\
   &&{}+0{,}42\,(12+x)\\
   &=&0{,}66\,x+8{,}4\end{array}$$

   On résout l'équation $0{,}66\,x+8{,}4=15$ :

   $$x=\dfrac{15-8{,}4}{0{,}66}=\dfrac{6{,}6}{0{,}66}=10$$

   Il faut fixer le prix de la visite de la grotte à $10$ euros.
5. On note $X$ le nombre de clients, parmi les $100$ choisis, qui ont visité la grotte. Le choix est assimilé à un tirage avec remise : les $100$ épreuves sont identiques et indépendantes, et chacune a pour succès « le client a visité la grotte », de probabilité $0{,}66.$ Donc $X$ suit la loi binomiale de paramètres $n=100$ et $p=0{,}66.$

   Les trois quarts de $100$ clients font $75$ clients. On cherche donc :

   $$p(X\geqslant75)=1-p(X\leqslant74)$$

   À la calculatrice, $p(X\geqslant75)\approx0{,}034$ à $10^{-3}$ près.
