**Partie A**

1. Le reste des réacteurs fonctionne normalement : $P(N)=1-0{,}20-0{,}05=0{,}75$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:0.20
     C:0.85
     \overline{C}:0.15
   R:0.05
     C:0.60
     \overline{C}:0.40
   N:0.75
     C:x
     \overline{C}:1-x
   ```
2. On cherche la probabilité de $A\,\cap\,C$ :

   $$\begin{array}{rcl}P(A\cap C)&=&P(A)\times P_A(C)\\
   &=&0{,}20\times0{,}85\\
   &=&0{,}17.\end{array}$$
3. Les évènements $A$, $R$ et $N$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(C)&=&P(A\cap C)+P(R\cap C)\\
   &&+\;P(N\cap C)\\
   &=&0{,}17+0{,}05\times0{,}60+0{,}75\,x\\
   &=&0{,}20+0{,}75\,x\end{array}$$

   Or $P(C)=0{,}35$. Donc $0{,}75\,x=0{,}15$, et $x=\dfrac{0{,}15}{0{,}75}=0{,}2$.
4. On cherche la probabilité de $N$ sachant $C$ :

   $$P_C(N)=\dfrac{P(N\cap C)}{P(C)}=\dfrac{0{,}75\times0{,}2}{0{,}35}=\dfrac{0{,}15}{0{,}35}$$

   La probabilité que le réacteur fonctionne normalement, sachant qu'il est contrôlé, est donc $\dfrac{3}{7}$, soit environ $0{,}43$.

**Partie B**

1.
   1. La production vaut $0$ à l'arrêt, $10$ au ralenti et $16$ en fonctionnement normal.

      | $k$ | $0$ | $10$ | $16$ |
      | :---: | :---: | :---: | :---: |
      | $p_k$ | $0{,}20$ | $0{,}05$ | $0{,}75$ |

   2. On calcule d'abord l'espérance :

      $$\begin{array}{rcl}E(X)&=&0\times0{,}20+10\times0{,}05\\
      &&{}+16\times0{,}75\\
      &=&0{,}5+12\\
      &=&12{,}5\end{array}$$

      La variance est la moyenne pondérée des carrés des écarts à $12{,}5$. Ces écarts sont $-12{,}5$ ; $-2{,}5$ et $3{,}5$. Donc :

      $$\begin{array}{rcl}V(X)&=&0{,}20\times(-12{,}5)^2\\
      &&{}+0{,}05\times(-2{,}5)^2\\
      &&{}+0{,}75\times3{,}5^2\\
      &=&31{,}25+0{,}3125+9{,}1875\\
      &=&40{,}75\end{array}$$
2.
   1. Par linéarité de l'espérance, et comme les douze variables ont la même espérance que $X$ :

      $$E(S)=12\times E(X)=12\times12{,}5=150.$$

      Les variables $X_1, X_2, \ldots, X_{12}$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances :

      $$V(S)=12\times V(X)=12\times40{,}75=489.$$
   2. On cherche à minorer $P(100<S<200)$. Comme $E(S)=150$, l'évènement $100<S<200$ s'écrit aussi $\left|S-150\right|<50.$ Son évènement contraire est $\left|S-150\right|\geqslant50$.

      On applique l'inégalité de Bienaymé-Tchebychev à $S$, avec $\delta=50$ :

      $$P\left(\left|S-150\right|\geqslant50\right)\leqslant\dfrac{V(S)}{50^2}$$

      Or $\dfrac{V(S)}{50^2}=\dfrac{489}{2\,500}=0{,}1956$. En passant à l'évènement contraire :

      $$\begin{array}{rcl}P(100<S<200)&\geqslant&1-0{,}1956\\
      &\geqslant&0{,}8044\end{array}$$

      Comme $0{,}8044>0{,}80$, **on peut l'affirmer :** la probabilité d'éviter la surcharge et de couvrir l'ensemble des besoins est supérieure à $0{,}80$.
