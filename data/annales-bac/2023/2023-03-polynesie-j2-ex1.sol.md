**Partie A**

1. Si l'athlète franchit la haie un jour, il la franchit le lendemain avec la probabilité $0{,}9$. S'il ne la franchit pas, il ne la franchit pas non plus le lendemain avec la probabilité $0{,}7.$ Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   R_n:p_n
     R_{n+1}:0.9
     \overline{R_{n+1}}:0.1
   \overline{R_n}:1-p_n
     R_{n+1}:0.3
     \overline{R_{n+1}}:0.7
   ```
2. Soit $n$ un entier naturel. Les évènements $R_n$ et $\overline{R_n}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_{n+1}&=&P(R_n\cap R_{n+1})+P\left(\overline{R_n}\,\cap\,R_{n+1}\right)\\
   &=&p_n\times0{,}9+(1-p_n)\times0{,}3\\
   &=&0{,}9\,p_n+0{,}3-0{,}3\,p_n\\
   &=&0{,}6\,p_n+0{,}3.\end{array}$$
3.
   1. Soit $n$ un entier naturel. On exprime $u_{n+1}$ en fonction de $u_n$ :

      $$\begin{array}{rcl}u_{n+1}&=&p_{n+1}-0{,}75\\
      &=&0{,}6\,p_n+0{,}3-0{,}75\\
      &=&0{,}6\,p_n-0{,}45\\
      &=&0{,}6\,(p_n-0{,}75)\\
      &=&0{,}6\,u_n\end{array}$$

      La suite $(u_n)$ est donc géométrique de raison $0{,}6$. Son premier terme est $u_0=p_0-0{,}75=0{,}6-0{,}75=-0{,}15$.
   2. Pour tout entier naturel $n$, on a donc $u_n=u_0\times0{,}6^n=-0{,}15\times0{,}6^n$. Or $p_n=u_n+0{,}75$, donc :

      $$p_n=0{,}75-0{,}15\times0{,}6^n.$$
   3. Comme $-1<0{,}6<1$, $\lim\limits_{n\to+\infty}0{,}6^n=0$. Par produit et somme, la suite $(p_n)$ converge et sa limite est :

      $$\ell=0{,}75.$$
   4. Après un grand nombre de séances, la probabilité que l'athlète franchisse la haie lors d'une séance est proche de $0{,}75$ : il la franchit alors dans environ 75 % des cas.

**Partie B**

1. L'athlète rencontre 10 haies. Chacune est franchie avec la probabilité $0{,}75$, indépendamment des autres : c'est la répétition de 10 épreuves de Bernoulli identiques et indépendantes. La variable aléatoire $X$ compte les succès, donc elle suit la loi binomiale de paramètres $n=10$ et $p=0{,}75$.
2. Lorsque $X=10$, l'athlète franchit les 10 haies :

   $$P(X=10)=0{,}75^{10}\approx0{,}056.$$
3. « $X\geqslant9$ » signifie que $X$ vaut $9$ ou $10$. À la calculatrice :

   $$P(X\geqslant9)=1-P(X\leqslant8)\approx0{,}244.$$
