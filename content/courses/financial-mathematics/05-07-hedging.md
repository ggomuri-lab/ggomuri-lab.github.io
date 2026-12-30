---
chapter: Chapter 5. Stochastic Differential Equations
title: 5.2 The Initial Capital of a Hedge
---
Let \(X\) be the value of the portfolio \(\Delta\) and \(\zeta\) the state price density of Exercise 5.2.2.

:::thm The discounted wealth
\(\zeta(t)X(t)\) is a martingale (under an integrability condition), so \(\mathbb E[\zeta(t)X(t)]=X(0)\).
:::

:::proof
By the Itô product rule,

$$
d(\zeta X)=\zeta\,dX+X\,d\zeta+dX\,d\zeta=\big(\Delta\,\sigma\,S\,\zeta-\theta X\zeta\big)\,dW .
$$

An Itô integral is a martingale when its integrand is square integrable, hence \(\mathbb E[\zeta(t)X(t)]=\mathbb E[\zeta(0)X(0)]=X(0)\). ∎
:::

:::fix 교정
\(dW\) 항만 남는 것에서 바로 martingale은 아니고 local martingale이다. martingale이 되려면 integrand의 적분가능 조건이 필요하다.
:::

If the portfolio \(\Delta\) achieves \(X(T)=V(T)\), then \(\mathbb E[\zeta(T)V(T)]=X(0)\). So \(X(0)\) is the initial capital needed to hedge a derivative with payoff \(V(T)\).
