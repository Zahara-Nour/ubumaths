1. $u_1$ est le nombre d'habitants de la ville en $2020 + 1 = 2021$. Avec la relation de récurrence pour $n = 0$ :

   $$\begin{align*} u_1 &= 1.08u_0 - 300 \\ &= 1.08 \times 10\,000 - 300 \\ &= 10\,800 - 300 \\ &= 10\,500. \end{align*}$$

   La ville comptait 10 500 habitants en 2021.

2.
   a. $v_0 = u_0 - 3\,750 = 10\,000 - 3\,750 = 6\,250$.

   b. Soit $n$ un entier naturel. On part de la définition de $v_{n+1}$, puis on remplace $u_{n+1}$ par son expression, et enfin $u_n$ par $v_n + 3\,750$ (car $v_n = u_n - 3\,750$) :

      $$\begin{align*} v_{n+1} &= u_{n+1} - 3\,750 \\ &= 1.08u_n - 300 - 3\,750 \\ &= 1.08u_n - 4\,050 \\ &= 1.08(v_n + 3\,750) - 4\,050 \\ &= 1.08v_n + 4\,050 - 4\,050 \\ &= 1.08v_n. \end{align*}$$

      On a utilisé $1.08 \times 3\,750 = 4\,050$ (aide au calcul). Ainsi, pour tout entier naturel $n$, $v_{n+1} = 1.08v_n$.

   c. On passe d'un terme au suivant en multipliant toujours par le même nombre $1.08$ : la suite $(v_n)$ est **géométrique de raison $q = 1.08$** et de premier terme $v_0 = 6\,250$.

   d. Le terme général d'une suite géométrique de premier terme $v_0$ et de raison $q$ est $v_n = v_0 \times q^n$. Donc, pour tout entier naturel $n$ :

      $$v_n = 6\,250 \times 1.08^n.$$

   e. Pour tout entier naturel $n$, $v_n = u_n - 3\,750$, donc $u_n = v_n + 3\,750$, d'où :

      $$u_n = 6\,250 \times 1.08^n + 3\,750.$$

3. La colonne A contient $n$ et la colonne B contient $u_n$, le nombre d'habitants l'année $2020 + n$. On cherche la première année où $u_n \geqslant 19\,000$.

   - Ligne 13 : $u_{11} \approx 18\,322.7$, et $18\,322.7 < 19\,000$ : en $2020 + 11 = 2031$, la ville n'a pas encore 19 000 habitants.
   - Ligne 14 : $u_{12} \approx 19\,488.6$, et $19\,488.6 \geqslant 19\,000$ : en $2020 + 12 = 2032$, la ville dépasse 19 000 habitants.

   De plus, $1.08 > 1$, donc $1.08^n$ augmente avec $n$ : la suite $(u_n)$ est croissante, et la population reste au-dessus de 19 000 habitants après 2032.

   La population atteint donc 19 000 habitants en **2032**. L'école doit être prête à ce moment-là ; comme la construction dure deux ans, elle doit commencer en $2032 - 2 = 2030$.

   **La construction de l'école doit commencer en 2030.**

   **Conseil.** On retient $u_{12}$ et non $u_{11}$ : $u_{12}$ est le **premier** terme supérieur ou égal à 19 000 ($u_{11}$ est encore en dessous). Pour finir, on n'oublie pas de traduire le rang $n = 12$ en année ($2020 + 12$), puis de retirer les deux ans de travaux.
