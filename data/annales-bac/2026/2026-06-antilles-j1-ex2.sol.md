**Partie A**

1. L'équation $(E)$ est de la forme $y'=ay+b$, avec $a=-\dfrac{3}{10}$ et $b=1$.

   Une solution constante vérifie $0=-\dfrac{3}{10}y+1$, c'est-à-dire $y=\dfrac{10}{3}$. De plus, les solutions de $y'=-\dfrac{3}{10}y$ sont les fonctions $t\mapsto C\,\mathrm{e}^{-\frac{3}{10}t}$. Les solutions de $(E)$ sont donc les fonctions :

   $$t\mapsto C\,\mathrm{e}^{-\frac{3}{10}t}+\dfrac{10}{3},\quad\text{où }C\in\mathbb{R}.$$
2. La fonction $q$ est une solution de $(E)$, donc $q(t)=C\,\mathrm{e}^{-\frac{3}{10}t}+\dfrac{10}{3}$ avec $C$ réel. Or $q(0)=1$, et $q(0)=C\,\mathrm{e}^0+\dfrac{10}{3}$. Donc :

   $$C=1-\dfrac{10}{3}=-\dfrac{7}{3}$$

   Pour tout réel $t\geqslant0$, on obtient bien :

   $$q(t)=\dfrac{10}{3}-\dfrac{7}{3}\,\mathrm{e}^{-\frac{3}{10}t}.$$
3. Comme $\lim\limits_{t\to+\infty}\left(-\dfrac{3}{10}t\right)=-\infty$, on a $\lim\limits_{t\to+\infty}\mathrm{e}^{-\frac{3}{10}t}=0$. Par opérations :

   $$\lim\limits_{t\to+\infty}q(t)=\dfrac{10}{3}.$$

   **Interprétation :** à long terme, la quantité de médicament présente dans le sang se rapproche de $\dfrac{10}{3}~\text{mg}$, soit environ $3{,}3~\text{mg}$.
4. On dérive, pour tout réel $t\geqslant0$ :

   $$q'(t)=-\dfrac{7}{3}\times\left(-\dfrac{3}{10}\right)\mathrm{e}^{-\frac{3}{10}t}=\dfrac{7}{10}\,\mathrm{e}^{-\frac{3}{10}t}$$

   Une exponentielle est strictement positive, donc $q'(t)>0$ : la fonction $q$ est strictement croissante sur $[0\,;\,+\infty[$.
5. Il y a un risque lorsque $q(t)\geqslant3$. On isole l'exponentielle, puis on utilise la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}q(t)\geqslant3&\iff&-\tfrac{7}{3}\,\mathrm{e}^{-\frac{3}{10}t}\geqslant-\tfrac{1}{3}\\
   &\iff&\mathrm{e}^{-\frac{3}{10}t}\leqslant\tfrac{1}{7}\\
   &\iff&-\tfrac{3}{10}t\leqslant-\ln(7)\\
   &\iff&t\geqslant\tfrac{10}{3}\ln(7)\end{array}$$

   Le sens change à la deuxième et à la dernière ligne, car on divise par un nombre négatif.

   Le médicament présente un risque au bout de $\dfrac{10}{3}\ln(7)$ heures, soit environ $6{,}5$ heures.
6. Le traitement doit durer au moins $7$ heures. Or, à partir de $6{,}5$ heures environ, la quantité de médicament atteint $3~\text{mg}$, et elle reste ensuite au-dessus car $q$ est croissante. **Le protocole présente donc un risque pour le patient.**

**Partie B**

1. En une heure, la quantité baisse de $30\,\%$ : il en reste $70\,\%$, soit $0{,}7\times u_n$. On ajoute ensuite une dose de $0{,}75~\text{mg}$. Donc $u_{n+1}=0{,}7\times u_n+0{,}75$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $u_n\leqslant u_{n+1}\leqslant4.$
      - **Initialisation.** $u_0=1$ et $u_1=0{,}7\times1+0{,}75=1{,}45$. Comme $1\leqslant1{,}45\leqslant4$, $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\leqslant u_{n+1}\leqslant4$. On multiplie par $0{,}7$, qui est positif, puis on ajoute $0{,}75$ :

        $$0{,}7u_n+0{,}75\leqslant0{,}7u_{n+1}+0{,}75\leqslant3{,}55$$

        Donc $u_{n+1}\leqslant u_{n+2}\leqslant3{,}55\leqslant4$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ on a $u_n\leqslant u_{n+1}\leqslant4$.
   2. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $4$. Toute suite croissante et majorée converge, donc $(u_n)$ est convergente.
   3. La suite $(u_n)$ converge vers $\ell$, donc $(u_{n+1})$ aussi. De plus, $0{,}7u_n+0{,}75$ tend vers $0{,}7\ell+0{,}75$. Par unicité de la limite :

      $$\begin{array}{rcl}\ell=0{,}7\ell+0{,}75&\iff&0{,}3\ell=0{,}75\\
      &\iff&\ell=2{,}5\end{array}$$

      La limite de la suite $(u_n)$ est $2{,}5$.
   4. La suite $(u_n)$ est croissante et converge vers $2{,}5$. Tous ses termes sont donc inférieurs ou égaux à $2{,}5$ : la quantité de médicament n'atteint jamais $3~\text{mg}$. **D'après ce modèle, le traitement ne présente pas de risque**, même s'il dure plus de $7$ heures.
3.
   1. Soit $n$ un entier naturel. On exprime $v_{n+1}$ en fonction de $v_n$ :

      $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-2{,}5\\
      &=&0{,}7u_n+0{,}75-2{,}5\\
      &=&0{,}7u_n-1{,}75\\
      &=&0{,}7(u_n-2{,}5)\\
      &=&0{,}7v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $0{,}7$. Son terme initial est $v_0=u_0-2{,}5=-1{,}5$.
   2. Pour tout entier naturel $n$, $v_n=v_0\times0{,}7^n=-1{,}5\times0{,}7^n$. Or $u_n=v_n+2{,}5$, donc :

      $$u_n=2{,}5-1{,}5\times0{,}7^n.$$
4. On cherche le plus petit entier $n$ tel que $u_n>2{,}4$ :

   $$\begin{array}{rcl}u_n>2{,}4&\iff&-1{,}5\times0{,}7^n>-0{,}1\\
   &\iff&0{,}7^n<\tfrac{1}{15}\\
   &\iff&n\ln(0{,}7)<-\ln(15)\end{array}$$

   On divise par $\ln(0{,}7)$, qui est négatif, donc le sens change :

   $$n>-\dfrac{\ln(15)}{\ln(0{,}7)}$$

   Or $-\dfrac{\ln(15)}{\ln(0{,}7)}\approx7{,}6$. Le plus petit entier qui convient est $8$.

   Il y a une injection supplémentaire par heure. La quantité dépasse donc $2{,}4~\text{mg}$ **au bout de $8$ injections supplémentaires**.
