---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.1 Ornstein–Uhlenbeck Process and Stochastic Representation
---
:::def Ornstein–Uhlenbeck process
The process given by \(dX(t)=aX(t)\,dt+\sigma\,dW(t)\) with constants \(a,\sigma\) is the **Ornstein–Uhlenbeck (OU) process**.
:::

:::proof Solving it \((a\ne0)\)
By the product rule,

$$
d\big(e^{-at}X(t)\big)=e^{-at}\,dX-ae^{-at}X\,dt=\sigma e^{-at}\,dW(t).
$$

So \(e^{-at}X(t)-X(0)=\int_0^t\sigma e^{-as}\,dW(s)\), and

$$
X(t)=e^{at}X(0)+\sigma\int_0^te^{a(t-s)}\,dW(s)\ \sim\ N\Big(e^{at}X(0),\ \frac{\sigma^2}{2a}\big(e^{2at}-1\big)\Big).
$$
:::

:::def Mean reversion
An OU process with \(dX(t)=(b-X(t))\,dt+\sigma\,dW(t)\) is called **mean-reverting**.
:::

:::proof
$$
d\big[e^t(b-X(t))\big]=e^t(b-X)\,dt-e^t\,dX=-\sigma e^t\,dW(t).
$$

Hence \(e^t(b-X(t))-(b-X(0))=-\sigma\int_0^te^s\,dW(s)\), that is,

$$
X(t)=b-e^{-t}\big(b-X(0)\big)+\sigma\int_0^te^{s-t}\,dW(s).
$$
:::

:::fix 교정
노트의 마지막 식은 \(b-e^{t}(b-X(0))\)로 적혀 있는데 \(e^{-t}\)이다. \(e^t\)라면 평균회귀가 아니라 발산한다.
:::

:::thm Stochastic representation of a PDE solution
Let \(u\in C^2\) solve

$$
u_t+b(t,x)\,u_x+\tfrac12a^2(t,x)\,u_{xx}=0,\qquad u(T,x)=\psi(x),\quad0\le t\le T,
$$

let \(dX(t)=b(t,X)\,dt+a(t,X)\,dW(t)\), and assume \(\mathbb E\big[\int_0^Tu_x^2a^2\,ds\big]<\infty\). Then

$$
u(t,x)=\mathbb E\big[\psi(X(T))\mid X(t)=x\big].
$$

This is called a **stochastic representation** of the solution.
:::

:::proof
By the Itô formula,

$$
du(t,X(t))=\Big(u_t+bu_x+\tfrac12a^2u_{xx}\Big)dt+au_x\,dW=a\,u_x\,dW .
$$

So \(u(t,X(t))=u(0,X(0))+\int_0^ta\,u_x\,dW\) is a martingale. For \(t<T\), since \(X(t)\) is \(\mathcal F(t)\)-measurable,

$$
\mathbb E[u(T,X(T))\mid X(t)]=\mathbb E\big[\mathbb E[u(T,X(T))\mid\mathcal F(t)]\mid X(t)\big]=\mathbb E[u(t,X(t))\mid X(t)]=u(t,X(t)).\quad∎
$$
:::

:::fix 교정
노트의 마지막 식은 \(u(T,T(x))\), \(X(t)=t\)로 적혀 있다. \(u(T,X(T))\), \(X(t)=x\)이다.
:::
