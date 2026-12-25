We are looking for a function ~f~, differentiable on $\mathbb{R}$, such that ~f(0)=1~ and, for every real number ~x~, ~f'(x)=f(x)~. We accept that it exists: it is the exponential function. **Euler's method** builds approximate values of it without any formula: we move forward by small steps ~h~ and, at each step, we replace the curve with its tangent.

1. The idea.
   a. For ~h~ close to ~0~, recall the approximation of ~f(x+h)~ using ~f(x)~ and ~f'(x)~. Deduce that $f(x+h)\approx(1+h)f(x)$.
   b. Let ~x_0=0~, ~y_0=1~ and, for every natural number ~k~, ~x_{k+1}=x_k+h~ and ~y_{k+1}=(1+h)y_k~. What does ~y_k~ represent? What type of sequence is ~(y_k)~? Express ~x_k~ and ~y_k~ in terms of ~k~ and ~h~.
2. We choose the step ~h=0.5~.
   a. Work out the coordinates of the points obtained, from ~x_0=0~ to ~x_4=2~.
   b. Plot these points on a set of axes, then join them with line segments.
   c. Compare ~y_4~ with the value of ~e^2~ given by a calculator. For ~x>0~, is the broken line above or below the curve of the exponential function? Explain in one sentence, using gradients.
3. The function `euler` returns the list of the ~x~-coordinates and the list of the ~y~-coordinates of the points obtained after ~n~ steps ~h~.

   ```python
   def euler(h, n):
       x = 0
       y = 1
       X = [x]
       Y = [y]
       for k in range(n):
           x = .........
           y = .........
           X.append(x)
           Y.append(y)
       return X, Y
   ```

   a. Fill in the dotted gaps. What does `euler(0.5, 4)` return?
   b. Take ~h=1/n~, where ~n~ is a non-zero natural number. Show that the ~y~-coordinate obtained at ~x=1~ is ~(1+1/n)^n~.
   c. Work out this ~y~-coordinate for ~n=10~, ~n=100~ and ~n=1000~, then its distance from ~e~. How does this distance change when ~n~ is multiplied by ~10~?
4. To the left.
   a. Show that, for ~h~ close to ~0~, $f(x-h)\approx(1-h)f(x)$. Deduce that ~(1-1/n)^n~ is an approximate value of ~f(-1)~.
   b. Work out this value for ~n=100~ and compare it with ~1/e~.
   c. Show that $\left(1+\dfrac{1}{n}\right)^n\left(1-\dfrac{1}{n}\right)^n=\left(1-\dfrac{1}{n^2}\right)^n$. Work out this number for ~n=100~ and ~n=1000~. Which property of the exponential function are we getting close to?
