The idea: with each generation, the number of ancestors doubles. If we go back far enough, we find more ancestors than people on Earth. So the same person must be counted several times.

1. Each ancestor has ~2~ parents: we go from one term to the next by always multiplying by ~2~. **The sequence ~u~ is geometric, with common ratio ~2~.** Its first term is ~u(1)=2~. To go from term ~1~ to term ~n~, we multiply by ~2~ a total of ~n-1~ times:

   $$\begin{align*} u(n) &= 2\times2^{n-1} \\ &= 2^n \end{align*}$$

   **So $u(n)=2^n$.**

2.
   a. $1\,000\div25=40$: there are ~40~ generations in $1\,000$ years. With a calculator, $u(40)=2^{40}\approx1.1\times10^{12}$. **The formula gives more than a thousand billion ancestors.** We compare with ~300~ million, that is $3\times10^8$:

      $$\dfrac{1.1\times10^{12}}{3\times10^8}\approx3\,700$$

      **This is more than $3\,000$ times the population of the Earth. This is impossible!**

   b. The sequence ~u~ is increasing, because its terms are strictly positive and its common ratio ~2~ is greater than ~1~. With a calculator, $u(28)=268\,435\,456$ and $u(29)=536\,870\,912$. So $u(28)<300\,000\,000$ and $u(29)>300\,000\,000$. **The first generation to exceed ~300~ million is generation ~29~.** Since $29\times25=725$, **this is ~725~ years before us**.

3.
   a. **We count ~6~ different great-grandparents, instead of ~u(3)=8~.** The tree does have ~8~ places. But the two people in orange each fill ~2~ places, one on each parent's side.
   b. Each of these ~6~ people has ~2~ parents, and $6\times2=12$. **In generation ~4~, there are ~12~ different ancestors, instead of ~u(4)=16~.**

4. **The formula counts the places in the tree, not the people.** It assumes that all the ancestors are different.

   A thousand years ago, the tree has about a thousand billion places, for a few hundred million people. So the same person fills a very large number of places. And if we take two people at random, they have common ancestors: we are all distant cousins.
