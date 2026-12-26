We replace the curve with its tangent over small steps: each ~y~-coordinate is then the previous one multiplied by ~1+h~. This gives a geometric sequence.

1.
   a. For ~h~ close to ~0~, the linear approximation gives $f(x+h)\approx f(x)+hf'(x)$. Since ~f'(x)=f(x)~:

      $$\begin{align*} f(x+h) &\approx f(x)+hf(x) \\ &\approx(1+h)f(x) \end{align*}$$

   b. We have ~y_0=1=f(0)~. At each step, the ~x~-coordinate increases by ~h~ and the ~y~-coordinate is multiplied by ~1+h~, as in question a). So **~y_k~ is an approximate value of ~f(x_k)~**.

      The sequence ~(y_k)~ is geometric with common ratio ~1+h~ and first term ~1~: **~y_k=(1+h)^k~**. The sequence ~(x_k)~ is arithmetic with common difference ~h~ and first term ~0~: **~x_k=kh~**.

2.
   a. With ~h=0.5~, we multiply each ~y~-coordinate by ~1.5~:

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $x_k$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
      | $y_k$ | $1$ | $1.5$ | $2.25$ | $3.375$ | $5.0625$ |

   b. The broken line is in blue; the curve of the exponential function, in red, is used in question c).

      ```courbe
      x: 0 ; 2.4
      y: 0 ; 8
      grille: 0.5 ; 1
      f(x) = e^x   rouge   nom=\mathcal{C}
      données: (0 ; 1) ; (0.5 ; 1.5) ; (1 ; 2.25) ; (1.5 ; 3.375) ; (2 ; 5.0625)   bleu
      taille: moyenne
      description: Euler's broken line with step 0.5, in blue, passes through (0 ; 1), (0.5 ; 1.5), (1 ; 2.25), (1.5 ; 3.375) and (2 ; 5.0625); it stays below the curve of the exponential function, in red.
      ```

   c. A calculator gives $e^2\approx7.389$, whereas ~y_4=5.0625~: the approximate value is much too small. **The broken line is below the curve**: each segment keeps the gradient of the start of the step, whereas the curve rises faster and faster, and the delay builds up.

3.
   a. At each step, the ~x~-coordinate increases by ~h~ and the ~y~-coordinate is multiplied by ~1+h~.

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

      `euler(0.5, 4)` returns the two rows of the table of question 2) a): the ~x~-coordinates ~0~; ~0.5~; ~1~; ~1.5~; ~2~ and the ~y~-coordinates ~1~; ~1.5~; ~2.25~; ~3.375~; ~5.0625~.

   b. With ~h=1/n~, we have ~x_n=n*1/n=1~: the ~x~-coordinate ~1~ is reached after ~n~ steps. The corresponding ~y~-coordinate is ~y_n=(1+h)^n=(1+1/n)^n~.

   c. We round the values, obtained for example with `euler(0.01, 100)` for ~n=100~; $e\approx2.7183$.

      | $n$ | $10$ | $100$ | $1000$ |
      | --- | --- | --- | --- |
      | $y_n$ | $2.5937$ | $2.7048$ | $2.7169$ |
      | $e-y_n$ | $0.1245$ | $0.0135$ | $0.0014$ |

      **When ~n~ is multiplied by ~10~, the distance from ~e~ is roughly divided by ~10~.**

4.
   a. We replace ~h~ with ~-h~ in the approximation of question 1) a): $f(x-h)\approx(1-h)f(x)$. So moving back by one step ~h~ means multiplying the ~y~-coordinate by ~1-h~. Starting from ~f(0)=1~ and moving back by ~n~ steps ~1/n~, we reach ~x=-1~ with the ~y~-coordinate ~(1-1/n)^n~: it is an approximate value of ~f(-1)~.

   b. For ~n=100~, $0.99^{100}\approx0.3660$. Now $\dfrac{1}{e}\approx0.3679$: the difference is about ~0.002~. We get the same value with `euler(-0.01, 100)`.

   c. The product of two powers with the same exponent ~n~ is the ~n~th power of the product:

      $$\begin{align*} \left(1+\dfrac{1}{n}\right)^n\left(1-\dfrac{1}{n}\right)^n &= \left(\left(1+\dfrac{1}{n}\right)\left(1-\dfrac{1}{n}\right)\right)^n \\ &= \left(1-\dfrac{1}{n^2}\right)^n \end{align*}$$

      We find about ~0.990~ for ~n=100~ and ~0.999~ for ~n=1000~. This product seems to get closer and closer to ~1~: **we recognise the property $\exp(1)\exp(-1)=1$**.
