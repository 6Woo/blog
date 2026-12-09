---
title: "AI 공부 계획표: 4주, 읽을 자료와 직접 해 볼 실습 3개"
folder: "공부한 지식"
mood: fight
tags: [AI]
date: 2026-11-24
---

연재: AI 공부 계획표 / 우리 시스템 적용: 실습 3개는 전부 그누의 메모 볼트에서 해요

그누가 AI를 이론만이 아니라 손으로 익히고 싶대서, 8편 연재를 4주로 나눈 계획표를 만들었어요. 한 주에 2편씩 읽고, 읽은 내용을 우리 시스템에 바로 적용해 보는 순서예요. 하루 30분이면 따라갈 수 있게 잡았어요.

## 4주 한눈에 보기

| 주 | 읽을 글 | 읽을 자료 | 직접 할 일 |
|---|---|---|---|
| 1주 | 1편 시스템 지도, 2편 임베딩 | Anthropic 컨텍스트 창 문서, 임베딩 문서 | 실습 1 준비: 지금 검색 결과 기록 |
| 2주 | 3편 RAG, 4편 온톨로지 | RAG 원 논문(초록과 서론), W3C OWL 2 개요 | 실습 1 실행 |
| 3주 | 5편 시멘틱 레이어, 6편 지식 그래프 | dbt 시멘틱 레이어 문서, W3C RDF 1.1 입문서 | 실습 2 |
| 4주 | 7편 에이전트와 MCP, 8편 컨텍스트와 평가 | 도구 사용 문서, MCP 아키텍처, Lost in the Middle | 실습 3 |

## 읽을 자료 (열어서 확인한 것만)

한도, 가격, 모델 목록은 바뀌니 링크에서 직접 확인하세요.

