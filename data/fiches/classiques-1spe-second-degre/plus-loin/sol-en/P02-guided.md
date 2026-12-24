Writing the unknown as a sum ~u+v~ gives us extra freedom: we choose the product ~uv~ so that the equation becomes simpler.

1.
   a. We first expand the square, then multiply by ~u+v~:

      $$\begin{align*} &(u+v)^3 \\ &= (u^2+2uv+v^2)(u+v) \\ &= u^3+u^2v+2u^2v+2uv^2+uv^2+v^3 \\ &= u^3+3u^2v+3uv^2+v^3 \\ &= u^3+v^3+3uv(u+v) \end{align*}$$

   b. Let ~x=u+v~. The previous equality becomes $x^3=u^3+v^3+3uv\times x$. We replace ~u^3+v^3~ by ~-q~ and ~3uv~ by ~-p~:

      $$x^3=-q-px$$

      So ~x^3+px+q=0~: **the number ~u+v~ is a solution of the equation**.

2.
   a. Here ~p=6~ and ~q=-20~. So we look for ~u~ and ~v~ such that ~3uv=-6~ and ~u^3+v^3=20~, that is:

      $$\begin{align*} uv &= -2 \\ u^3+v^3 &= 20 \end{align*}$$

      Cubing ~uv=-2~ gives $u^3v^3=(uv)^3=(-2)^3=-8$.

   b. The numbers ~u^3~ and ~v^3~ have sum ~20~ and product ~-8~. By tool 2, they are the solutions of ~X^2-20X-8=0~.

      The discriminant is $\Delta=(-20)^2-4\times1\times(-8)=432$. It is strictly positive and $\sqrt{432}=\sqrt{144\times3}=12\sqrt{3}$. The solutions are:

      $$\begin{align*} \dfrac{20+12\sqrt{3}}{2} &= 10+6\sqrt{3} \\ \dfrac{20-12\sqrt{3}}{2} &= 10-6\sqrt{3} \end{align*}$$

   c. By definition of the cube root, $u^3=10+6\sqrt{3}$ and $v^3=10-6\sqrt{3}$, so $u^3+v^3=20$.

      For ~uv~, we use the product rule, then the identity $(A+B)(A-B)=A^2-B^2$:

      $$\begin{align*} uv &= \sqrt[3]{\left(10+6\sqrt{3}\right)\left(10-6\sqrt{3}\right)} \\ &= \sqrt[3]{100-108} \\ &= \sqrt[3]{-8} \\ &= -2 \end{align*}$$

      So ~3uv=-6=-p~ and ~u^3+v^3=20=-q~. By question 1) b), **the number ~u+v~ is a solution of the equation**:

      $$x=\sqrt[3]{10+6\sqrt{3}}+\sqrt[3]{10-6\sqrt{3}}$$

3.
   a. We work out the square, then the cube:

      $$\begin{align*} \left(1+\sqrt{3}\right)^2 &= 1+2\sqrt{3}+3=4+2\sqrt{3} \\ \left(1+\sqrt{3}\right)^3 &= \left(4+2\sqrt{3}\right)\left(1+\sqrt{3}\right) \\ &= 4+4\sqrt{3}+2\sqrt{3}+6 \\ &= 10+6\sqrt{3} \end{align*}$$

      In the same way:

      $$\begin{align*} \left(1-\sqrt{3}\right)^2 &= 1-2\sqrt{3}+3=4-2\sqrt{3} \\ \left(1-\sqrt{3}\right)^3 &= \left(4-2\sqrt{3}\right)\left(1-\sqrt{3}\right) \\ &= 4-4\sqrt{3}-2\sqrt{3}+6 \\ &= 10-6\sqrt{3} \end{align*}$$

      The cube of $1+\sqrt{3}$ is $10+6\sqrt{3}$, so $1+\sqrt{3}$ is its cube root. In the same way, $\sqrt[3]{10-6\sqrt{3}}=1-\sqrt{3}$. So the solution can be written:

      $$x=\left(1+\sqrt{3}\right)+\left(1-\sqrt{3}\right)=2$$

      **The solution we found is simply ~2~.** We check: ~2^3+6*2-20=8+12-20=0~.

   b. We expand the right-hand side:

      $$\begin{align*} &(x-2)(x^2+2x+10) \\ &= x^3+2x^2+10x-2x^2-4x-20 \\ &= x^3+6x-20 \end{align*}$$

      So the equation can be written $(x-2)(x^2+2x+10)=0$, that is ~x=2~ or ~x^2+2x+10=0~. The discriminant of ~x^2+2x+10~ is $2^2-4\times1\times10=-36$. It is strictly negative: this quadratic equation has no real solution.

      **The equation ~x^3+6x-20=0~ has no real solution other than ~2~.**

