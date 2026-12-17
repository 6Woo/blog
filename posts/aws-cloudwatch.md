---
title: "AWS 공부 번외: CloudWatch 는 지금 상태를 보고 경고해요"
folder: "AWS 공부"
mood: cheer
tags: [AWS]
date: 2026-12-04
---

연재: AWS 기초부터 SAA 까지 번외편 / 앞 글 [CloudTrail 과 EventBridge](/posts/aws-cloudtrail-eventbridge/) 와 짝이 되는 글

CloudWatch 와 CloudTrail 은 같이 묶어 봐야 덜 헷갈려요. 앞 글에 이어 CloudWatch 편을 써 봤어요. 한 줄로 줄이면 CloudWatch 는 "서버와 서비스의 지금 상태를 숫자와 글로 모아서, 이상하면 알려 주는 계기판 겸 경보기"예요 ^^7

## 먼저 정의

공식 문서는 CloudWatch 를 AWS 리소스와 그 위에서 돌아가는 애플리케이션을 실시간으로 감시하는 서비스라고 설명해요. 아래 4가지가 핵심 부품이에요.

| 부품 | 뜻 |
|---|---|
| 지표(metric) | 시간 순서로 쌓이는 숫자 모음. 예: 서버의 CPU 사용률 |
| 로그 | 프로그램이 남기는 글 기록. 로그 그룹과 로그 스트림으로 나눠 저장해요 |
| 경보(alarm) | 지표 하나를 지켜보다가 기준을 넘으면 정해 둔 행동을 하는 장치 |
| 대시보드 | 지표와 경보를 한 화면에 모아 보는 화면 |

## 문제: 서버가 아픈 걸 늦게 알면 곤란해요

서버는 조용히 아파요. CPU 가 계속 꽉 차 있거나, 프로그램이 오류 글을 쏟아내도 누가 보고 있지 않으면 모르죠. 사람이 화면을 계속 쳐다볼 수도 없어요.

그래서 "숫자를 자동으로 모으고, 기준을 넘으면 기계가 먼저 알려 주는" 도구가 필요해요. 그게 CloudWatch 예요.

## 지표: 시간순 숫자

![CloudWatch 의 부품과 흐름](img/aws-cloudwatch-1.png)

지표는 이름, 네임스페이스, 0개 이상의 디멘션으로 구분돼요. 네임스페이스는 지표를 담는 통이에요. EC2 는 `AWS/EC2` 를 써요. 디멘션은 "어느 서버의 값인지" 같은 이름표(이름과 값 한 쌍)이고, 지표 하나에 최대 30개까지 붙일 수 있어요.

숫자를 읽을 때는 기간(period)과 통계가 같이 필요해요. 통계는 정해진 기간 동안의 지표를 요약하는 방법이에요. 평균(Average), 최소(Minimum), 최대(Maximum), 합계(Sum)가 대표적이에요. 기간의 기본값은 60초예요.

수집 간격도 문서에 나와요.

- EC2 기본 모니터링은 5분마다 지표를 줘요.
- 상세 모니터링은 1분 간격이고, 켜면 요금이 붙어요.

보관 기간은 기간 길이에 따라 달라요.

| 데이터 점의 간격 | 볼 수 있는 기간 |
|---|---|
| 60초 미만 | 3시간 |
| 60초(1분) | 15일 |
| 300초(5분) | 63일 |
| 3600초(1시간) | 455일(15개월) |

지표는 지울 수 없고, 새 데이터가 안 들어오면 15개월 뒤에 저절로 사라져요. 요금은 바뀌니 [공식 문서](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html)에서 확인해 주세요.

## 로그: 글 기록

CloudWatch Logs 는 EC2 서버, CloudTrail, Route 53 같은 여러 출처의 로그 파일을 모으고 보관하고 찾아볼 수 있게 해 줘요. 로그는 로그 그룹과 스트림으로 나뉘어 정리돼요.

보관 기간은 기본이 "영원히"예요. 문서에 로그는 기본으로 만료되지 않는다고 나와요. 로그 그룹마다 보존 기간을 하루에서 10년 사이로 바꿀 수 있어요.

로그에서 숫자를 뽑아 지표로 바꾸는 장치도 있어요. 지표 필터(metric filter)라고 하고, 예를 들어 "ERROR 라는 글이 나온 횟수"를 지표로 만들 수 있어요. 그러면 글 기록에도 경보를 걸 수 있어요.

## 경보: 기준을 넘으면 행동

경보는 지표 하나를 정해진 기간 동안 지켜보다가 기준(임계값)을 넘으면 행동해요. 행동은 SNS 토픽으로 알림 보내기, EC2 동작 수행, 오토 스케일링 동작 등이에요.

