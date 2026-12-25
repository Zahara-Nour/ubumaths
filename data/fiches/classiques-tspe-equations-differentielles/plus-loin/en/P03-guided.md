In the 1920s, the mathematician Vito Volterra studied the fish of the Adriatic Sea. During the First World War, there was less fishing; yet the share of predators (sharks, rays) in the catches increased. Why? To answer, he wrote equations that Alfred Lotka had found independently.

**The model.** At time ~t~, in years, $x(t)$ is the total mass of the prey and $y(t)$ is that of the predators, in thousands of tonnes. The functions ~x~ and ~y~ are differentiable on $[0\,;+\infty[$, with strictly positive values, and for every $t\geqslant0$:

$$x'(t)=x(t)\left(2-y(t)\right)$$

$$y'(t)=y(t)\left(x(t)-3\right)$$

**A system.** There are two unknown functions, ~x~ and ~y~. Each one appears in both equations: we cannot look for one without the other. This is called a **system** of differential equations; a solution is a pair of functions. Here, no simple formula gives $x(t)$ and $y(t)$. We shall nevertheless obtain precise results, without solving.

To follow both populations at once, we plot the point with coordinates $\left(x(t)\,;y(t)\right)$. As time passes, this point moves.

1. **One species alone.**
   a. With no predators, the first equation becomes $x'=2x$. Give all its solutions. What happens to the prey if $x(0)>0$?
   b. With no prey, what does the second equation become? Give all its solutions. What happens to the predators?
2. **The equilibrium and the four zones.**
   a. Find the only pair of **constant**, strictly positive functions that is a solution of the system. It is called the equilibrium.
   b. The lines with equations ~x=3~ and ~y=2~ divide the plane into four zones. In each zone, say whether the prey increase or decrease, and likewise for the predators.
   c. The point starts in the zone where ~x>3~ and ~y<2~. In what order can it go through the zones? Describe what happens to the two species.
3. **A quantity that does not change.** For every $t\geqslant0$, let:

   $$H(t)=x(t)-3\ln(x(t))+y(t)-2\ln(y(t))$$

   Prove that the function ~H~ is constant.
4. **Neither species dies out.** Suppose that $x(0)=3$ and $y(0)=1$. On $]0\,;+\infty[$, let $g(u)=u-3\ln(u)$ and $h(u)=u-2\ln(u)$, so that $H(t)=g(x(t))+h(y(t))$.
   a. Calculate the exact value of $H(t)$.
   b. Prove that ~g~ has a minimum, and calculate it. Deduce that $h(y(t))\leqslant1$ for every $t\geqslant0$.
   c. Study the variations of ~h~. Prove that the equation ~h(u)=1~ has exactly two solutions, ~1~ and a real number $\beta$ (the Greek letter "beta") greater than ~2~. Give two bounds for $\beta$ that are ~0.01~ apart, then bounds for $y(t)$.
   d. Prove in the same way that $g(x(t))\leqslant2+2\ln(2)-3\ln(3)$. A calculator shows that the equation $g(u)=2+2\ln(2)-3\ln(3)$ has two solutions, approximately ~1.723~ and ~4.790~. Deduce bounds for $x(t)$, then conclude.
5. **The averages.** If a car has travelled $D(t)$ kilometres after ~t~ hours, its speed is $D'(t)$. Its average speed between ~0~ and ~T~ is the distance divided by the time taken: $\dfrac{D(T)-D(0)}{T}$. In the same way, the **average** of a function ~f~ between ~0~ and ~T~ is the number $\dfrac{F(T)-F(0)}{T}$, where ~F~ is an antiderivative of ~f~. It does not depend on the antiderivative chosen, because two antiderivatives differ by a constant.

   We assume without proof that the populations return to their initial values after a time ~T>0~: $x(T)=x(0)$ and $y(T)=y(0)$. Let ~X~ be an antiderivative of ~x~ and ~Y~ an antiderivative of ~y~.
   a. Calculate the derivative of $t\mapsto\ln(x(t))$. Deduce that the function $t\mapsto\ln(x(t))-2t+Y(t)$ is constant.
   b. By comparing the values of this function at ~0~ and at ~T~, calculate the average of ~y~ between ~0~ and ~T~.
   c. Calculate the average of ~x~ in the same way. What do you notice?
6. **The effect of fishing.** Both species are fished in the same way: the catches are proportional to each population, with the same coefficient ~p~. At time ~t~, they are $p\,x(t)$ for the prey and $p\,y(t)$ for the predators, in thousands of tonnes per year. Suppose that ~0<p<2~. The system becomes:

   $$x'=x(2-y)-px$$

   $$y'=y(x-3)-py$$

   a. Write this system in the form $x'=x(\ldots-y)$ and $y'=y(x-\ldots)$. We assume without proof that here too the populations return to their initial values. Using question 5 again, give the two averages in terms of ~p~.
   b. Compare the averages for ~p=1~ and with no fishing. Then explain what was observed in the Adriatic Sea.
   c. In an orchard, ladybirds eat aphids. An insecticide that kills both species in the same proportion is spread. What does the model predict?
