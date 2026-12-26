In your final year, the intermediate value theorem is accepted without proof. We are going to prove it with a simple idea: cut the interval in half, keep the half where the function changes sign, and start again without end.

**The construction.** Let ~a~ and ~b~ be two real numbers such that ~a<b~, and let ~f~ be a function defined on $[a\,;b]$ such that $f(a)\leqslant0\leqslant f(b)$. Let ~a_0=a~ and ~b_0=b~. For every natural number ~n~, let ~m_n~ be the midpoint of $[a_n\,;b_n]$:

$$m_n=\dfrac{a_n+b_n}{2}$$

- If $f(m_n)\leqslant0$, we let ~a_{n+1}=m_n~ and ~b_{n+1}=b_n~: we keep the right-hand half.
- Otherwise, we let ~a_{n+1}=a_n~ and ~b_{n+1}=m_n~: we keep the left-hand half.

1. For practice: let ~f(x)=x^3-2~, ~a=1~ and ~b=2~. Find the intervals $[a_n\,;b_n]$ for ~n~ from ~1~ to ~4~, with their endpoints written as fractions.
2. We return to the general case, and suppose that ~f~ is **continuous** on $[a\,;b]$. By studying the sequences ~(a_n)~ and ~(b_n)~, prove that there is a real number ~c~ in $[a\,;b]$ such that ~f(c)=0~. Of course, the intermediate value theorem is forbidden in this proof.
3. Deduce the intermediate value theorem: if ~f~ is continuous on $[a\,;b]$ and if ~k~ is a real number between ~f(a)~ and ~f(b)~, then there is a real number ~c~ in $[a\,;b]$ such that ~f(c)=k~.
4. **Where does the proof break down?** In each of the two following cases, find the limit of the sequences ~(a_n)~ and ~(b_n)~, then say which step of the proof is no longer true.
   a. **Without continuity.** We apply the construction, with ~a=0~ and ~b=1~, to the function ~u~ defined on $[0\,;1]$ by:

      $$u(x)=\begin{cases}-1 & \text{if } x<\dfrac{1}{3}\\ 1 & \text{if } x\geqslant\dfrac{1}{3}\end{cases}$$

   b. **With rational numbers only.** A **rational** number is a quotient of two integers, the second one being non-zero. We accept that $\sqrt{2}$ is not rational. We apply the construction, with ~a=1~ and ~b=2~, to the function ~v~ defined by ~v(x)=x^2-2~, and we imagine someone who only knows rational numbers.
