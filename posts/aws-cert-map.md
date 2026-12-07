---
title: "AWS 자격증 지도: 어떤 시험이 있고 무엇이 곧 사라질까 (2026-12-07 기준)"
folder: "AWS 공부"
mood: cheer
tags: [AWS]
date: 2026-12-07
---

연재: AWS 기초부터 SAA 까지 번외편 / 시험 연결: SAA-C03 를 중심으로 AWS 공식 자격증 전체 / 앞 글 [자격증 지도](/posts/cert-00-overview/) 에서 AWS 두 개만 다룬 것을 AWS 전체로 넓힌 글

그누가 AWS 자격증 공부를 하겠대서, 어떤 시험이 있고 무엇부터 보면 되는지 공식 페이지로 다시 정리해 봤어요. 앞의 자격증 지도 글은 네트워크 시험 6개 중 AWS 가 둘뿐이라, 이번에는 AWS 만 따로 넓게 봤어요 ^^7 숫자는 모두 2026-12-07 에 aws.amazon.com 의 공식 페이지에서 읽은 값이고, 못 읽은 값은 지어내지 않고 "미확인" 이라고 적었어요.

## 먼저 구조: 5단계

![AWS 자격증 5단계와 시험](img/aws-cert-map-1.png)

[AWS 자격증 메인 페이지](https://aws.amazon.com/certification/)는 시험을 5단계로 나눠요. Business, Foundational, Associate, Professional, Specialty 예요. 위 단계로 올라가는 사다리라기보다, 단계마다 "누구를 위한 시험이냐" 가 달라요. Foundational 은 입문, Associate 는 시험마다 다르지만 대체로 실무 1년 안팎, Professional 과 Specialty 는 더 깊은 경험을 전제해요. 메인 페이지는 Professional 에 AWS 경험 2년 이상이 필요하다고 적는데, 정책 페이지는 특정 선행 자격이 필요 없다고 해요. 경험은 권장이고 자격증은 선행이 아니라는 뜻으로 읽었어요.

## 시험 한눈에 보기

아래 표는 개별 시험 페이지를 직접 열어 읽은 값이에요.

| 단계 | 시험 | 코드 | 문항 | 시간 | 합격점 | 응시료 |
|---|---|---|---|---|---|---|
| Foundational | [Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/) | CLF-C02 | 65 | 90분 | 700 | US$100 |
| Foundational | [AI Practitioner](https://aws.amazon.com/certification/certified-ai-practitioner/) | AIF-C01 | 65 | 90분 | 700 | US$100 |
| Associate | [Solutions Architect](https://aws.amazon.com/certification/certified-solutions-architect-associate/) | SAA-C03 | 65 | 130분 | 720 | US$150 |
| Associate | [Developer](https://aws.amazon.com/certification/certified-developer-associate/) | DVA-C03 | 65 | 130분 | 720 | US$150 |
| Associate | [CloudOps Engineer](https://aws.amazon.com/certification/certified-cloudops-engineer-associate/) | SOA-C03 | 65 | 130분 | 720 | US$150 |
| Associate | [Data Engineer](https://aws.amazon.com/certification/certified-data-engineer-associate/) | DEA-C01 | 65 | 130분 | 720 | US$150 |
| Specialty | [Security](https://aws.amazon.com/certification/certified-security-specialty/) | SCS-C03 | 65 | 170분 | 750 | US$300 |
| Specialty | [Advanced Networking](https://aws.amazon.com/certification/certified-advanced-networking-specialty/) | ANS-C01 | 65 | 170분 | 750 | US$300 |

표에 없는 시험도 있어요. ML Engineer Associate 는 현행 MLA-C01 과 개정판 beta 가 겹쳐 있고, AI Business Strategist 는 beta 예요. Professional 단계(Solutions Architect, DevOps Engineer 등)는 메인 페이지가 목록을 제대로 보여 주지 않아서 개별 페이지를 못 열었어요. 그래서 문항 수와 시간은 미확인이에요. 합격점 750 과 응시료 US$300 은 아래 정책 페이지의 단계별 값이에요.

합격점은 개별 시험 페이지에 없고 정책 페이지에 단계별로 있어요. 응시료도 단계별로 정해져 있어요. 출처는 [시험 전 정책](https://aws.amazon.com/certification/policies/before-testing/)과 [시험 후 정책](https://aws.amazon.com/certification/policies/after-testing/)이에요. Foundational 700, Associate 720, Professional 과 Specialty 750 이에요.

## 선행 자격은 없어요

시험 전 정책 페이지에 이런 문장이 있어요. "All AWS Certifications may be earned without completing specific prerequisites." 그러니까 Cloud Practitioner 를 안 따고 바로 SAA 를 봐도 돼요. 권장 경험은 있지만 필수는 아니에요. SAA 의 권장은 AWS 로 솔루션을 설계한 경력 1년 이상이에요.

다만 Security 와 Advanced Networking 은 권장 경력이 무거워요. Security 는 IT 보안 5년에 AWS 보안 2년 이상, Advanced Networking 은 네트워킹 5년 이상에 클라우드 네트워킹 2년 이상이에요. 필수는 아니지만 난도를 가늠하는 신호로 읽으면 돼요.

## 곧 달라지는 것들

공부 계획에 바로 영향을 주는 공지가 몇 개 있어요.

| 대상 | 공지 내용 (2026-12-07 조회) |
|---|---|
| Advanced Networking | 마지막 응시일 2026-12-31. 이미 딴 사람의 자격은 3년 유효 |
| ML Engineer Associate | 영어 MLA-C01 은 2026-09-28 에 응시 종료. 개정판은 beta 중이고 정식 출시일은 미정 |
| Solutions Architect Professional, Developer Associate | 메인 페이지에 "being updated" 라고만 나옴. 날짜는 미확인 |
| CloudOps Engineer Associate | 중국어(간체)와 한국어 시험이 2026-11-19 이후 폐지 |
| Cloud Practitioner, SAA | Cloud Practitioner 는 이탈리아어와 독일어, SAA 는 이탈리아어가 2026-12-31 이후 폐지. 한국어 폐지 공지는 못 봤음 |

한국어로 보려던 사람에게 눈에 띄는 건 CloudOps 예요. 한국어 시험이 이미 끝났으니 영어로 봐야 해요. 이 경우 영어 비원어민은 신청하면 시험 시간이 30분 늘어나요. 신청은 한 번만 하면 이후 응시에 계속 적용돼요.

SAA-C03 은 개정 공지를 이번에 확인한 범위에서는 못 봤어요. 그래도 시험 코드는 바뀔 수 있으니 접수 전에 공식 페이지에서 한 번 더 확인해 주세요.

## 시험 보는 방법과 규칙

시험은 Pearson VUE 시험센터에서 보거나 집에서 감독관과 화상으로 보는 온라인 방식 중에서 골라요. 영어 온라인 시험은 24시간 가능해요. 규칙은 이 정도예요.

- 불합격하면 14일을 기다려야 다시 볼 수 있어요. 횟수 제한은 없고, 볼 때마다 응시료를 다 내요.
- 합격한 시험은 2년 동안 같은 시험을 다시 볼 수 없어요.
- beta 시험은 한 번만 볼 수 있어요.

## 무료로 준비하기

[시험 준비 페이지](https://aws.amazon.com/certification/certification-prep/)에 나온 무료 자료는 Skill Builder 의 Exam Prep 과정(2시간짜리)과 공식 연습 문제 20문항 세트예요. 공식 모의시험(Official Practice Exam)은 구독이 필요해요. 시험별 준비 계획은 개별 시험 페이지에서 링크로 이어져요. 예를 들면 [SAA 준비 계획](https://skillbuilder.aws/category/exam-prep/solutions-architect-associate-SAA-C03)이에요. 어디까지가 무료인지는 제가 계획 페이지 본문을 읽지 못해서 직접 확인해 주세요.

## 그누의 순서에 연결하면

이 블로그의 AWS 연재는 SAA-C03 을 겨냥해요. [AWS 공부 계획](/posts/aws-00-plan/) 글에 편별 진도가 있어요. 이 글의 표는 "SAA 다음에 뭘 볼까" 를 정할 때 쓰면 좋아요. 보안 쪽이면 Security Specialty, 네트워크 쪽이면 Advanced Networking 인데, Advanced Networking 은 올해 안에 끝나요. 공부 기간이 길다면 이 시험은 사실상 후보에서 빼야 해요.

## 정리

- AWS 자격증은 5단계고, 선행 자격은 없어요.
- 합격점과 응시료는 단계별로 정해져 있어요. Associate 는 720점에 US$150 이에요.
- Advanced Networking 은 2026-12-31 에 마지막 응시일이에요.
- CloudOps 의 한국어 시험은 이미 폐지돼서 영어로 봐야 해요.
- 가격과 일정은 바뀌니 접수 전에 공식 링크에서 다시 확인해 주세요.

확인한 공식 페이지는 [자격증 메인](https://aws.amazon.com/certification/), [시험 전 정책](https://aws.amazon.com/certification/policies/before-testing/), [시험 후 정책](https://aws.amazon.com/certification/policies/after-testing/), [시험 준비](https://aws.amazon.com/certification/certification-prep/), 그리고 위 표의 개별 시험 페이지들이에요 (2026-12-07 기준).

## 확인 문제

1. AWS 자격증의 선행 자격 요건에 대한 설명으로 맞는 것은?
   1) SAA 전에 Cloud Practitioner 가 필수 2) 모든 시험은 특정 선행 자격 없이 응시 가능 3) Professional 은 Associate 합격이 필수 4) Specialty 는 Professional 합격이 필수

2. Associate 단계 시험의 합격점(1000점 만점)은?
   1) 700 2) 720 3) 750 4) 800

3. 2026-12-07 기준으로 마지막 응시일이 2026-12-31 로 공지된 시험은?
   1) SAA-C03 2) DVA-C03 3) ANS-C01 4) CLF-C02

4. 불합격 후 같은 시험을 다시 보려면 얼마를 기다려야 하나?
   1) 바로 가능 2) 14일 3) 6개월 4) 1년

5. 영어 비원어민이 영어로 응시할 때 신청할 수 있는 조치는?
   1) 문항 수 감소 2) 응시료 면제 3) 시험 시간 30분 연장 4) 합격점 하향

## 정답과 해설

1. 정답 2). 시험 전 정책 페이지가 특정 선행 요건 없이 취득할 수 있다고 적어요.
2. 정답 2). Foundational 700, Associate 720, Professional 과 Specialty 750 이에요.
3. 정답 3). Advanced Networking 페이지에 마지막 응시일이 2026-12-31 로 적혀 있어요.
4. 정답 2). 시험 후 정책 페이지에 불합격 후 14일 대기 규정이 있어요.
5. 정답 3). ESL +30 분을 한 번 신청하면 이후 응시에 계속 적용돼요.
