:::thm 1.16 (Folland, p. 35)
\(F: \mathbb R\to\mathbb R\)가 increasing이고 right continuous이면, 다음을 만족하는 \(\mathbb R\) 위의 Borel measure \(\mu_F\)가 유일하게 있다.

$$
\mu_F((a,b])=F(b)-F(a)\qquad(a<b).
$$

역으로 \(\mu\)가 모든 bounded Borel set에서 유한한 \(\mathbb R\) 위의 Borel measure이면 다음과 같이 정의한다.

$$
F(x)=\begin{cases}\mu((0,x]), & x>0,\\ 0, & x=0,\\ -\mu((x,0]), & x<0.\end{cases}
$$

그러면 \(F\)는 increasing, right continuous이고 \(\mu=\mu_F\)이다.
:::

\(F(x)=x\)이면 \(\mu_F\)는 Lebesgue measure이다. 즉 increasing right continuous function은 상수 차이를 무시하면 bounded set에서 유한한 \(\mathbb R\)의 Borel measure와 1-1 대응한다.

:::fix 교정
노트는 "increasing right continuous \(F\)와 \(\mathbb R\)의 Borel measure가 1-1 대응"이라고 적었다. measure는 bounded set에서 유한해야 하고, \(F\)는 상수 차이를 무시해야 1-1이 된다.
:::

:::note Relation with the Radon–Nikodym theorem
Lebesgue measure \(m\)에 대해 \(\mu_F=\lambda_a+\lambda_s\)로 분해한다. 그러면 \(d\lambda_a=h\,dm\)이고 \(h=d\lambda_a/dm\)이 **Radon–Nikodym derivative**(absolutely continuous part)이다. \(\lambda_s\)는 \(F\)의 불연속점 \(x_i\)의 점질량과 singular continuous part \(\lambda_{sc}\)로 이루어진다.

$$
\mu_F(E)=\int_Eh\,dm+\sum_{x_i\in E}\big(F(x_i)-F(x_i-)\big)+\lambda_{sc}(E).
$$

\(\mu_F\ll m\)이면 \(\int_Ef\,d\mu_F=\int_Ef\,\dfrac{d\mu_F}{dm}\,dm\)이다.
:::

:::fix 교정
노트는 점질량 부분을 \(\int_E\sum\delta(x-x_i)\,dm\)으로 적었다. Lebesgue measure에 대한 적분은 점질량을 만들 수 없으므로 불연속점에서의 jump의 합으로 써야 한다.
:::
