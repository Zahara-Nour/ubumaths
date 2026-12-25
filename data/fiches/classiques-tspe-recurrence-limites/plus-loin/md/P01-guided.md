Deux suites se rapprochent l'une de l'autre, l'une en montant, l'autre en descendant. Ont-elles forcément une limite commune ? La réponse permet d'étudier des sommes où l'on ajoute et retranche tour à tour.

**Définition.** Deux suites ~(u_n)~ et ~(v_n)~ sont **adjacentes** lorsque ces trois conditions sont réunies :

- la suite ~(u_n)~ est croissante ;
- la suite ~(v_n)~ est décroissante ;
- $\lim\limits_{n \to +\infty} (v_n-u_n)=0$.

1. **Un premier exemple.** Pour tout entier ~n>=1~, on pose $a_n=1-\dfrac{1}{n}$ et $b_n=1+\dfrac{1}{n^2}$.
   a. Étudier le sens de variation de la suite ~(a_n)~, puis celui de la suite ~(b_n)~.
   b. Démontrer que les suites ~(a_n)~ et ~(b_n)~ sont adjacentes. Quelle est la limite de chacune ?
2. **Le théorème des suites adjacentes.** On considère deux suites adjacentes ~(u_n)~ et ~(v_n)~, définies à partir du rang ~0~. On ne connaît pas leurs formules. On pose ~d_n=v_n-u_n~.
   a. Démontrer que la suite ~(d_n)~ est décroissante.
   b. On suppose qu'il existe un entier ~p~ tel que ~d_p<0~. Comparer ~d_n~ et ~d_p~ pour ~n>=p~, puis passer à la limite pour obtenir une contradiction. En déduire que $u_n\leqslant v_n$ pour tout entier naturel ~n~.
   c. Démontrer que, pour tout entier naturel ~n~ :

      $$u_0\leqslant u_n\leqslant v_n\leqslant v_0$$

      En déduire que chacune des deux suites converge.
   d. Démontrer que les deux suites ont la même limite. On la note $\ell$.
   e. On fixe un entier naturel ~n~. Pour tout entier ~p>=n~, on a $u_n\leqslant u_p$. Faire tendre ~p~ vers $+\infty$, puis raisonner de même avec ~(v_n)~, pour démontrer que $u_n\leqslant\ell\leqslant v_n$.

   On a ainsi démontré le **théorème des suites adjacentes** : deux suites adjacentes convergent vers la même limite $\ell$, et $u_n\leqslant\ell\leqslant v_n$ à chaque rang.
3. **Une somme alternée.** On pose ~S_0=0~ et, pour tout entier ~n>=1~ :

   $$S_n=1-\dfrac{1}{2}+\dfrac{1}{3}-\ldots+\dfrac{(-1)^{n+1}}{n}$$

   On ajoute les inverses des entiers impairs, on retranche ceux des entiers pairs.
   a. Calculer ~S_1~, ~S_2~, ~S_3~ et ~S_4~ sous forme de fractions irréductibles.
   b. Exprimer ~S_{2n+2}-S_{2n}~ en fonction de ~n~. En déduire que la suite ~(S_{2n})~, formée des termes de rang pair, est croissante.
   c. Démontrer que la suite ~(S_{2n+1})~, formée des termes de rang impair, est décroissante.
   d. Démontrer que les suites ~(S_{2n})~ et ~(S_{2n+1})~ sont adjacentes.
   e. On **admet** que, si les termes de rang pair et les termes de rang impair d'une suite ont la même limite, alors la suite entière converge vers cette limite. Que peut-on en déduire pour la suite ~(S_n)~ ?
4. **Une valeur approchée de la limite.** On note ~s~ la limite de la suite ~(S_n)~.
   a. En distinguant le cas où ~n~ est pair et le cas où ~n~ est impair, démontrer que, pour tout entier naturel ~n~ :

      $$|S_n-s|\leqslant\dfrac{1}{n+1}$$

   b. Compléter la fonction Python `somme(n)`, qui renvoie une valeur approchée de ~S_n~. Calculer ~S_{10}~ et ~S_{11}~ et en déduire un encadrement de ~s~.

      ```python
      def somme(n):
          s = 0
          signe = 1
          for k in range(1, n + 1):
              s = s + ............
              signe = -signe
          return s
      ```

   On admet que $s=\ln(2)\approx0.6931$, où $\ln$ est une fonction étudiée plus tard dans l'année.
5. **Le cas général.** Soit ~(w_n)~ une suite décroissante, de limite ~0~, dont tous les termes sont strictement positifs. Pour tout entier naturel ~n~, on pose :

   $$T_n=w_0-w_1+w_2-\ldots+(-1)^nw_n$$

   a. Démontrer que la suite ~(T_{2n})~ est décroissante et que la suite ~(T_{2n+1})~ est croissante.
   b. Démontrer que la suite ~(T_n)~ converge. On note ~t~ sa limite.
   c. Démontrer que, pour tout entier naturel ~n~ :

      $$|T_n-t|\leqslant w_{n+1}$$

6. **Une somme pour $\pi$.** On choisit $w_n=\dfrac{1}{2n+1}$. On admet que la limite est alors $t=\dfrac{\pi}{4}$ :

   $$1-\dfrac{1}{3}+\dfrac{1}{5}-\dfrac{1}{7}+\ldots$$

   a. Vérifier que la suite ~(w_n)~ remplit les conditions de la question 5). Démontrer ensuite que :

      $$|4T_n-\pi|\leqslant\dfrac{4}{2n+3}$$

   b. À partir de quel entier ~n~ cette inégalité garantit-elle une valeur approchée de $\pi$ à ~0.01~ près ? Combien de termes la somme ~T_n~ contient-elle alors ?
   c. Écrire une fonction Python `approche_pi(n)` qui renvoie une valeur approchée de ~4T_n~, et vérifier.
