On ramène la population rurale à une suite géométrique, en mesurant son écart avec une valeur d'équilibre.

1. Chaque année, ~92~ % des ruraux restent à la campagne et ~2~ % des citadins y arrivent. Le total est constant, donc $v_n=1000-r_n$ :

   $$\begin{align*} r_{n+1} &= 0.92r_n+0.02(1000-r_n) \\ &= 0.9r_n+20 \end{align*}$$

   La suite constante égale à ~c~ vérifie cette relation si $c=0.9c+20$, c'est-à-dire $0.1c=20$, donc ~c=200~. On pose $w_n=r_n-200$ :

   $$\begin{align*} w_{n+1} &= 0.9r_n+20-200 \\ &= 0.9(r_n-200) \\ &= 0.9w_n \end{align*}$$

   La suite ~(w_n)~ est géométrique de raison ~0.9~ et de premier terme $w_0=700-200=500$. Donc $w_n=500\times0.9^n$ et **$r_n=200+500\times0.9^n$**.

2. **Variations.** On calcule la différence de deux termes consécutifs :

   $$\begin{align*} r_{n+1}-r_n &= 500\times0.9^n\times(0.9-1) \\ &= -50\times0.9^n \end{align*}$$

   Elle est strictement négative : **le nombre de ruraux diminue chaque année**, et le nombre de citadins, $1000-r_n$, augmente.

   **Limites.** Comme $0<0.9<1$, $\lim\limits_{n \to +\infty} 0.9^n=0$. Donc **$\lim\limits_{n \to +\infty} r_n=200$ et $\lim\limits_{n \to +\infty} v_n=800$**. La campagne se dépeuple, mais elle ne se vide pas.

   **Majorité.** Les citadins sont plus nombreux quand $r_n<500$. Or $r_4=528.05$ et $r_5=495.245$, et la suite est décroissante. **Les citadins deviennent plus nombreux après ~5~ ans.**

   **Seuil de ~210~ milliers.** On calcule les termes tant qu'ils dépassent ~210~.

   ```python
   n = 0
   r = 700
   while r > 210:
       r = 0.9 * r + 20
       n = n + 1
   print(n)
   ```

   Le programme affiche `38` : $r_{37}\approx210.14$ et $r_{38}\approx209.12$. **Il reste au plus ~210~ milliers de ruraux au bout de ~38~ ans.**

3. À l'équilibre, $0.08\times200=16$ milliers de personnes quittent la campagne chaque année, et $0.02\times800=16$ milliers quittent la ville. **L'exode n'est pas terminé : seize mille personnes partent dans chaque sens chaque année.** Les départs se compensent, donc les populations ne changent plus.

   Avec ~r_0=50~, la suite ~(w_n)~ est encore géométrique de raison ~0.9~, mais $w_0=50-200=-150$. Donc $r_n=200-150\times0.9^n$. On a $r_{n+1}-r_n=15\times0.9^n>0$ : le nombre de ruraux augmente. Sa limite est encore ~200~. **La situation à long terme est la même : elle ne dépend pas du départ.**

4. On note ~t~ la part cherchée. La relation devient :

   $$\begin{align*} r_{n+1} &= 0.92r_n+t(1000-r_n) \\ &= (0.92-t)r_n+1000t \end{align*}$$

   À l'équilibre, les départs se compensent. Avec ~400~ milliers de ruraux et ~600~ milliers de citadins, il faut $0.08\times400=t\times600$, donc $t=\dfrac{32}{600}=\dfrac{4}{75}$. **La part doit être de $\dfrac{4}{75}$, soit environ ~5.3~ %.**

   Vérifions la limite. Le coefficient de ~r_n~ vaut $\dfrac{69}{75}-\dfrac{4}{75}=\dfrac{13}{15}$. La suite constante égale à ~400~ vérifie la même relation que ~(r_n)~. Par soustraction :

   $$r_{n+1}-400=\dfrac{13}{15}(r_n-400)$$

   La suite de terme général $r_n-400$ est donc géométrique de raison $\dfrac{13}{15}$. Avec ~r_0=700~, on obtient $r_n=400+300\times\left(\dfrac{13}{15}\right)^n$. Comme $0<\dfrac{13}{15}<1$, **$\lim\limits_{n \to +\infty} r_n=400$** : l'objectif est atteint à long terme.