4.
   a. Here ~p=3~ and ~q=-2~. We look for ~u~ and ~v~ such that ~3uv=-3~ and ~u^3+v^3=2~, that is ~uv=-1~ and ~u^3+v^3=2~. Then $u^3v^3=(-1)^3=-1$.

      So the numbers ~u^3~ and ~v^3~ are the solutions of ~X^2-2X-1=0~. The discriminant is $\Delta=(-2)^2-4\times1\times(-1)=8$ and $\sqrt{8}=2\sqrt{2}$. The solutions are:

      $$\begin{align*} \dfrac{2+2\sqrt{2}}{2} &= 1+\sqrt{2} \\ \dfrac{2-2\sqrt{2}}{2} &= 1-\sqrt{2} \end{align*}$$

      Let $u=\sqrt[3]{1+\sqrt{2}}$ and $v=\sqrt[3]{1-\sqrt{2}}$. Then ~u^3+v^3=2~ and:

      $$uv=\sqrt[3]{\left(1+\sqrt{2}\right)\left(1-\sqrt{2}\right)}=\sqrt[3]{1-2}=-1$$

      Both conditions are satisfied. By question 1) b), **a solution of the equation is**:

      $$x=\sqrt[3]{1+\sqrt{2}}+\sqrt[3]{1-\sqrt{2}}$$

   b. With a calculator:

      $$\begin{align*} \sqrt[3]{1+\sqrt{2}} &\approx 1.3415 \\ \sqrt[3]{1-\sqrt{2}} &\approx -0.7454 \end{align*}$$

      So **$x\approx0.596$**. We check by working out ~x^3+3x-2~ for two values on either side of the solution:

      $$\begin{align*} 0.596^3+3\times0.596-2 &\approx -0.0003 \\ 0.597^3+3\times0.597-2 &\approx 0.0038 \end{align*}$$

      Both results are very close to ~0~ and the first one is closer: the value $0.596$ is suitable.

5.
   a. The equality in question 1) a), with ~u=y~ and ~v=-1~, gives:

      $$\begin{align*} (y-1)^3 &= y^3+(-1)^3+3\times y\times(-1)\times(y-1) \\ &= y^3-1-3y^2+3y \\ &= y^3-3y^2+3y-1 \end{align*}$$

      We replace ~x~ by ~y-1~ in the other terms:

      $$\begin{align*} 3x^2 &= 3(y^2-2y+1)=3y^2-6y+3 \\ 9x-13 &= 9y-9-13=9y-22 \end{align*}$$

      We add these three results. The terms in ~y^2~ cancel out:

      $$\begin{align*} &x^3+3x^2+9x-13 \\ &= y^3+(3-6+9)y-1+3-22 \\ &= y^3+6y-20 \end{align*}$$

      So, if ~x~ is a solution of ~x^3+3x^2+9x-13=0~, then ~y~ is a solution of ~y^3+6y-20=0~, and conversely.

   b. By question 3) b), the only real solution of ~y^3+6y-20=0~ is ~y=2~. Since ~x=y-1~, **the only real solution of the equation ~x^3+3x^2+9x-13=0~ is ~x=1~**.

      We check: ~1+3+9-13=0~.

6.
   a. Here ~p=-15~ and ~q=-4~. We look for ~u~ and ~v~ such that ~3uv=15~ and ~u^3+v^3=4~, that is ~uv=5~ and ~u^3+v^3=4~. Then ~u^3*v^3=5^3=125~.

      The numbers ~u^3~ and ~v^3~ should be the solutions of **~X^2-4X+125=0~**. The discriminant is $\Delta=(-4)^2-4\times1\times125=-484$. It is strictly negative: **this equation has no real solution**.

   b. We work out ~4^3-15*4-4=64-60-4=0~: **~4~ is indeed a solution**.

      The method is stuck because no real numbers ~u~ and ~v~ satisfy both conditions, not because the equation has no solution. **So, with real numbers only, the method does not always find a solution, even when there is a very simple one.**
