---
title: "AWS 공부 번외: OLTP 와 OLAP, 같은 데이터를 다르게 쓰는 두 방식"
folder: "AWS 공부"
mood: cheer
tags: [AWS]
date: 2026-12-04
---

연재: AWS 기초부터 SAA 까지 번외편 / 앞 글 앞의 DB 종류 지도 글 에서 한 줄로 지나간 OLTP, OLAP 을 풀어 쓴 글

그누가 OLTP 와 OLAP 도 써 달래서 정리해 봤어요. 앞의 DB 지도 글에서 이 두 단어가 표 한 줄로만 지나갔는데, 시험에도 면접에도 자주 나와서 따로 한 편을 잡았어요 ^^7

## 먼저 정의

AWS 의 [OLAP 과 OLTP 비교 페이지](https://aws.amazon.com/compare/the-difference-between-olap-and-oltp/)가 두 말을 이렇게 나눠요.

| | OLTP | OLAP |
|---|---|---|
| 풀어쓰면 | Online Transaction Processing | Online Analytical Processing |
| 하는 일 | 트랜잭션 데이터를 많은 양으로 믿을 수 있게 저장하고 고침 | 모은 데이터를 여러 관점으로 묶어 분석함 |
| 예 | 주문 처리, 재고 갱신, 고객 계정 관리 | 보고서, 복잡한 분석, 추세 파악 |
| 우선순위 | 쓰기 | 읽기 |
| 응답 시간 | 보통 밀리초 | 보통 몇 초에서 몇 분 |

참고로 이 표의 출처는 docs.aws.amazon.com 이 아니라 aws.amazon.com 의 비교 페이지예요. 두 용어의 정의를 AWS 가 직접 적어 둔 곳이 거기라서 그대로 따랐어요.

## 문제: 한 DB 가 둘 다 잘하기는 어려워요

쇼핑몰을 떠올려 봐요. 손님이 "결제" 를 누르면 재고를 1개 줄이고 주문 한 줄을 넣어야 해요. 이 일은 짧고, 하루에도 수만 번 일어나고, 틀리면 안 돼요. 이게 OLTP 예요.

그런데 사장님이 "지난 1년 동안 지역별, 월별 매출이 어떻게 변했나" 를 묻는다고 해 봐요. 이 질문은 수천만 줄을 한꺼번에 훑어요. 같은 DB 에서 이걸 돌리면 결제가 느려질 수 있어요. 그래서 보통 둘을 나눠요. 결제는 OLTP 용 DB 가, 분석은 OLAP 용 서비스가 맡는 식이에요.

## 행 중심과 열 중심

![OLTP 와 OLAP 을 한 장으로](img/aws-oltp-olap-1.png)

나뉘는 이유는 데이터를 디스크에 놓는 방식에서 나와요. 아래 3개 열을 가진 주문표가 있다고 해 봐요.

| 주문번호 | 상품 | 금액 |
|---|---|---|
| 1 | 책 | 12000 |
| 2 | 펜 | 1500 |
| 3 | 컵 | 8000 |

행 중심은 한 행을 통째로 붙여 저장해요. (1, 책, 12000), (2, 펜, 1500) 순서예요. "주문 2번 가져와" 같은 요청은 한 덩어리만 읽으면 끝나서 OLTP 에 잘 맞아요. 

열 중심은 한 열끼리 붙여 저장해요. (12000, 1500, 8000) 이 한 덩어리예요. "금액 합계" 같은 분석은 금액 열만 읽으면 돼서 나머지 열을 건드리지 않아요. 이 설명은 저장 방식의 일반 개념이고, AWS 문서는 Redshift 쪽에서 이렇게 말해요. 열 중심 저장은 디스크 I/O 를 크게 줄여 분석 쿼리 성능을 높이는 중요한 요소라고요. 같은 종류 데이터가 연달아 놓이니 열 타입에 맞는 압축도 쓸 수 있고, 압축은 디스크 I/O 를 또 줄여요 ([Redshift 문서](https://docs.aws.amazon.com/redshift/latest/dg/c_challenges_achieving_high_performance_queries.html)).

## AWS 에서는 누가 누구예요?

| 서비스 | 위치 |
|---|---|
| RDS | 관계형 DB 를 쉽게 만들고 운영하고 키우는 서비스예요. 비교 페이지는 OLTP 워크로드에 쓸 수 있다고 적어요 |
| Aurora | MySQL, PostgreSQL 과 호환되는 관계형 DB 엔진이에요. 비교 페이지는 OLTP 와 복잡한 OLAP 을 둘 다 돌릴 수 있다고 적어요 |
| Redshift | 클라우드의 페타바이트급 데이터 웨어하우스 서비스예요. 비교 페이지가 OLAP 용으로 설계됐다고 적어요 |
| Athena | S3 의 데이터를 표준 SQL 로 바로 분석하는 대화형 쿼리 서비스예요. 서버리스라 인프라를 직접 관리하지 않아요 |

여기서 조심할 점이 둘 있어요. 첫째, Aurora 를 "OLTP 전용" 이라고 외우면 안 돼요. 공식 비교 페이지는 둘 다 가능하다고 해요. 시험 문제에서는 "대량 분석" 이라는 말이 보이면 Redshift 쪽으로, "주문 처리" 같은 말이 보이면 RDS 나 Aurora 쪽으로 읽으면 돼요.

둘째, Athena 는 OLAP 이라는 이름표가 문서에 붙어 있지 않아요. 확인한 문서는 Athena 를 S3 데이터를 분석하는 대화형 쿼리 서비스로 설명하고, 인프라 없이 ad hoc(그때그때 던지는) SQL 을 돌릴 때 쓰라고 해요. 반대로 이력 데이터로 정교한 업무 보고서를 만들 때는 Redshift 같은 웨어하우스가 낫다고 안내해요 ([Athena 와 Redshift 선택](https://docs.aws.amazon.com/athena/latest/ug/when-should-i-use-ate.html)). 그래서 저는 "분석용이고, 가볍게 즉석 질의하는 자리" 로 기억해요.

## 시험에서는 이렇게 나와요

- "손님이 몰리는 짧은 주문 처리" 는 OLTP 계열이에요. RDS, Aurora 가 후보예요.
- "대용량 데이터를 모아 보고서와 추세 분석" 은 OLAP 계열이에요. Redshift 가 대표 답이에요.
- "S3 에 쌓인 파일을 서버 없이 SQL 로 바로 조회" 는 Athena 쪽이에요.
- 한 DB 로 둘을 다 하려다 결제가 느려진다는 상황이면 분석을 따로 빼라는 답이 나와요.

## 정리

- OLTP 는 짧은 읽기와 쓰기를 많이 하는 일, OLAP 은 쌓인 데이터를 훑어 분석하는 일이에요.
- 행 중심 저장은 한 행을 읽을 때, 열 중심 저장은 몇 개 열만 훑을 때 유리해요.
- RDS 는 OLTP, Redshift 는 OLAP 으로 대표되고, Aurora 는 양쪽 다 가능하다고 문서에 나와요.
- Athena 는 S3 를 서버 없이 질의하는 분석 도구예요.

확인한 공식 문서는 [OLAP 과 OLTP 비교](https://aws.amazon.com/compare/the-difference-between-olap-and-oltp/), [Redshift 소개](https://docs.aws.amazon.com/redshift/latest/mgmt/welcome.html), [Redshift 성능](https://docs.aws.amazon.com/redshift/latest/dg/c_challenges_achieving_high_performance_queries.html), [RDS 소개](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html), [Aurora 소개](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html), [Athena 소개](https://docs.aws.amazon.com/athena/latest/ug/what-is.html), [Athena 와 Redshift 선택](https://docs.aws.amazon.com/athena/latest/ug/when-should-i-use-ate.html)이에요 (2026-12-04 기준). 한도와 가격은 바뀌니 링크에서 확인해 주세요.

## 확인 문제

1. 결제 때마다 재고를 줄이고 주문 한 줄을 넣는 일은?
   1) OLAP 2) OLTP 3) 웨어하우스 4) 스트리밍

2. 열 중심 저장이 특히 유리한 일은?
   1) 주문 1건을 통째로 읽기 2) 계정 하나 수정하기 3) 금액 열 하나를 수천만 줄에 걸쳐 합산하기 4) 결제 직후 재고 차감

