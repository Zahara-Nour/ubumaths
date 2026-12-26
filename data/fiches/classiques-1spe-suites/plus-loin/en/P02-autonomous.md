**Heron's method**, named after Heron of Alexandria, gives approximations of $\sqrt{2}$ using simple fractions. We start with a rectangle of area ~2~, with sides ~2~ and ~1~. At each step, we replace it by a rectangle of the same area, one side of which is the mean of the two previous sides. This gives the sequence ~(u_n)~ defined by ~u_0=2~ and, for every natural number ~n~:

$$u_{n+1}=\dfrac{1}{2}\left(u_n+\dfrac{2}{u_n}\right)$$

Source: Heron of Alexandria, Metrica, Book I.

All its terms are strictly positive.

We **assume** the following theorem, proved in the final year: if a sequence is decreasing and all its terms stay greater than some fixed number, then it **converges**, meaning that its terms get as close as we like to a certain number, called its limit.

1. Work out ~u_1~, ~u_2~ and ~u_3~ as fractions in their simplest form.
2. Factorise $u_{n+1}-\sqrt{2}$ so that $(u_n-\sqrt{2})^2$ appears. Deduce that $u_n>\sqrt{2}$ for every natural number ~n~, then that the sequence ~(u_n)~ converges.
3. Let $e_n=u_n-\sqrt{2}$. Prove that $0<e_{n+1}<\dfrac{e_n^2}{2}$. Deduce the limit of the sequence ~(u_n)~, and explain why the number of correct decimal places roughly doubles at each step.
4. Write a Python function `heron(n)` that returns an approximation of ~u_n~. How many decimal places of $\sqrt{2}\approx1.414213562373$ does `heron(4)` give?
