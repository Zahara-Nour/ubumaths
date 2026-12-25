En Terminale, le théorème des valeurs intermédiaires est admis. On va le démontrer avec une idée simple : couper l'intervalle en deux, garder la moitié où la fonction change de signe, et recommencer sans fin.

1. **Un essai.** On cherche un réel ~x~ de l'intervalle $[1\,;2]$ tel que ~x^3=2~. On pose ~g(x)=x^3-2~. On part de l'intervalle $[1\,;2]$ et on répète la règle suivante : on calcule l'image par ~g~ du milieu de l'intervalle ; si cette image est négative ou nulle, on garde la moitié droite ; sinon, on garde la moitié gauche.
   a. Calculer ~g(1)~, ~g(2)~ et $g\left(\dfrac{3}{2}\right)$. Quel intervalle garde-t-on après la première étape ?
   b. Effectuer trois étapes de plus. Donner les intervalles obtenus, avec des bornes écrites sous forme de fractions.
   c. Quelle est la longueur de l'intervalle après la quatrième étape ?
2. **La construction dans le cas général.** Soit ~a~ et ~b~ deux réels tels que ~a<b~, et ~f~ une fonction continue sur $[a\,;b]$ telle que $f(a)\leqslant0\leqslant f(b)$. On veut démontrer qu'il existe un réel ~c~ de $[a\,;b]$ tel que ~f(c)=0~. Le théorème des valeurs intermédiaires est donc **interdit** dans cette preuve.

   On pose ~a_0=a~ et ~b_0=b~. Pour tout entier naturel ~n~, on note ~m_n~ le milieu de $[a_n\,;b_n]$ :

   $$m_n=\dfrac{a_n+b_n}{2}$$

   - Si $f(m_n)\leqslant0$, on pose ~a_{n+1}=m_n~ et ~b_{n+1}=b_n~.
   - Sinon, on pose ~a_{n+1}=a_n~ et ~b_{n+1}=m_n~.

   a. Démontrer par récurrence que, pour tout entier naturel ~n~, on a à la fois :

      $$a\leqslant a_n\leqslant b_n\leqslant b$$

      $$f(a_n)\leqslant0\leqslant f(b_n)$$

   b. Démontrer que, pour tout entier naturel ~n~ :

      $$b_n-a_n=\dfrac{b-a}{2^n}$$

3. **Les deux suites ont la même limite.**
   a. Démontrer que la suite ~(a_n)~ est croissante. En déduire qu'elle converge vers un réel ~c~ de l'intervalle $[a\,;b]$.
   b. En utilisant la question 2) b), démontrer que la suite ~(b_n)~ converge aussi vers ~c~.
4. **La continuité entre en jeu.**
   a. Déterminer les limites des suites ~(f(a_n))~ et ~(f(b_n))~.
   b. En déduire que $f(c)\leqslant0$ et que $f(c)\geqslant0$, puis conclure.
5. **Une valeur quelconque.** Soit ~f~ une fonction continue sur $[a\,;b]$ et ~k~ un réel compris entre ~f(a)~ et ~f(b)~. On veut démontrer qu'il existe un réel ~c~ de $[a\,;b]$ tel que ~f(c)=k~.
   a. On suppose que $f(a)\leqslant k\leqslant f(b)$. Conclure en appliquant ce qui précède à la fonction ~h~ définie par ~h(x)=f(x)-k~.
   b. On suppose que $f(b)\leqslant k\leqslant f(a)$. Quelle fonction ~h~ choisir maintenant ? Conclure.
6. **Où la preuve casse-t-elle ?** On retire une hypothèse, et on cherche l'étape qui n'est plus vraie.
   a. **Sans la continuité.** Soit ~u~ la fonction définie sur $[0\,;1]$ par :

      $$u(x)=\begin{cases}-1 & \text{si } x<\dfrac{1}{3}\\ 1 & \text{si } x\geqslant\dfrac{1}{3}\end{cases}$$

      On applique la construction de la question 2) à ~u~, avec ~a=0~ et ~b=1~. Justifier que $a_n<\dfrac{1}{3}\leqslant b_n$ pour tout entier naturel ~n~, puis déterminer la limite commune des deux suites. Quelle étape de la preuve n'est plus vraie ?
   b. **Avec les seuls nombres rationnels.** Un nombre **rationnel** est un quotient de deux entiers relatifs, le second étant non nul. On admet que $\sqrt{2}$ n'est pas rationnel. On applique la construction à la fonction ~v~ définie par ~v(x)=x^2-2~, avec ~a=1~ et ~b=2~. Démontrer que tous les nombres ~a_n~ et ~b_n~ sont rationnels. Quelle est leur limite ?
   c. Imaginons quelqu'un qui ne connaît que les nombres rationnels. Pour lui, l'équation ~v(x)=0~ a-t-elle une solution entre ~1~ et ~2~ ? Quel théorème sur les suites, utilisé dans la question 3), devient faux dans son monde ?
