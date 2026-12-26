La formule des probabilités totales transforme chaque chaîne en suites arithmético-géométriques, que l'on sait étudier.

1. Les nombres d'une même ligne ont pour somme ~1~. Dans l'ordre sec, pluie, la matrice de transition est :

   $$T=\begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}$$

   Dans ~n~ jours, il fait sec avec la probabilité ~s_n~ et il pleut avec la probabilité ~1-s_n~. D'après la formule des probabilités totales :

   $$\begin{align*} s_{n+1} &= 0.8s_n+0.4(1-s_n) \\ &= 0.4s_n+0.4 \end{align*}$$

   Ce calcul n'utilise pas le temps d'aujourd'hui, donc on a aussi ~r_{n+1}=0.4r_n+0.4~.

   La suite constante solution vérifie ~x=0.4x+0.4~, donc $x=\dfrac{2}{3}$. Par soustraction :

   $$\begin{align*} s_{n+1}-\dfrac{2}{3} &= 0.4\left(s_n-\dfrac{2}{3}\right) \\ r_{n+1}-\dfrac{2}{3} &= 0.4\left(r_n-\dfrac{2}{3}\right) \end{align*}$$

   Ces deux suites auxiliaires sont géométriques, de raison ~0.4~. Comme ~s_0=1~ et ~r_0=0~, leurs premiers termes sont $\dfrac{1}{3}$ et $-\dfrac{2}{3}$. Donc :

   $$\begin{align*} s_n &= \dfrac{2}{3}+\dfrac{1}{3}\times0.4^n \\ r_n &= \dfrac{2}{3}-\dfrac{2}{3}\times0.4^n \end{align*}$$

   Comme ~0<0.4<1~, $\lim\limits_{n \to +\infty} 0.4^n=0$ : les deux suites ont la même limite, $\dfrac{2}{3}$. **À long terme, le temps d'aujourd'hui n'a presque plus d'influence** : la probabilité d'un jour sec est proche de $\dfrac{2}{3}$ dans les deux cas. La chaîne « oublie » son état de départ.

2.
   a. On utilise la colonne 1 de ~K~, puis ~b_n+c_n=1-a_n~ :

      $$\begin{align*} a_{n+1} &= 0.8a_n+0.2b_n+0.2c_n \\ &= 0.8a_n+0.2(1-a_n) \\ &= 0.6a_n+0.2 \end{align*}$$

      On utilise de même la colonne 3, puis ~a_n+b_n=1-c_n~ :

      $$\begin{align*} c_{n+1} &= 0.1a_n+0.1b_n+0.6c_n \\ &= 0.1(1-c_n)+0.6c_n \\ &= 0.5c_n+0.1 \end{align*}$$

      Les suites constantes solutions sont égales à ~0.5~ pour la première relation et à ~0.2~ pour la seconde. La suite ~(a_n-0.5)~ est géométrique, de raison ~0.6~ et de premier terme ~0.2-0.5=-0.3~. La suite ~(c_n-0.2)~ est géométrique, de raison ~0.5~ et de premier terme ~0.5-0.2=0.3~. Avec ~b_n=1-a_n-c_n~, on obtient :

      $$\begin{align*} a_n &= 0.5-0.3\times0.6^n \\ c_n &= 0.2+0.3\times0.5^n \\ b_n &= 0.3+0.3\times0.6^n-0.3\times0.5^n \end{align*}$$

      Comme ~0<0.6<1~ et ~0<0.5<1~, les suites ~(0.6^n)~ et ~(0.5^n)~ ont pour limite ~0~. Les parts de marché de A, B et C ont donc pour limites **~0.5~, ~0.3~ et ~0.2~**.

      La somme de ces limites est ~1~. On multiplie la ligne $\begin{pmatrix} 0.5 & 0.3 & 0.2 \end{pmatrix}$ par chaque colonne de ~K~ :

      $$\begin{align*} 0.5\times0.8+0.3\times0.2+0.2\times0.2 &= 0.5 \\ 0.5\times0.1+0.3\times0.7+0.2\times0.2 &= 0.3 \\ 0.5\times0.1+0.3\times0.1+0.2\times0.6 &= 0.2 \end{align*}$$

      On retrouve la même ligne : **cette distribution est invariante**.

   b. **Oui, les clients changent encore d'opérateur.** Un client de A part avec la probabilité ~0.1+0.1=0.2~, et un client de B ou de C rejoint A avec la probabilité ~0.2~. En parts de l'ensemble des clients :

      $$\begin{align*} \text{départs de A :}\ 0.5\times0.2 &= 0.1 \\ \text{arrivées chez A :}\ (0.3+0.2)\times0.2 &= 0.1 \end{align*}$$

      Chaque année, ~10~ % de l'ensemble des clients quittent A et ~10~ % y arrivent. Les départs et les arrivées se compensent : la part de marché de A ne change plus.

3. Une lampe clignote : à chaque seconde, elle change d'état avec la probabilité ~1~. Dans l'ordre allumée, éteinte, la matrice de transition est :

   $$L=\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

   La distribution $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$ est invariante, car $0.5\times0+0.5\times1=0.5$ et $0.5\times1+0.5\times0=0.5$.

   Si la lampe est allumée au départ, la distribution est $\begin{pmatrix} 1 & 0 \end{pmatrix}$, puis $\begin{pmatrix} 0 & 1 \end{pmatrix}$, puis de nouveau $\begin{pmatrix} 1 & 0 \end{pmatrix}$, et ainsi de suite. La probabilité que la lampe soit allumée vaut ~1~ si ~n~ est pair et ~0~ si ~n~ est impair : elle n'a pas de limite. **Une chaîne qui a une distribution invariante ne s'en approche donc pas toujours.**
