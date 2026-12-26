En Terminale, le théorème des valeurs intermédiaires est admis. On va le démontrer avec une idée simple : couper l'intervalle en deux, garder la moitié où la fonction change de signe, et recommencer sans fin.

**La construction.** Soit ~a~ et ~b~ deux réels tels que ~a<b~, et ~f~ une fonction définie sur $[a\,;b]$ telle que $f(a)\leqslant0\leqslant f(b)$. On pose ~a_0=a~ et ~b_0=b~. Pour tout entier naturel ~n~, on note ~m_n~ le milieu de $[a_n\,;b_n]$ :

$$m_n=\dfrac{a_n+b_n}{2}$$

- Si $f(m_n)\leqslant0$, on pose ~a_{n+1}=m_n~ et ~b_{n+1}=b_n~ : on garde la moitié droite.
- Sinon, on pose ~a_{n+1}=a_n~ et ~b_{n+1}=m_n~ : on garde la moitié gauche.

1. Pour s'entraîner : on prend ~f(x)=x^3-2~, ~a=1~ et ~b=2~. Déterminer les intervalles $[a_n\,;b_n]$ pour ~n~ allant de ~1~ à ~4~, avec des bornes écrites sous forme de fractions.
2. On revient au cas général, et on suppose que ~f~ est **continue** sur $[a\,;b]$. En étudiant les suites ~(a_n)~ et ~(b_n)~, démontrer qu'il existe un réel ~c~ de $[a\,;b]$ tel que ~f(c)=0~. Le théorème des valeurs intermédiaires est bien sûr interdit dans cette preuve.
3. En déduire le théorème des valeurs intermédiaires : si ~f~ est continue sur $[a\,;b]$ et si ~k~ est un réel compris entre ~f(a)~ et ~f(b)~, alors il existe un réel ~c~ de $[a\,;b]$ tel que ~f(c)=k~.
4. **Où la preuve casse-t-elle ?** Dans chacun des deux cas suivants, déterminer la limite des suites ~(a_n)~ et ~(b_n)~, puis dire quelle étape de la preuve n'est plus vraie.
   a. **Sans la continuité.** On applique la construction, avec ~a=0~ et ~b=1~, à la fonction ~u~ définie sur $[0\,;1]$ par :

      $$u(x)=\begin{cases}-1 & \text{si } x<\dfrac{1}{3}\\ 1 & \text{si } x\geqslant\dfrac{1}{3}\end{cases}$$

   b. **Avec les seuls nombres rationnels.** Un nombre **rationnel** est un quotient de deux entiers relatifs, le second étant non nul. On admet que $\sqrt{2}$ n'est pas rationnel. On applique la construction, avec ~a=1~ et ~b=2~, à la fonction ~v~ définie par ~v(x)=x^2-2~, et on imagine quelqu'un qui ne connaît que les nombres rationnels.
