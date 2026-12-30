---
chapter: Chapter 6. Complex Measures (Rudin)
title: Lebesgue–Stieltjes Measures (Folland)
---
:::thm 1.16 (Folland, p. 35)
If \(F: \mathbb R\to\mathbb R\) is increasing and right continuous, there is a unique Borel measure \(\mu_F\) on \(\mathbb R\) with

$$
\mu_F((a,b])=F(b)-F(a)\qquad(a<b).
$$

Conversely, if \(\mu\) is a Borel measure on \(\mathbb R\) which is finite on all bounded Borel sets, define

$$
F(x)=\begin{cases}\mu((0,x]), & x>0,\\ 0, & x=0,\\ -\mu((x,0]), & x<0.\end{cases}
$$

Then \(F\) is increasing, right continuous and \(\mu=\mu_F\).
:::

For \(F(x)=x\), \(\mu_F\) is Lebesgue measure. So increasing right continuous functions, up to an additive constant, correspond one-to-one to Borel measures on \(\mathbb R\) which are finite on bounded sets.

:::fix 교정
노트는 "increasing right continuous \(F\)와 \(\mathbb R\)의 Borel measure가 1-1 대응"이라고 적었다. measure는 bounded set에서 유한해야 하고, \(F\)는 상수 차이를 무시해야 1-1이 된다.
:::

:::note Relation with the Radon–Nikodym theorem
Decompose \(\mu_F=\lambda_a+\lambda_s\) with respect to Lebesgue measure \(m\). Then \(d\lambda_a=h\,dm\), where \(h=d\lambda_a/dm\) is the **Radon–Nikodym derivative** (absolutely continuous part), and \(\lambda_s\) consists of point masses at the discontinuities \(x_i\) of \(F\) and a singular continuous part \(\lambda_{sc}\):

$$
\mu_F(E)=\int_Eh\,dm+\sum_{x_i\in E}\big(F(x_i)-F(x_i-)\big)+\lambda_{sc}(E).
$$

If \(\mu_F\ll m\), then \(\int_Ef\,d\mu_F=\int_Ef\,\dfrac{d\mu_F}{dm}\,dm\).
:::

:::fix 교정
노트는 점질량 부분을 \(\int_E\sum\delta(x-x_i)\,dm\)으로 적었다. Lebesgue measure에 대한 적분은 점질량을 만들 수 없으므로 불연속점에서의 jump의 합으로 써야 한다.
:::