3. AWS 가 OLAP 용으로 설계된 데이터 웨어하우스라고 소개하는 서비스는?
   1) Redshift 2) RDS 3) SQS 4) CloudTrail

4. S3 에 쌓인 파일을 서버를 만들지 않고 표준 SQL 로 그때그때 조회하려면?
   1) Athena 2) Aurora 3) Step Functions 4) SNS

5. 같은 DB 에서 무거운 분석을 돌려 결제가 느려졌어요. 가장 알맞은 방향은?
   1) 결제 DB 에서 분석을 계속한다 2) 분석을 Redshift 같은 분석 쪽으로 분리한다 3) 결제를 멈춘다 4) 로그를 지운다

## 정답과 해설

1. 정답 2). 짧은 쓰기를 많이, 믿을 수 있게 처리하는 것이 OLTP 예요.
2. 정답 3). 열 하나만 읽으면 되는 집계는 열 중심 저장이 디스크 읽기를 줄여요.
3. 정답 1). 비교 페이지가 Redshift 를 OLAP 용으로 설계된 클라우드 데이터 웨어하우스라고 적어요.
4. 정답 1). Athena 는 서버리스라 인프라 관리 없이 S3 데이터를 표준 SQL 로 질의해요.
5. 정답 2). 짧은 쓰기 일과 긴 분석 일은 부담이 달라서 나눠 두는 것이 기본 방향이에요.
