In 1638, in his *Discourses*, Galileo described how bodies fall: in equal times, the speed increases by equal amounts. He had first believed that the speed was proportional to the distance travelled, then he gave up this idea. We have a tool that he did not have: antiderivatives.

Times are in seconds (s), distances in metres (m), speeds in m/s and accelerations in m/s².

- Speed is the derivative of the distance travelled.
- Acceleration is the derivative of speed. An acceleration of ~2~ m/s² means that the speed increases by ~2~ m/s every second; if the acceleration is negative, the speed decreases.
- To convert: ~1~ m/s is ~3.6~ km/h.

We ignore the effect of the air. A falling stone then has a constant acceleration of ~9.8~ m/s².

1. The right law. We drop a stone from rest at time ~t=0~. Let ~v(t)~ be its speed and ~d(t)~ the distance it has travelled. So ~v(0)=0~ and ~d(0)=0~.
   a. Write down the equality satisfied by $v'(t)$, then find ~v(t)~.
   b. Deduce ~d(t)~.
   c. At each step, a single initial condition was enough to find the function. Which property of antiderivatives explains this?
   d. Galileo's rule. Show that, for any time ~T>0~, $d(T)=T\times\dfrac{v(T)}{2}$. Interpret this equality using a body that always moves at the same speed. Calculate ~v(3)~ and ~d(3)~.
2. The wrong track. We now assume that the speed is proportional to the distance travelled. Let ~f(t)~ be the distance that the stone would travel according to this law: $f'(t)=k\,f(t)$, where ~k~ is a strictly positive real number.
   a. Find all the functions ~f~ defined on $[0\,;+\infty[$ that satisfy this differential equation.
   b. We drop the stone at ~t=0~, so ~f(0)=0~. What is ~f(t)~? What would the stone do?
   c. We help the stone: it has already travelled ~1~ cm at ~t=0~, so ~f(0)=0.01~. We take ~k=2~. After how long has it travelled ~1~ m? How long does it then take to go from ~1~ m to ~100~ m?
   d. With the law of question 1), how long does a stone take to travel ~1~ m? Conclude.
3. The thrown stone. From the edge of a cliff, ~29.4~ m above the sea, we throw a stone vertically. Let ~z(t)~ be its height above the sea and ~w(t)~ its velocity, positive when the stone is going up and negative when it is going down. We have $z'(t)=w(t)$ and $w'(t)=-9.8$ until the stone reaches the sea.
   a. We throw the stone upwards at ~24.5~ m/s, so ~w(0)=24.5~. Find ~w(t)~, then ~z(t)~.
   b. At what time is the stone at its highest? At what height?
   c. At what time does it reach the sea? You may take out the factor ~-4.9~ in ~z(t)~. What is its speed then, in m/s and in km/h?
   d. Let $Q(t)=w(t)^2+19.6\,z(t)$. Using only $w'(t)=-9.8$ and $z'(t)=w(t)$, show that the function ~Q~ is constant. Calculate this constant at time ~0~ and find the speed on reaching the sea again.
   e. We now throw the stone downwards at ~24.5~ m/s, so ~w(0)=-24.5~. Without calculating ~z(t)~, find its speed when it reaches the sea. How long does the fall last?
4. Braking. A car is moving at the speed ~u_0~, in m/s. At ~t=0~, it starts to brake with a constant acceleration of ~-7~ m/s². Let ~u(t)~ be its speed and ~p(t)~ the distance travelled since it started to brake, until it stops.
   a. Find ~u(t)~, then ~p(t)~, in terms of ~t~ and ~u_0~.
   b. Express in terms of ~u_0~ the braking time, then the braking distance. Calculate these two numbers for ~u_0=14~, then for ~u_0=28~. What happens to the braking distance when the speed doubles?
   c. Show that $u(t)^2+14\,p(t)$ is constant while the car is braking. What is this constant?
   d. Two cars start to brake at the same place, one at ~14~ m/s, the other at ~20~ m/s. What is the speed of the second car, in km/h, at the place where the first one stops? Comment.
5. A decreasing acceleration. A stationary car sets off at ~t=0~. Let ~g(t)~ be its speed and ~h(t)~ the distance travelled. Its acceleration decreases over time: $g'(t)=6\,e^{-0.2t}$.
   a. Find ~g(t)~, then ~h(t)~, for ~t>=0~.
   b. Determine whether ~g~ is increasing or decreasing, and find its limit at $+\infty$. Interpret. Is the limiting speed reached?
   c. Calculate the speed and the distance travelled after ~10~ s. What would they be if the acceleration stayed equal to ~6~ m/s²?
   d. After how long does the car reach ~90~% of its limiting speed?
   e. Show that ~g~ is a solution of the differential equation $y'=-0.2y+6$, where the unknown ~y~ is a function of the variable ~t~. What is the constant solution of this equation? What does it represent for the car? How does the acceleration depend on the speed?
