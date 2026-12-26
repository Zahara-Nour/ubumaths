The corollary of the intermediate value theorem guarantees a unique solution; the bisection method locates it by halving the interval at each step and keeping the half where ~f~ changes sign.

1.
   a. ~f'(x)=3x^2+1~. Since ~3x^2>=0~, we have ~f'(x)>=1>0~: ~f~ is strictly increasing on $[0\,;1]$.
   b. ~f(0)=-1~ and ~f(1)=1+1-1=1~.

      - ~f~ is continuous on $[0\,;1]$;
      - ~f~ is strictly increasing on $[0\,;1]$;
      - ~0~ lies between ~f(0)=-1~ and ~f(1)=1~.

      By the corollary of the intermediate value theorem, the equation ~f(x)=0~ has a unique solution ~\alpha~ in $[0\,;1]$.

2.
   a. At each step, we work out ~f(m)~. Since ~f(a)<0~ throughout the algorithm: if ~f(m)>0~, we keep $[a\,;m]$; if ~f(m)<0~, we keep $[m\,;b]$.

      | Step | Interval $[a\,;b]$ | $m$ | $f(m)$ |
      | ----- | --------------- | --- | ------ |
      | 1 | $[0\,;1]$ | $0.5$ | $-0.375$ |
      | 2 | $[0.5\,;1]$ | $0.75$ | $\approx0.172$ |
      | 3 | $[0.5\,;0.75]$ | $0.625$ | $\approx-0.131$ |
      | 4 | $[0.625\,;0.75]$ | $0.6875$ | $\approx0.012$ |

      After step 3, the width is ~0.125~, still greater than ~0.1~. At step 4, ~f(0.6875)>0~: we keep $[0.625\,;0.6875]$, of width ~0.0625~, less than ~0.1~: we stop.

   b. ~0.625<\alpha<0.6875~.

3.
   a. We keep $[a\,;m]$ when ~f(a)~ and ~f(m)~ have opposite signs or ~f(m)=0~, that is when their product is negative or zero:

      ```python
      def f(x):
          return x**3 + x - 1

      def dichotomie(a, b, e):
          while b - a > e:
              m = (a + b) / 2
              if f(a) * f(m) <= 0:
                  b = m
              else:
                  a = m
          return a, b
      ```

   b. The loop repeats the steps of the table in question 2): `dichotomie(0, 1, 0.1)` returns `(0.625, 0.6875)`.

4.
   a. The starting interval $[0\,;1]$ has width ~1~; each step divides it by ~2~. After ~n~ steps, the width is ~1/2^n~.
   b. We look for the smallest integer ~n~ such that ~1/2^n<=10^{-3}~, that is ~2^n>=1000~. Now ~2^9=512~ and ~2^{10}=1024~: **~10~ steps** are needed.
