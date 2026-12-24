1.
   1. Le premier jour, l'étudiant a choisi un plat végétarien. La probabilité qu'il en choisisse un le lendemain est $0{,}9$, donc $p_2=0{,}9$.
   2. On représente les choix du 2e jour et du 3e jour. Comme $p_2=0{,}9$, on a $P\left(\overline{V_2}\right)=1-0{,}9=0{,}1$.

      ```probtree
      V_2:0.9
        V_3:0.9
        \overline{V_3}:0.1
      \overline{V_2}:0.1
        V_3:0.7
        \overline{V_3}:0.3
      ```

      Les évènements $V_2$ et $\overline{V_2}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}p_3&=&P(V_2\cap V_3)+P\left(\overline{V_2}\,\cap\,V_3\right)\\
      &=&0{,}9\times0{,}9+0{,}1\times0{,}7\\
      &=&0{,}81+0{,}07\\
      &=&0{,}88.\end{array}$$
   3. On cherche la probabilité de $\overline{V_2}$ sachant $V_3$ :

      $$P_{V_3}\left(\overline{V_2}\right)=\dfrac{P\left(\overline{V_2}\,\cap\,V_3\right)}{P(V_3)}=\dfrac{0{,}07}{0{,}88}$$

      Cette probabilité vaut environ $0{,}080$, à $10^{-3}$ près.
2. L'énoncé donne $P_{V_n}(V_{n+1})=0{,}9$ et $P_{\overline{V_n}}(V_{n+1})=0{,}7$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   V_n:p_n
     V_{n+1}:0.9
     \overline{V_{n+1}}:0.1
   \overline{V_n}:1-p_n
     V_{n+1}:0.7
     \overline{V_{n+1}}:0.3
   ```
3. Soit $n\geqslant1$ un entier. Les évènements $V_n$ et $\overline{V_n}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_{n+1}&=&P(V_n\cap V_{n+1})+P\left(\overline{V_n}\,\cap\,V_{n+1}\right)\\
   &=&p_n\times0{,}9+(1-p_n)\times0{,}7\\
   &=&0{,}9p_n+0{,}7-0{,}7p_n\\
   &=&0{,}2p_n+0{,}7.\end{array}$$
4.
   1. C'est le **programme 1**.

      *Explication :* la liste contient déjà $p_1$ avant la boucle, qui doit donc ajouter $n-1$ termes : c'est ce que fait `range(1,n)`. Le programme 2 ajoute un terme de trop. Le programme 3 ajoute $p+1$ au lieu de $p$.
   2. Pour $n=5$, le programme affiche les termes de $p_1$ à $p_5$. On connaît $p_1$, $p_2$ et $p_3$. La relation de la question 3 donne la suite :

      $$\begin{array}{rcl}p_4&=&0{,}2\times0{,}88+0{,}7=0{,}876\\
      p_5&=&0{,}2\times0{,}876+0{,}7=0{,}8752\end{array}$$

      Le résultat affiché est la liste `[1, 0.9, 0.88, 0.876, 0.8752]`, aux erreurs d'arrondi de l'ordinateur près.
5. On note $\mathcal{P}(n)$ la propriété : $p_n=0{,}125\times0{,}2^{n-1}+0{,}875$.
   - **Initialisation.** Pour $n=1$, $0{,}125\times0{,}2^0+0{,}875=0{,}125+0{,}875=1$. Or $p_1=1$, donc $\mathcal{P}(1)$ est vraie.
   - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie. D'après la question 3 :

     $$\begin{array}{rcl}p_{n+1}&=&0{,}2p_n+0{,}7\\
     &=&0{,}2\left(0{,}125\times0{,}2^{n-1}+0{,}875\right)+0{,}7\\
     &=&0{,}125\times0{,}2^n+0{,}175+0{,}7\\
     &=&0{,}125\times0{,}2^n+0{,}875\end{array}$$

     Comme $n=(n+1)-1$, $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier $n\geqslant1$, $p_n=0{,}125\times0{,}2^{n-1}+0{,}875$.
6. Comme $-1<0{,}2<1$, on a $\lim\limits_{n\to+\infty}0{,}2^{n-1}=0$. Par produit puis par somme :

   $$\lim\limits_{n\to+\infty}p_n=0{,}875.$$