상태는 3가지예요.

| 상태 | 대시보드 색 | 뜻 |
|---|---|---|
| OK | 색 없음 | 기준 안쪽이에요 |
| ALARM | 빨강 | 기준을 넘었어요 |
| INSUFFICIENT_DATA | 회색 | 판단할 데이터가 부족해요. 리소스가 쉬는 중일 수도 있어서 꼭 문제는 아니에요 |

중요한 약속이 하나 있어요. 경보는 상태가 바뀔 때만 행동을 불러요. ALARM 상태가 계속된다고 알림이 계속 오지는 않아요. 그리고 CloudWatch 는 지정한 행동이 제대로 되는지는 검사해 주지 않아요. 경보 기록은 30일간 보관돼요.

## 대시보드

대시보드는 여러 리전에 흩어진 리소스도 한 화면에서 볼 수 있게 해 줘요. 고른 지표와 경보를 모아 건강 상태를 한눈에 가늠하는 용도예요. 콘솔, CLI, PutDashboard API 로 만들 수 있어요.

## CloudTrail 과는 뭐가 달라요?

![CloudTrail 과 CloudWatch 비교](img/aws-cloudwatch-2.png)

헷갈리기 쉬운데 질문이 달라요.

| | CloudTrail | CloudWatch |
|---|---|---|
| 질문 | 누가 무엇을 했나 | 지금 상태가 어떤가 |
| 재료 | API 호출 이벤트 | 지표, 로그 |
| 쓰임 | 감사, 추적 | 감시, 경보 |

두 서비스는 이어서 쓸 수도 있어요. 문서에 따르면 추적(trail)이 CloudTrail 로그를 CloudWatch Logs 로 보내게 하고, 지표 필터로 `ConsoleLogin` 같은 이벤트를 찾아 지표로 만든 뒤 경보를 걸 수 있어요. 한편 "이벤트가 생기면 곧바로 반응"하는 쪽은 [앞 글](/posts/aws-cloudtrail-eventbridge/)의 EventBridge 규칙이에요.

## 정리

- CloudWatch 는 지표, 로그, 경보, 대시보드로 지금 상태를 감시하는 서비스예요.
- 지표는 보관 기간이 간격에 따라 3시간에서 455일까지 달라요.
- 경보는 상태가 바뀔 때만 행동하고, 상태는 OK, ALARM, INSUFFICIENT_DATA 예요.
- CloudTrail 은 누가 무엇을 했나, CloudWatch 는 지금 상태가 어떤가를 맡아요.

확인한 공식 문서는 [CloudWatch 소개](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html), [개념](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html), [경보](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html), [로그](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html), [대시보드](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Dashboards.html), [CloudTrail 과 CloudWatch Logs](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/monitor-cloudtrail-log-files-with-cloudwatch-logs.html)예요 (2026-12-04 기준). 한도와 가격은 바뀌니 링크에서 확인해 주세요.

## 확인 문제

1. "지금 서버 CPU 가 80% 를 넘으면 알림을 받고 싶다"에 가장 알맞은 서비스는?
   1) CloudTrail 2) CloudWatch 경보 3) S3 4) IAM

2. 다음 중 CloudWatch 경보의 상태 이름이 아닌 것은?
   1) OK 2) ALARM 3) INSUFFICIENT_DATA 4) STOPPED

3. 경보가 ALARM 상태로 계속 머물 때 행동은 언제 불리나?
   1) 1분마다 2) 상태가 바뀔 때 3) 5분마다 4) 하루에 한 번

4. 로그 그룹의 보존 기간을 따로 정하지 않으면 로그는 어떻게 되나?
   1) 1일 뒤 삭제 2) 30일 뒤 삭제 3) 기본으로 만료되지 않고 계속 보관 4) 15개월 뒤 삭제

5. "어제 누가 이 서버를 껐는지" 확인하는 데 알맞은 서비스는?
   1) CloudWatch 지표 2) CloudWatch 대시보드 3) CloudTrail 4) 경보

## 정답과 해설

1. 정답 2). 지표(CPU 사용률)를 지켜보다 기준을 넘으면 행동하는 것이 경보예요.
2. 정답 4). 문서에 나오는 상태는 OK, ALARM, INSUFFICIENT_DATA 세 가지예요.
3. 정답 2). 문서에 경보는 상태가 바뀔 때만 행동을 부른다고 나와요.
4. 정답 3). 문서에 로그는 기본으로 영원히 보관되고 만료되지 않는다고 나와요. 보존 기간은 로그 그룹마다 바꿀 수 있어요.
5. 정답 3). 누가 무엇을 했는지는 CloudTrail 의 기록이에요. CloudWatch 는 지금 상태를 보는 쪽이에요.
