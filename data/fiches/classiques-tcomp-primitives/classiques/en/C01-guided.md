Pierre Bouguer (1729), then Johann Heinrich Lambert (1760), studied how light fades as it passes through a transparent medium. August Beer completed their law in 1852: it is the Beer–Lambert law. Here we apply it to daylight travelling down through water, with simplified numbers.

The depth ~x~ is in metres, with ~x>=0~. The light remaining at depth ~x~ is given as a percentage of the light that enters the water: it is ~100~ at the surface.

**Principle.** A very thin layer of water, ~h~ metres thick, absorbs approximately the fraction ~k h~ of the light it receives. The rest passes into the next layer. The number ~k>0~, in $\text{m}^{-1}$ (“per metre”), depends on the water.

1. From layers to an equation. In a clear lake, ~k=0.1~. Let ~L(x)~ be the light remaining at depth ~x~ in this lake. The function ~L~ is differentiable on $[0\,;+\infty[$ and ~L(0)=100~.
   a. We divide the water into layers ~1~ m thick. According to the principle, what percentage of the light received does each layer absorb? Express the light remaining after ~n~ layers. How much remains at a depth of ~10~ m?
   b. In a layer ~1~ m thick, the bottom receives less light than the top: the calculation is more accurate with thinner layers. Calculate the light remaining at a depth of ~10~ m with layers ~0.5~ m thick, then with layers ~0.1~ m thick.
   c. A thin layer goes from depth ~x~ to depth ~x+h~. Explain why $L(x+h)-L(x)\approx-0.1\,h\,L(x)$. Divide by ~h~, then let ~h~ tend to ~0~. Which differential equation does the function ~L~ satisfy?
2. The law in the clear lake.
   a. Find ~L(x)~ for all ~x>=0~.
   b. Calculate ~L(10)~ and compare it with the three results of question 1).
   c. Determine whether ~L~ is increasing or decreasing, and find its limit at $+\infty$. In this model, is there a depth where there is no light left at all?
   d. Calculate the depth ~a~ where half of the light remains. Show that $L(x+a)=\dfrac{L(x)}{2}$ for all ~x>=0~. How much light remains at depth ~2a~?
3. How deep do algae grow? We use the following rule: to live, they need at least ~1~% of the light at the surface.
   a. Down to what depth can algae live in the clear lake?
   b. Same question, in terms of ~k~, in water with coefficient ~k~.
   c. In 1865, Angelo Secchi measured the clarity of water with a white disc, lowered on a rope. Let ~s~ be the depth, in metres, at which the disc disappears from view. Biologists use the approximate rule $k=\dfrac{1.7}{s}$. Express the maximum depth for algae in terms of ~s~. Show that the light remaining at depth ~s~ is the same in all waters.
   d. In a pond, the disc disappears at ~2~ m. Calculate ~k~ and the maximum depth for algae.
4. A cloudy layer. After a storm, the top ~3~ metres of the clear lake become cloudy: for them, ~k=0.5~. Below, the water is still clear: ~k=0.1~. Let ~T(x)~ be the light then remaining at depth ~x~, with ~T(0)=100~.
   a. Find ~T(x)~ for ~x~ in $[0\,;3]$, then calculate ~T(3)~.
   b. Which differential equation does ~T~ satisfy on $[3\,;+\infty[$? Using the value of ~T(3)~, find ~T(x)~ for ~x>=3~.
   c. Down to what depth can algae live after the storm? How many metres have they lost? Explain this number: what thickness of clear water absorbs as much light as the ~3~ m of cloudy water?
5. Why everything turns blue. Water does not absorb all colours equally. In very pure water, ~k=0.35~ for red and ~k=0.02~ for blue. Let ~R(x)~ and ~B(x)~ be the red light and the blue light remaining at depth ~x~, each as a percentage of the same colour at the surface.
   a. Write down ~R(x)~ and ~B(x)~. Calculate them at ~5~ m, then at ~20~ m.
   b. Simplify $\dfrac{B(x)}{R(x)}$. From what depth is this quotient greater than or equal to ~100~?
   c. A red fish reflects only red light. Why does it look almost black at a depth of ~20~ m?
   d. At this depth, a diver lights up the fish with a white lamp, whose light contains red. The lamp and the diver's eyes are ~1~ m from the fish. What percentage of the red light from the lamp remains after the journey through the water to the fish and back? What does the diver see?
