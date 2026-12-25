Deux suites se rapprochent l'une de l'autre, l'une en montant, l'autre en descendant. Ont-elles forcément une limite commune ?

**Définition.** Deux suites ~(u_n)~ et ~(v_n)~ sont **adjacentes** lorsque la suite ~(u_n)~ est croissante, la suite ~(v_n)~ est décroissante et $\lim\limits_{n \to +\infty} (v_n-u_n)=0$.

Par exemple, les suites de termes généraux $-\dfrac{1}{n}$ et $\dfrac{1}{n}$, avec ~n>=1~, sont adjacentes : la première est croissante, la deuxième est décroissante et leur écart $\dfrac{2}{n}$ a pour limite ~0~.

1. Pour s'entraîner : démontrer que les suites de termes généraux $a_n=1-\dfrac{1}{n}$ et $b_n=1+\dfrac{1}{n^2}$, avec ~n>=1~, sont adjacentes.
2. Soit ~(u_n)~ et ~(v_n)~ deux suites adjacentes, définies à partir du rang ~0~. Démontrer le **théorème des suites adjacentes** : les deux suites convergent vers une même limite $\ell$ et, pour tout entier naturel ~n~ :

   $$u_n\leqslant\ell\leqslant v_n$$

   On pourra commencer par démontrer que $u_n\leqslant v_n$ pour tout ~n~, en raisonnant par l'absurde.
3. Soit ~(w_n)~ une suite décroissante, de limite ~0~, dont tous les termes sont strictement positifs. Pour tout entier naturel ~n~, on pose :

   $$T_n=w_0-w_1+w_2-\ldots+(-1)^nw_n$$

   On **admet** que, si les termes de rang pair ~T_{2n}~ et les termes de rang impair ~T_{2n+1}~ ont la même limite, alors la suite entière ~(T_n)~ converge vers cette limite. Démontrer que la suite ~(T_n)~ converge et que sa limite ~t~ vérifie, pour tout entier naturel ~n~ :

   $$|T_n-t|\leqslant w_{n+1}$$

4. On admet que, pour $w_n=\dfrac{1}{2n+1}$, la limite est $t=\dfrac{\pi}{4}$ :

   $$1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}+\ldots=\dfrac{\pi}{4}$$

   Trouver un nombre de termes qui garantit une valeur approchée de $\pi$ à ~0.01~ près, puis la calculer avec un programme Python.
