*Cet exercice est un questionnaire à choix multiples. Pour chaque question, une seule des quatre propositions est exacte. Indiquer sur la copie le numéro de la question et la lettre de la proposition choisie. Aucune justification n'est demandée.*

*Pour chaque question, une réponse exacte rapporte un point. Une réponse fausse, une réponse multiple ou l'absence de réponse ne rapporte ni n'enlève de point.*

1. On considère la suite numérique $(u_n)$ définie pour tout $n$ entier naturel par

   $$u_n=\dfrac{1+2^n}{3+5^n}.$$

   Cette suite :
   1. diverge vers $+\infty$
   2. converge vers $\dfrac{2}{5}$
   3. converge vers $0$
   4. converge vers $\dfrac{1}{3}$
2. Soit $f$ la fonction définie sur $]0\,;\,+\infty[$ par $f(x)=x^2\ln x$.

   L'expression de la fonction dérivée de $f$ est :
   1. $f'(x)=2x\ln x$
   2. $f'(x)=x(2\ln x+1)$
   3. $f'(x)=2$
   4. $f'(x)=x$
3. On considère une fonction $h$ définie et continue sur $\mathbb{R}$ dont le tableau de variations est donné ci-dessous :

   ```variation
   variable: x
   domain: -inf, 1, +inf

   variation: h(x)
     -inf: -inf, bottom
     1: 0, center
     +inf: +inf, top
   ```

   On note $H$ la primitive de $h$ définie sur $\mathbb{R}$ qui s'annule en $0$.

   Elle vérifie la propriété :
   1. $H$ est positive sur $]{-}\infty\,;\,0]$.
   2. $H$ est croissante sur $]{-}\infty\,;\,1]$.
   3. $H$ est négative sur $]{-}\infty\,;\,1]$.
   4. $H$ est croissante sur $\mathbb{R}$.
4. Soit deux réels $a$ et $b$ avec $a<b$.

   On considère une fonction $f$ définie, continue, strictement croissante sur l'intervalle $[a\,;\,b]$ et qui s'annule en un réel $\alpha$.

   Parmi les propositions suivantes, la fonction en langage Python qui permet de donner une valeur approchée de $\alpha$ à $0{,}001$ est :
   1. ```python
      def racine(a,b):
          while abs(b-a)>=0.001:
              m=(a+b)/2
              if f(m)<0:
                  b=m
              else:
                  a=m
          return m
      ```
   2. ```python
      def racine(a,b):
          m=(a+b)/2
          while abs(b-a)>=0.001:
              if f(m)<0:
                  a=m
              else:
                  b=m
          return m
      ```
   3. ```python
      def racine(a,b):
          m=(a+b)/2
          while abs(b-a)<=0.001:
              if f(m)<0:
                  a=m
              else:
                  b=m
          return m
      ```
   4. ```python
      def racine(a,b):
          while abs(b-a)>=0.001:
              m=(a+b)/2
              if f(m)<0:
                  a=m
              else:
                  b=m
          return m
      ```
5. Une urne contient $10$ boules indiscernables au toucher dont $7$ sont bleues et les autres vertes.

   On effectue trois tirages successifs avec remise. La probabilité d'obtenir exactement deux boules vertes est :
   1. $\left(\dfrac{7}{10}\right)^2\times\dfrac{3}{10}$
   2. $\left(\dfrac{3}{10}\right)^2$
   3. $\dbinom{10}{2}\left(\dfrac{7}{10}\right)\left(\dfrac{3}{10}\right)^2$
   4. $\dbinom{3}{2}\left(\dfrac{7}{10}\right)\left(\dfrac{3}{10}\right)^2$
