We know how to work out an average speed. But what is the speed of a ball at one precise instant, when it is speeding up all the time?

At the beginning of the 17th century, Galileo rolls balls down a sloping plank: the motion is slow enough to be measured. To compare durations, he weighs the water that flows out of a container.

Here, the plank is ~2.5~ m long. The ball is released at the top, without a push. After ~t~ seconds, it has travelled ~d(t)=10t^2~ centimetres, with ~t~ in $[0\,;5]$.

1. Galileo's measurements.
   a. Work out the distances travelled after ~0~, ~1~, ~2~, ~3~, ~4~ and ~5~ seconds.
   b. How far does the ball travel during the first second? During the second one? And during each of the next three? Divide these five distances by the first one. Which numbers do you recognise?
   c. Let ~a~ and ~b~ be two instants, with $0\leqslant a<b\leqslant5$. Show that $d(b)-d(a)=10(b-a)(b+a)$. Deduce whether ~d~ is increasing or decreasing.
2. The speed at instant ~2~.

   **A new tool: the speed at a given instant.** An average speed is a distance divided by a duration. At one precise instant, the distance travelled is zero and so is the duration: we cannot divide by zero. The idea is to work out average speeds over shorter and shorter durations.

   *Example, with another motion.* After ~t~ seconds, a remote-controlled car has travelled ~p(t)=3t^2~ metres. We want its speed at instant ~1~. First we work out its average speed between instants ~1~ and ~1.5~. Since ~p(1)=3~ and ~p(1.5)=6.75~, we have:

   $$\dfrac{6.75-3}{1.5-1}=\dfrac{3.75}{0.5}=7.5$$

   The average speed is ~7.5~ m/s. We do the same between instants ~1~ and ~1+h~, with ~h~ closer and closer to ~0~. If ~h~ is negative, instant ~1+h~ comes before instant ~1~, and the same quotient works. For example, for ~h=-0.1~:

   $$\dfrac{p(0.9)-p(1)}{-0.1}=\dfrac{2.43-3}{-0.1}=5.7$$

   | $h$ | $0.5$ | $0.1$ | $0.01$ | $-0.01$ | $-0.1$ |
   | --- | --- | --- | --- | --- | --- |
   | speed | $7.5$ | $6.3$ | $6.03$ | $5.97$ | $5.7$ |

   These average speeds, in m/s, seem to get close to ~6~. We check this by keeping the letter ~h~, which stands for a non-zero number:

   $$\begin{align*} p(1+h)-p(1) &= 3(1+h)^2-3 \\ &= 3(1+2h+h^2)-3 \\ &= 6h+3h^2 \\ &= h(6+3h) \end{align*}$$

   We divide by ~h~: the average speed is ~6+3h~. When ~h~ gets close to ~0~, the number ~3h~ also gets close to ~0~, and ~6+3h~ gets close to ~6~. We say that the speed at instant ~1~ is ~6~ m/s.

   *The words.* Let ~f~ be a function, ~a~ a number and ~h~ a non-zero number. The **rate of change** of ~f~ between ~a~ and ~a+h~ is the quotient:

   $$\dfrac{f(a+h)-f(a)}{h}$$

   If this rate gets close to a fixed number when ~h~ gets close to ~0~, that number is called the **derivative** of ~f~ at ~a~. When ~f~ gives a distance as a function of time, the rate of change is an average speed, and the derivative is the **instantaneous speed** at instant ~a~. In the example, the derivative of ~p~ at ~1~ is ~6~.

   a. Go back to the ball, with ~d(t)=10t^2~. Work out the rate of change of ~d~ between ~2~ and ~2+h~ for ~h=1~, ~h=0.1~ and ~h=0.01~, then for ~h=-1~, ~h=-0.1~ and ~h=-0.01~.
   b. Show that, for every non-zero number ~h~, this rate is equal to ~40+10h~.
   c. Deduce the instantaneous speed of the ball at instant ~2~, in cm/s.
3. The speed at any instant. Let ~a~ be an instant in $[0\,;5]$.
   a. Show that, for ~h~ non-zero, the rate of change of ~d~ between ~a~ and ~a+h~ is equal to ~20a+10h~.
   b. Deduce the instantaneous speed $v(a)$ at instant ~a~. When the rolling time doubles, what happens to this speed?
   c. After ~5~ s, the ball reaches the bottom of the plank, then rolls on flat ground. We assume that it keeps the speed it had at the bottom. Give this speed in cm/s, then in km/h. How far does the ball travel on the ground in ~5~ s? Compare with the length of the plank.
4. On the graph. We draw the curve of ~d~ on a coordinate grid.

   *Reminder.* The line through two points of the curve, with first coordinates ~a~ and ~b~, has slope $\dfrac{d(b)-d(a)}{b-a}$.

   a. Let ~h~ be a non-zero number. Explain why the rate of change of ~d~ between ~2~ and ~2+h~ is the slope of a line. Which points does this line pass through?
   b. When ~h~ gets close to ~0~, this slope gets close to ~40~. So we consider the line with slope ~40~ that passes through the point $(2\,;40)$. Show that it represents the linear function $t\mapsto40t-40$.
   c. Show that $d(t)-(40t-40)=10(t-2)^2$. Deduce that the curve is never below this line, and that it touches it at one point only. This line is called the **tangent** to the curve at the point with first coordinate ~2~.
5. The ball launched upwards. The ball is now launched from the bottom of the plank, up the slope. After ~t~ seconds, its distance from the starting point is ~e(t)=60t-10t^2~ centimetres, with ~t~ in $[0\,;6]$. A negative speed means that this distance is decreasing.
   a. Show that, for ~h~ non-zero, the rate of change of ~e~ between ~a~ and ~a+h~ is equal to ~60-20a-10h~. Deduce the instantaneous speed at instant ~a~.
   b. At what instant is this speed zero? When is it positive? When is it negative? Describe the motion of the ball.
   c. Show that $e(t)=90-10(t-3)^2$. Deduce the greatest distance reached and the instant when it is reached. What is the speed at that instant?
