In your final year, the intermediate value theorem is accepted without proof. We are going to prove it with a simple idea: cut the interval in half, keep the half where the function changes sign, and start again without end.

1. **A first try.** We look for a real number ~x~ in the interval $[1\,;2]$ such that ~x^3=2~. Let ~g(x)=x^3-2~. We start from the interval $[1\,;2]$ and repeat the following rule: work out the image under ~g~ of the midpoint of the interval; if this image is negative or zero, keep the right-hand half; otherwise, keep the left-hand half.
   a. Work out ~g(1)~, ~g(2)~ and $g\left(\dfrac{3}{2}\right)$. Which interval do we keep after the first step?
   b. Carry out three more steps. Give the intervals obtained, with their endpoints written as fractions.
   c. What is the length of the interval after the fourth step?
2. **The construction in the general case.** Let ~a~ and ~b~ be two real numbers such that ~a<b~, and let ~f~ be a function that is continuous on $[a\,;b]$ and such that $f(a)\leqslant0\leqslant f(b)$. We want to prove that there is a real number ~c~ in $[a\,;b]$ such that ~f(c)=0~. So the intermediate value theorem is **forbidden** in this proof.

   Let ~a_0=a~ and ~b_0=b~. For every natural number ~n~, let ~m_n~ be the midpoint of $[a_n\,;b_n]$:

   $$m_n=\dfrac{a_n+b_n}{2}$$

   - If $f(m_n)\leqslant0$, we let ~a_{n+1}=m_n~ and ~b_{n+1}=b_n~.
   - Otherwise, we let ~a_{n+1}=a_n~ and ~b_{n+1}=m_n~.

   a. Prove by induction that, for every natural number ~n~, we have both:

      $$a\leqslant a_n\leqslant b_n\leqslant b$$

      $$f(a_n)\leqslant0\leqslant f(b_n)$$

   b. Prove that, for every natural number ~n~:

      $$b_n-a_n=\dfrac{b-a}{2^n}$$

3. **The two sequences have the same limit.**
   a. Prove that the sequence ~(a_n)~ is increasing. Deduce that it converges to a real number ~c~ in the interval $[a\,;b]$.
   b. Using question 2) b), prove that the sequence ~(b_n)~ also converges to ~c~.
4. **Continuity comes into play.**
   a. Find the limits of the sequences ~(f(a_n))~ and ~(f(b_n))~.
   b. Deduce that $f(c)\leqslant0$ and that $f(c)\geqslant0$, then conclude.
5. **Any value.** Let ~f~ be a function that is continuous on $[a\,;b]$ and let ~k~ be a real number between ~f(a)~ and ~f(b)~. We want to prove that there is a real number ~c~ in $[a\,;b]$ such that ~f(c)=k~.
   a. Suppose that $f(a)\leqslant k\leqslant f(b)$. Conclude by applying the previous result to the function ~h~ defined by ~h(x)=f(x)-k~.
   b. Suppose that $f(b)\leqslant k\leqslant f(a)$. Which function ~h~ should we choose now? Conclude.
6. **Where does the proof break down?** We remove one hypothesis, and look for the step that is no longer true.
   a. **Without continuity.** Let ~u~ be the function defined on $[0\,;1]$ by:

      $$u(x)=\begin{cases}-1 & \text{if } x<\dfrac{1}{3}\\ 1 & \text{if } x\geqslant\dfrac{1}{3}\end{cases}$$

      We apply the construction of question 2) to ~u~, with ~a=0~ and ~b=1~. Justify that $a_n<\dfrac{1}{3}\leqslant b_n$ for every natural number ~n~, then find the common limit of the two sequences. Which step of the proof is no longer true?
   b. **With rational numbers only.** A **rational** number is a quotient of two integers, the second one being non-zero. We accept that $\sqrt{2}$ is not rational. We apply the construction to the function ~v~ defined by ~v(x)=x^2-2~, with ~a=1~ and ~b=2~. Prove that all the numbers ~a_n~ and ~b_n~ are rational. What is their limit?
   c. Imagine someone who only knows rational numbers. For this person, does the equation ~v(x)=0~ have a solution between ~1~ and ~2~? Which theorem about sequences, used in question 3), becomes false in their world?
