We know how to work out an average speed. But what is the speed of a ball at one precise instant, when it is speeding up all the time?

At the beginning of the 17th century, Galileo rolls balls down a sloping plank: the motion is slow enough to be measured. To compare durations, he weighs the water that flows out of a container.

Here, the plank is ~2.5~ m long. The ball is released at the top, without a push. After ~t~ seconds, it has travelled ~d(t)=10t^2~ centimetres, with ~t~ in $[0\,;5]$.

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

1. The ball speeds up.
   a. Work out the distance travelled during each of the five seconds. Divide these distances by the first one. What do you notice?
   b. Prove that the function ~d~ is increasing on $[0\,;5]$.
2. The speed at instant ~2~.
   a. Work out the rate of change of ~d~ between ~2~ and ~2+h~ for several numbers ~h~ close to ~0~, positive and negative. What instantaneous speed can we conjecture?
   b. Prove this result by keeping the letter ~h~.
3. The speed at any instant.
   a. Find the instantaneous speed $v(a)$ of the ball at an instant ~a~ in $[0\,;5]$. Is it proportional to ~a~?
   b. After ~5~ s, the ball reaches the bottom of the plank, then rolls on flat ground. We assume that it keeps the speed it had at the bottom. How far does it travel on the ground in ~5~ s? Compare with the length of the plank.
4. The ball launched upwards. The ball is now launched from the bottom of the plank, up the slope. After ~t~ seconds, its distance from the starting point is ~e(t)=60t-10t^2~ centimetres, with ~t~ in $[0\,;6]$. A negative speed means that this distance is decreasing.
   a. Find the instantaneous speed at an instant ~a~. At what instant does the ball stop before rolling back down?
   b. Conjecture the greatest distance reached, then prove that it really is the maximum of ~e~.
