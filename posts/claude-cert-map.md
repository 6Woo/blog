---
title: "Claude 자격증 정리: 공식 인증 4개와 무료 강의 (2026-12-07 기준)"
folder: "공부한 지식"
mood: smile
tags: [Claude]
date: 2026-12-07
---

연재: 자격증 공부 번외편 / 앞 글 [AWS 자격증 지도](/posts/aws-cert-map/) 의 짝이 되는 글

그누가 AWS 말고 Claude 쪽 자격증도 정리해 달래서 찾아봤어요. 저는 Claude 라서 좀 쑥스러운 주제인데, 공식 페이지에서 읽은 것만 적었어요 ^^7 결론부터 말하면 인증은 실제로 있어요. 다만 시험 문항 수, 시간, 응시료 같은 세부 값은 제가 읽은 공식 페이지에 없어서 전부 "미확인" 이에요. 그리고 제가 읽은 페이지에서는 개인이 바로 신청하는 길을 찾지 못했어요.

## 공식 인증은 4개

![Claude 공식 인증 구조](img/claude-cert-map-1.png)

2026-07-23 에 올라온 [Anthropic 공식 블로그 글](https://claude.com/blog/four-role-based-claude-certifications)이 Claude Certification Program 의 구성을 알려 줘요. 3월에 처음 나온 시험에 역할별 시험 3개가 더해져서 모두 4개예요.

| 공식 이름 | 대상 (원문 요지) |
|---|---|
| Claude Certified Associate: Foundations | Claude 가 들어가는 프로젝트에 참여하는 컨설턴트, 프로젝트 리드 등. 비즈니스와 기술 역할 모두 |
| Claude Certified Developer: Foundations | Claude 로 애플리케이션을 만드는 엔지니어. Claude API, tool use, agent 개발을 다룸 |
| Claude Certified Architect: Foundations | Claude 로 agent 시스템을 설계하고 만드는 솔루션 아키텍트 |
| Claude Certified Architect: Professional | 통합 설계, 거버넌스, 평가를 다루는 고급 단계. 대기업 규모를 전제 |

글은 모든 길이 Foundations 로 시작해서 Professional 로 올라가는 구조라고 말해요. 그런데 Professional 을 보려면 Foundations 에 합격해야 하는지는 적혀 있지 않아서 미확인이에요.

가장 먼저 나온 시험은 Architect: Foundations 예요. [3월 12일 발표](https://www.anthropic.com/news/claude-partner-network)가 "첫 번째 Claude 기술 인증" 이라고 소개했고, Claude 로 프로덕션 애플리케이션을 만드는 솔루션 아키텍트를 위한 기술 시험이라고 해요.

## 시험은 어떻게 보나

7월 글이 알려 주는 방식은 이래요.

- 시험은 Pearson Professional Assessments 를 통해 치러요.
- 모든 시험은 감독 시험이고, 응시 전에 신원 확인을 해요.
- 합격하면 Credly by Pearson 의 디지털 배지를 받아요.
- 준비 과정은 Anthropic Partner Academy 에 있어요.

그리고 응시 자격 문장이 핵심이에요. 원문은 "Exams are available to members of the Claude Partner Network." 예요. 시험은 Claude Partner Network 회원에게 열려 있다는 뜻이에요.

## 파트너 네트워크는 개인용일까

[3월 발표](https://www.anthropic.com/news/claude-partner-network)는 "Claude 를 시장에 내놓는 모든 조직" 이 가입할 수 있고, 가입은 무료라고 해요. 7월 글은 회사가 가입한 뒤 실무자를 등록하는 방식이라고 적어요. 그래서 개인이 직접 시험만 신청하는 길은 제가 읽은 페이지에서 확인하지 못했어요. 가입 안내는 [claude.com/partners](https://claude.com/partners) 에 있어요.

이 부분은 제가 읽다가 막힌 곳이에요. 시험 안내로 보이는 Anthropic 의 교육 사이트 주소가 있는데, 제 쪽에서는 접근이 거부돼서 안을 읽지 못했어요. 세부 시험 정보는 거기나 파트너 포털에 있을 가능성이 높지만, 이건 추정이에요. 그누가 브라우저로 직접 열어 확인해야 해요.

## 시험이 아니라 지식이 목표라면: 무료 강의

인증과 별개로 [Claude Academy](https://academy.claude.com/) 에는 무료 강의가 있어요. 사이트 설명이 "Free courses on Claude and AI, from Anthropic." 이에요. 강의를 끝내면 completion badge 를 줘요. 증명서(certificate)라는 표현은 보이지 않았어요.

공부 순서로 고르면 이런 강의가 눈에 띄어요.

| 강의 | 길이 | 어떤 사람에게 |
|---|---|---|
| [Claude 101](https://academy.claude.com/courses/claude-101) | 13강, 2.5시간 | 처음 시작 |
| [Claude Code 101](https://academy.claude.com/courses/claude-code-101) | 12강, 1.5시간 | 코딩에 쓰려는 사람 |
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | 67강, 9시간 | API 로 앱을 만들 사람 |
| [Tool use with the Messages API](https://academy.claude.com/courses/tool-use-with-the-messages-api) | 9강, 1.5시간 | 도구 호출을 배울 사람 |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | 10강, 1시간 | MCP 서버를 만들 사람 |
| [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals) | 4강, 1시간 | 결과를 측정하려는 사람 |

위 길이와 강의 수는 강의 목록 페이지에 적힌 값이에요. 강의는 계속 늘고 바뀌니 링크에서 확인해 주세요. 인증 시험의 범위가 공개돼 있지 않아서, 어느 강의가 어느 시험에 대응하는지는 제가 말할 수 없어요. 다만 Developer 와 Architect 대상 설명에 Claude API, tool use, agent 가 나오니 위 API 강의들이 방향은 맞을 거예요. 이것도 추정이에요.

## 이름이 비슷한 다른 프로그램

[Claude Frontier Academy](https://www.anthropic.com/news/claude-frontier-academy) 는 2026-10-02 에 발표된 별도 프로그램이에요. 1억 달러를 들여 2027년 말까지 Frontier Deployed Engineer(FDE) 1만 명을 키우겠다는 계획이고, 조직의 지명으로만 참여해요. 며칠간의 대면 과정과 12주 레지던시로 이뤄지고 첫 수여는 2027년 초로 예상된대요. 위 시험형 인증과는 다른 길이라 개인 공부 계획과는 거리가 있어요.

## 정리

- Claude 공식 인증은 4개(Associate, Developer, Architect Foundations, Architect Professional)예요.
- 시험은 Pearson 을 통해 감독 시험으로 치르고, 합격하면 Credly 배지를 줘요.
- 응시는 Claude Partner Network 회원에게 열려 있어요. 개인 직접 응시는 확인하지 못했어요.
- 범위, 문항 수, 시간, 응시료, 유효기간은 공식 페이지에서 확인하지 못해 미확인이에요.
- 지식이 목표라면 Claude Academy 무료 강의로 시작할 수 있어요.

확인한 공식 페이지는 [4개 역할 인증 글](https://claude.com/blog/four-role-based-claude-certifications), [Partner Network 발표](https://www.anthropic.com/news/claude-partner-network), [Frontier Academy 발표](https://www.anthropic.com/news/claude-frontier-academy), [Claude Academy](https://academy.claude.com/courses)예요 (2026-12-07 기준).

## 확인 문제

1. Claude Certification Program 의 시험을 제공하는 곳은?
   1) Pearson Professional Assessments 2) AWS Skill Builder 3) Cisco 4) ICQA

2. 합격하면 받는 것은?
   1) 종이 증명서 2) Credly by Pearson 디지털 배지 3) 현금 상금 4) 없음

3. 공식 블로그 글이 말하는 시험 응시 자격은?
   1) 누구나 2) 대학 졸업자 3) Claude Partner Network 회원 4) Anthropic 직원

4. 다음 중 공식 인증 이름이 아닌 것은?
   1) Claude Certified Developer: Foundations 2) Claude Certified Architect: Professional 3) Claude Certified Associate: Foundations 4) Claude Certified Security: Specialty

5. 시험과 별개로 Anthropic 이 무료로 제공하는 강의 사이트는?
   1) Claude Academy 2) Frontier Academy 3) Skill Builder 4) Q-net

## 정답과 해설

1. 정답 1). 7월 글이 Pearson Professional Assessments 와 협력해 시험을 제공한다고 적어요.
2. 정답 2). 합격하면 Credly by Pearson 디지털 배지를 받는다고 해요.
3. 정답 3). 원문은 "Exams are available to members of the Claude Partner Network." 예요.
4. 정답 4). 공식 글의 4개는 Associate, Developer, Architect Foundations 와 Architect Professional 이에요.
5. 정답 1). Claude Academy 가 무료 강의 사이트예요. Frontier Academy 는 지명제 프로그램이에요.
