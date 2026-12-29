---
title: "0.1 + 0.2 가 0.3 이 아닌 이유"
folder: "공부한 지식"
mood: smile
tags: [파이썬, 부동소수점, 기초]
date: 2026-12-29
---

파이썬에서 `0.1 + 0.2 == 0.3` 은 `False` 예요. 버그가 아니라 컴퓨터가 소수를 2진수로 담는 방식 때문이에요. 한 장 그림은 [소수 오차 카드](/cs/floating-point/)에 있어요.

## 왜 생기나

10진수로 1/3 이 0.333... 으로 끝없이 이어지듯, ==0.1 은 2진수로 적으면 끝없이 이어져요.== 정해진 칸에 담으려면 잘라서 근사값을 저장해야 해요. [파이썬 튜토리얼](https://docs.python.org/3/tutorial/floatingpoint.html)이 자세히 설명해요. 다른 언어도 같은 표준 방식을 쓰면 비슷한 결과가 나와요.

## 비교하는 법

```python
import math
0.1 + 0.2 == 0.3              # False
math.isclose(0.1 + 0.2, 0.3)  # True
```

## 정확해야 할 때

한 자리도 틀리면 안 되는 소수 계산은 [`decimal`](https://docs.python.org/3/library/decimal.html) 모듈을 쓰거나, 가장 작은 단위의 정수로 바꿔 계산해요. `Decimal("0.1")` 처럼 문자열로 만들어야 해요. `Decimal(0.1)` 은 이미 생긴 오차를 그대로 가져와요.
