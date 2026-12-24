We study a function to compare ~e^x~ and ~1+x~. By choosing ~x~ well, we place ~e~ between two expressions that contain ~u_n~.

1.
   a. With a single payment, the capital doubles: ~u_1=1+1=2~. With two payments, it increases twice by half of its value: ~u_2=1.5*1.5=2.25~.

      In general, increasing by the fraction ~1/n~ means multiplying by ~1+1/n~. We start from €~1~ and multiply ~n~ times: **~u_n=(1+1/n)^n~**.

   b. $u_{12}\approx2.6130$ and $u_{365}\approx2.7146$. More frequent payments earn more, but the gain becomes very small: going from ~12~ to ~365~ payments earns only about ~10~ cents. The capital seems to get closer and closer to a number near ~2.72~.

2.
   a. ~f'(x)=e^x-1~. The exponential function is strictly increasing and ~e^0=1~, so ~f'(x)~ is strictly negative for ~x<0~, zero at ~0~ and strictly positive for ~x>0~.

      ```variation
      variable: x
      domain: -inf, 0, +inf

      sign: f'(x)
        -inf,0: -
        0: z
        0,+inf: +

      variation: f(x)
        0: 0, bottom
      ```

      **The minimum of ~f~ is ~f(0)=e^0-1-0=0~**, reached only at ~0~.

   b. For every real number ~x~, ~f(x)>=0~, so **~e^x>=1+x~**. Equality holds only if ~f(x)=0~, that is, for ~x=0~.

      The tangent to the curve of the exponential function at the point where ~x=0~ has equation ~y=e^0+e^0*x~, that is ~y=1+x~. **So the curve is above this tangent**, and only touches it at the point of contact.

      ```courbe
      x: -3 ; 2
      y: -2 ; 6
      grille: 1
      f(x) = e^x   rouge   nom=\mathcal{C}
      g(x) = x+1   bleu pointillé   nom=\mathcal{T}
      description: The curve of the exponential function, in red, is above its tangent at the point (0 ; 1), in dashed blue, with equation y = x + 1.
      ```

3.
   a. The number ~1/n~ is not zero, so the inequality is strict: $1+\dfrac{1}{n}<e^{\frac{1}{n}}$. Both sides are positive; we raise them to the power ~n~:

      $$\left(1+\dfrac{1}{n}\right)^n<\left(e^{\frac{1}{n}}\right)^n=e$$

      So **~u_n<e~**.

   b. The number $-\dfrac{1}{n+1}$ is not zero, so:

      $$e^{-\frac{1}{n+1}}>1-\dfrac{1}{n+1}=\dfrac{n}{n+1}$$

      Both sides are strictly positive. When we take reciprocals, the order is reversed:

      $$e^{\frac{1}{n+1}}<\dfrac{n+1}{n}=1+\dfrac{1}{n}$$

      We raise to the power ~n+1~: $e<\left(1+\dfrac{1}{n}\right)^{n+1}$. Finally, $\left(1+\dfrac{1}{n}\right)^{n+1}=\left(1+\dfrac{1}{n}\right)^n\left(1+\dfrac{1}{n}\right)$, so **$e<u_n\left(1+\dfrac{1}{n}\right)$**.

4.
   a. For ~n=5~, we get ~e<1.2^6~. Now ~1.2^6=2.985984~, so **~e<3~**.

   b. From question 3) a), ~e-u_n>0~. From question 3) b), $e<u_n+\dfrac{u_n}{n}$, so $e-u_n<\dfrac{u_n}{n}$. Finally, ~u_n<e<3~, so $\dfrac{u_n}{n}<\dfrac{3}{n}$. Hence **$0<e-u_n<\dfrac{3}{n}$**.

   c. For ~n=365~, the distance is less than $\dfrac{3}{365}\approx0.0082$ euros: less than one cent. **We do not become rich**: even with interest paid every second, the capital remains less than ~e~ euros, that is, less than €~2.72~. These bounds also show that ~u_n~ is as close to ~e~ as we like, provided that ~n~ is large enough.

5.
   a. For ~k~ from ~1~ to ~6~, the values displayed increase and seem to get closer and closer to $e\approx2.718282$:

      | $k$ | $1$ | $2$ | $3$ | $6$ |
      | --- | --- | --- | --- | --- |
      | $u_n$ | $2.59374$ | $2.70481$ | $2.71692$ | $2.71828$ |

   b. For ~k=15~, the computer displays about ~3.035~; for ~k=16~, it displays `1.0`. The first result is greater than ~e~, which question 3) a) forbids. The second is more than ~1~ away from ~e~, whereas the distance must be less than $\dfrac{3}{10^{16}}$. **So both results are wrong.** Looking closely, the values displayed are already greater than ~e~, by a tiny amount, from ~k=9~ onwards.

   c. For ~k=16~, the number $1+10^{-16}$ is written with ~17~ significant figures. The computer only keeps about ~16~: it rounds this number to ~1~, and ~1~ raised to any power gives ~1~. For ~k=15~, the number $1+10^{-15}$ is also badly rounded, and the power amplifies this small error. **It is the proof that allows us to judge the calculation, and not the other way round.**

6.
   a. The number ~x/n~ is strictly positive, so question 2) b) gives $1+\dfrac{x}{n}<e^{\frac{x}{n}}$. Both sides are positive; we raise them to the power ~n~:

      $$\left(1+\dfrac{x}{n}\right)^n<\left(e^{\frac{x}{n}}\right)^n=e^x$$

   b. For ~x=0.03~, a single payment gives €~1.03~. With more frequent payments, the capital remains less than $e^{0.03}\approx1.03045$ euros. So the extra gain is less than €~0.0005~, that is, **at most ~0.05~ cents per euro invested**.