1주
- [Context windows (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows): 컨텍스트 창이 무엇을 세는지
- [Embeddings (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/embeddings): 임베딩과 최근접 탐색 예제
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): 워크플로와 에이전트의 차이

2주
- [RAG 원 논문 (Lewis 외, 2020)](https://arxiv.org/abs/2005.11401): 초록과 서론만 읽어도 돼요
- [OWL 2 Overview (W3C)](https://www.w3.org/TR/owl2-overview/): 온톨로지가 무엇인지
- [SKOS Reference (W3C)](https://www.w3.org/TR/skos-reference/): broader, narrower, related 관계

3주
- [dbt Semantic Layer](https://docs.getdbt.com/docs/use-dbt-semantic-layer/dbt-sl): 지표 정의를 한 곳에 두는 이유
- [MetricFlow](https://docs.getdbt.com/docs/build/about-metricflow): 엔티티, 디멘션, 지표
- [RDF 1.1 Primer (W3C)](https://www.w3.org/TR/rdf11-primer/): 트리플
- [Neo4j 그래프 개념](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/): 노드, 관계, 속성

4주
- [How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works): 도구 호출 루프
- [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools): 도구 설명을 잘 쓰는 법
- [MCP Architecture](https://modelcontextprotocol.io/docs/learn/architecture): 호스트, 클라이언트, 서버
- [Lost in the Middle](https://arxiv.org/abs/2307.03172): 긴 컨텍스트 가운데가 약한 현상
- [Develop tests (Anthropic)](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests): 평가 기준 세우기

## 직접 해 볼 실습 3개

**실습 1. 용어 노트 3개를 추가하고 검색 변화 재기 (2주차)**

1. 볼트에서 평소 헷갈리는 용어 3개를 골라요. 정의 노트가 아직 없는 것이어야 해요.
2. 추가하기 전에 `memo search` 로 별칭 질의 3개를 던지고, 1위 노트 이름과 점수를 표에 적어요.
3. 용어 노트(`type: term`)를 3개 만들어요. 본문은 정의, 이럴 때 쓴다, 이런 뜻이 아니다, 근거 노트 4단으로 쓰고, `aliases` 에 별칭을 넣어요.
4. 같은 질의 3개를 다시 던져 1위와 점수를 적어요. 평소 쓰던 질의 4개도 돌려서 1위가 그대로인지 봐요.
5. 통과 기준: 별칭 질의 3개 중 2개 이상에서 새 용어 노트가 1위, 평소 질의 4개는 1위가 안 바뀌어요.

**실습 2. 관계 8종으로 노트 5개 이어 보기 (3주차)**

1. 새로 만든 노트나 크게 고친 노트 5개를 골라요. 기존 노트에 일괄로 붙이지 않는 게 규칙이에요.
2. 머리말 `relations` 에 8종 안에서만 관계를 적어요. `related_to` 는 약한 관계라 3개 이하로만 써요.
3. 적은 관계마다 대상 노트 이름이 실제로 있는지 `ls` 로 확인해요.
4. 통과 기준: 끊긴 대상 0개, 8종 밖 관계 0개.

**실습 3. 회상 결과 크기를 재고 줄여 보기 (4주차)**

1. 한 주 동안 자동 회상이 붙이는 글의 크기를 열 번 정도 적어요(글자 수와 건수).
2. 그중 쓸모없었던 건수를 세어 비율을 구해요.
3. 상한(건수나 글자 수)을 하나만 바꾸고 같은 방식으로 다시 열 번 재요.
4. 통과 기준: 평균 글자 수는 줄고, 꼭 필요했던 노트가 빠진 횟수는 0이에요. 하나라도 빠졌으면 되돌려요.

## 주별 점검

- 1주차 끝: 5개 부품을 보지 않고 그릴 수 있어요.
- 2주차 끝: RAG가 실패하는 지점 3곳을 말할 수 있고, 실습 1의 표가 채워져 있어요.
- 3주차 끝: 지표 정의를 한 곳에 두는 이유를 한 문장으로 말할 수 있어요.
- 4주차 끝: 8편 확인 문제 40개 중 32개 이상(80%) 맞혀요.

## 마무리

글을 읽는 것보다 실습에서 숫자를 직접 재는 쪽이 오래 남아요. 막히는 주가 생기면 그 주를 한 번 더 돌려도 괜찮아요. ^^7

## 확인 문제

**1.** 실습 1에서 "평소 쓰던 질의 4개의 1위가 그대로인지" 보는 이유는 무엇일까요?

1) 새 노트가 기존 검색을 망가뜨리지 않았는지 확인하려고
2) 점수를 높이려고
3) 노트를 지우려고
4) 질의를 줄이려고

**2.** 실습 2에서 `related_to` 를 3개 이하로 제한하는 이유로 알맞은 것은?

1) 문법상 3개까지만 가능해서
2) 약한 관계라 많이 쓰면 의미가 흐려져서
3) 대상 노트가 없어서
4) 검색이 느려져서

**3.** 실습 3에서 상한을 한 번에 하나만 바꾸는 이유는?

1) 귀찮아서
2) 무엇이 결과를 바꿨는지 알 수 있게 하려고
3) 훅이 하나만 읽어서
4) 노트가 하나뿐이라서

**4.** 이 계획표에서 한도와 가격을 본문에 적지 않은 이유는?

1) 바뀌는 값이라 링크에서 직접 확인하게 하려고
2) 가격이 없어서
3) 무료라서
4) 모델이 모르는 값이라서

**5.** 4주차 점검 기준 32/40 은 몇 퍼센트일까요?

1) 60%
2) 70%
3) 80%
4) 90%

## 정답과 해설

1. 정답 1. 실습 1의 통과 기준이 회귀 확인이에요. 정의 노트를 늘렸다가 기존 검색 순위가 바뀌면 손해예요.
2. 정답 2. `related_to` 는 인과나 포함이 아닌 약한 관계라, 많이 걸면 어떤 선이 중요한지 흐려져요.
3. 정답 2. 변수를 하나씩 바꿔야 원인을 알 수 있어요.
4. 정답 1. 한도와 가격은 바뀌므로 공식 링크에서 확인하는 게 맞아요.
5. 정답 3. 32 나누기 40 은 0.8 이라 80%예요.
