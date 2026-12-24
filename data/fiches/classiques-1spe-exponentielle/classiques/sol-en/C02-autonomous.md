We replace the curve with its tangent over small steps: each ~y~-coordinate is then the previous one multiplied by ~1+h~. This gives a geometric sequence.

1. For ~h~ close to ~0~, the linear approximation gives $f(x+h)\approx f(x)+hf'(x)$. Since ~f'(x)=f(x)~, we have $f(x+h)\approx(1+h)f(x)$. So at each step, the ~y~-coordinate is multiplied by ~1+h~: **~y_{k+1}=(1+h)y_k~**. The sequence ~(y_k)~ is geometric with common ratio ~1+h~ and ~y_0=f(0)=1~, so **~y_k=(1+h)^k~**.

2. With ~h=0.5~, we multiply each ~y~-coordinate by ~1.5~:

   | $x_k$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
   | --- | --- | --- | --- | --- | --- |
   | $y_k$ | $1$ | $1.5$ | $2.25$ | $3.375$ | $5.0625$ |

   The broken line is in blue, the curve of the exponential function in red.

   ```courbe
   x: 0 ; 2.4
   y: 0 ; 8
   grille: 0.5 ; 1
   f(x) = e^x   rouge   nom=\mathcal{C}
   données: (0 ; 1) ; (0.5 ; 1.5) ; (1 ; 2.25) ; (1.5 ; 3.375) ; (2 ; 5.0625)   bleu
   taille: moyenne
   description: Euler's broken line with step 0.5, in blue, passes through (0 ; 1), (0.5 ; 1.5), (1 ; 2.25), (1.5 ; 3.375) and (2 ; 5.0625); it stays below the curve of the exponential function, in red.
   ```

   **The broken line is below the curve**: each segment keeps the gradient of the start of the step, whereas the curve rises faster and faster, and the delay builds up. At ~x=2~, we get ~5.0625~ instead of $e^2\approx7.389$.

3. At each step, the ~x~-coordinate increases by ~h~ and the ~y~-coordinate is multiplied by ~1+h~.

   ```python
   def euler(h, n):
       x = 0
       y = 1
       X = [x]
       Y = [y]
       for k in range(n):
           x = x + h
           y = (1 + h) * y
           X.append(x)
           Y.append(y)
       return X, Y
   ```

   With ~h=1/n~, the ~x~-coordinate ~1~ is reached after ~n~ steps, and the ~y~-coordinate is then **~(1+1/n)^n~**: this is the approximate value of ~e~. We round; $e\approx2.7183$.

   | $n$ | $10$ | $100$ | $1000$ |
   | --- | --- | --- | --- |
   | $y_n$ | $2.5937$ | $2.7048$ | $2.7169$ |
   | $e-y_n$ | $0.1245$ | $0.0135$ | $0.0014$ |

   **When ~n~ is multiplied by ~10~, the distance from ~e~ is roughly divided by ~10~.**

4. We move back: replacing ~h~ with ~-h~, we have $f(x-h)\approx(1-h)f(x)$. Starting from ~f(0)=1~ and moving back by ~n~ steps ~1/n~, we get $f(-1)\approx\left(1-\dfrac{1}{n}\right)^n$. For ~n=100~, we find $0.99^{100}\approx0.3660$, with `euler(-0.01, 100)` for example; now $\dfrac{1}{e}\approx0.3679$.

   The product of the two approximate values is:

   $$\begin{align*} \left(1+\dfrac{1}{n}\right)^n\left(1-\dfrac{1}{n}\right)^n &= \left(\left(1+\dfrac{1}{n}\right)\left(1-\dfrac{1}{n}\right)\right)^n \\ &= \left(1-\dfrac{1}{n^2}\right)^n \end{align*}$$

   It is about ~0.990~ for ~n=100~ and ~0.999~ for ~n=1000~. It seems to get closer and closer to ~1~: **we recognise the property $\exp(1)\exp(-1)=1$**.
