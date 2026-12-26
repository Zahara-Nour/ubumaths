On ramène la population rurale à une suite géométrique, en mesurant son écart avec une valeur d'équilibre.

1.
   a. La première année, $0.08\times700=56$ milliers de ruraux partent en ville et $0.02\times300=6$ milliers de citadins partent à la campagne. Donc :

      $$\begin{align*} r_1 &= 700-56+6=650 \\ v_1 &= 300+56-6=350 \end{align*}$$

   b. Chaque année, ~92~ % des ruraux restent à la campagne et ~2~ % des citadins y arrivent, donc $r_{n+1}=0.92r_n+0.02v_n$. Le total est constant, donc $v_n=1000-r_n$. On remplace :

      $$\begin{align*} r_{n+1} &= 0.92r_n+0.02(1000-r_n) \\ &= 0.92r_n+20-0.02r_n \\ &= 0.9r_n+20 \end{align*}$$

2.
   a. La suite constante égale à ~c~ convient si $c=0.9c+20$, c'est-à-dire $0.1c=20$. **On obtient ~c=200~.**
   b. Pour tout entier naturel ~n~ :

      $$\begin{align*} w_{n+1} &= r_{n+1}-200 \\ &= 0.9r_n+20-200 \\ &= 0.9r_n-180 \\ &= 0.9(r_n-200) \\ &= 0.9w_n \end{align*}$$

      **La suite ~(w_n)~ est géométrique de raison ~0.9~ et de premier terme** $w_0=700-200=500$.

   c. On en déduit $w_n=500\times0.9^n$. Comme $r_n=w_n+200$, **pour tout entier naturel ~n~, $r_n=200+500\times0.9^n$**.

3.
   a. On étudie le signe de la différence de deux termes consécutifs :

      $$\begin{align*} r_{n+1}-r_n &= 500\times0.9^{n+1}-500\times0.9^n \\ &= 500\times0.9^n\times(0.9-1) \\ &= -50\times0.9^n \end{align*}$$

      Ce nombre est strictement négatif, donc **la suite ~(r_n)~ est décroissante**.

   b. Comme $0<0.9<1$, $\lim\limits_{n \to +\infty} 0.9^n=0$. Donc **$\lim\limits_{n \to +\infty} r_n=200$**. Comme $v_n=1000-r_n$, **$\lim\limits_{n \to +\infty} v_n=800$**. À long terme, la région compte environ ~200~ milliers de ruraux et ~800~ milliers de citadins : **la campagne se dépeuple, mais elle ne se vide pas**.

4.
   a. Les citadins sont plus nombreux que les ruraux quand $r_n<500$. On calcule les termes suivants :

      $$\begin{align*} r_2 &= 0.9\times650+20=605 \\ r_3 &= 0.9\times605+20=564.5 \\ r_4 &= 0.9\times564.5+20=528.05 \\ r_5 &= 0.9\times528.05+20=495.245 \end{align*}$$

      La suite est décroissante, donc ~r_n~ reste ensuite inférieur à ~500~. **Les citadins deviennent plus nombreux après ~5~ ans.**

   b. On calcule les termes tant qu'il reste plus de ~210~ milliers de ruraux.

      ```python
      n = 0
      r = 700
      while r > 210:
          r = 0.9 * r + 20
          n = n + 1
      print(n)
      ```

      **Le programme affiche `38`** : $r_{37}\approx210.14$ et $r_{38}\approx209.12$.

5.
   a. À l'équilibre, il y a ~200~ milliers de ruraux et ~800~ milliers de citadins. Chaque année, $0.08\times200=16$ milliers de personnes quittent la campagne et $0.02\times800=16$ milliers quittent la ville. **L'exode ne s'arrête pas : seize mille personnes partent dans chaque sens chaque année.** Les départs se compensent, donc les populations ne changent plus.
   b. La relation de récurrence est la même, donc ~(w_n)~ est encore géométrique de raison ~0.9~. Seul le premier terme change : $w_0=50-200=-150$. Donc :

      $$r_n=200-150\times0.9^n$$

      Alors $r_{n+1}-r_n=-150\times0.9^n\times(0.9-1)=15\times0.9^n>0$ : la suite est croissante. Comme $0.9^n$ tend vers ~0~, elle tend encore vers ~200~. **Le nombre de ruraux augmente cette fois, mais il se rapproche de la même valeur** : l'équilibre ne dépend pas du départ.

6.
   a. Chaque année, ~92~ % des ruraux restent et une part ~t~ des citadins arrive :

      $$\begin{align*} r_{n+1} &= 0.92r_n+t(1000-r_n) \\ &= 0.92r_n+1000t-t\times r_n \\ &= (0.92-t)r_n+1000t \end{align*}$$

   b. La suite constante égale à ~400~ convient si :

      $$\begin{align*} 400 &= (0.92-t)\times400+1000t \\ 400 &= 368+600t \\ 600t &= 32 \\ t &= \dfrac{32}{600}=\dfrac{4}{75} \end{align*}$$

      **Il faut que $t=\dfrac{4}{75}$, soit environ ~5.3~ % des citadins chaque année.** On retrouve la compensation des départs : ~8~ % de ~400~ milliers de ruraux et une part ~t~ de ~600~ milliers de citadins font chaque fois ~32~ milliers de personnes.

   c. Pour cette valeur, le coefficient de ~r_n~ est :

      $$0.92-t=\dfrac{69}{75}-\dfrac{4}{75}=\dfrac{65}{75}=\dfrac{13}{15}$$

      La suite ~(r_n)~ et la suite constante égale à ~400~ vérifient la même relation. Par soustraction, $r_{n+1}-400=\dfrac{13}{15}(r_n-400)$. La suite de terme général $r_n-400$ est donc géométrique de raison $\dfrac{13}{15}$ et de premier terme $700-400=300$ :

      $$r_n=400+300\times\left(\dfrac{13}{15}\right)^n$$

      Comme $0<\dfrac{13}{15}<1$, **$\lim\limits_{n \to +\infty} r_n=400$** : l'objectif de la région est atteint à long terme.
