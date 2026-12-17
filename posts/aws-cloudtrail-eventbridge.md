---
title: "AWS 공부 번외: CloudTrail 은 적고 EventBridge 는 반응해요"
folder: "AWS 공부"
mood: cheer
tags: [AWS]
date: 2026-12-01
---

연재: AWS 기초부터 SAA 까지 번외편 / 두 서비스를 한 흐름으로 묶어 이해하는 글

CloudTrail 과 EventBridge 는 이름만 봐서는 뭘 하는 건지 감이 안 와요. 정리해 봤어요. 한 줄로 줄이면 CloudTrail 은 "계정에서 누가 무엇을 했는지 적어 두는 장부"이고, EventBridge 는 "어떤 일이 생기면 정해 둔 곳으로 알려 주는 안내 데스크"예요. 둘을 이으면 "누가 서버를 켜면 바로 알림이 온다" 같은 일이 가능해져요 ^^7

## 먼저 정의 두 줄

| 서비스 | 정의 |
|---|---|
| CloudTrail | 사용자, 역할, AWS 서비스가 한 행동을 이벤트로 기록하는 서비스예요. |
| EventBridge | 이벤트를 써서 애플리케이션 부품들을 이어 주는 서버리스 서비스예요. |

두 정의 모두 공식 문서의 설명을 풀어 쓴 거예요. 서버리스는 서버를 직접 준비하고 관리하지 않아도 쓸 수 있다는 뜻이에요. 이벤트는 "환경에서 뭔가 바뀌었다"는 알림 한 건이고, 모양은 JSON 이라는 글 형식이에요.

## 문제: 계정에서 무슨 일이 있었는지 모르면 곤란해요

AWS 에서는 서버를 켜고, 저장소를 만들고, 권한을 바꾸는 모든 일이 API 호출로 이뤄져요. API 는 프로그램끼리 주고받는 "요청서"라고 보면 돼요. 콘솔(웹 화면)에서 버튼을 눌러도, 명령줄(CLI)로 쳐도, 코드(SDK)로 불러도 결국 API 호출이에요.

그런데 기록이 없으면 이런 질문에 답할 수 없어요.

- 어젯밤에 이 서버를 끈 사람이 누구예요?
- 이 저장소의 공개 설정은 언제 바뀌었어요?
- 권한이 바뀌었을 때 바로 알림을 받을 수는 없어요?

앞의 두 질문은 기록의 문제이고, 마지막 질문은 반응의 문제예요. 그래서 서비스가 둘로 나뉘어요.

## CloudTrail: 장부 쪽

![CloudTrail 은 적고 EventBridge 는 반응하는 흐름](img/aws-cloudtrail-eventbridge-1.png)

CloudTrail 은 콘솔, CLI, SDK 를 거친 행동을 이벤트로 남겨요. 이벤트 종류는 공식 문서 기준으로 4가지예요.

| 종류 | 무엇을 담나 | 예 |
|---|---|---|
| 관리 이벤트 | 리소스를 만들고 바꾸는 관리 작업 | IAM 의 AttachRolePolicy, EC2 의 CreateSubnet |
| 데이터 이벤트 | 리소스 안에서 일어난 작업. 양이 많은 편 | S3 의 GetObject, PutObject, Lambda 의 Invoke |
| 네트워크 활동 이벤트 | 네트워크 쪽 활동 | 문서에서 별도 종류로 구분해요 |
| Insights 이벤트 | 평소와 다른 API 호출 비율이나 오류 비율 | 이상 징후 분석용 |

로그인도 기록돼요. 문서 예시로, 계정에 로그인하면 ConsoleLogin 이벤트가 남아요.

기본값도 알아 둘 만해요. 문서에는 "기본으로 관리 이벤트는 기록하지만 데이터 이벤트와 Insights 이벤트는 기록하지 않는다"고 적혀 있어요. 양이 많은 데이터 이벤트는 따로 켜야 해요.

### 어디서 볼 수 있나요

두 군데가 있어요. 헷갈리기 쉬운 부분이라 표로 나눌게요.

| 구분 | 이벤트 기록(Event history) | 추적(trail) |
|---|---|---|
| 준비 | 계정을 만들면 자동으로 쓸 수 있어요 | 직접 만들어야 해요 |
| 범위 | 최근 90일의 관리 이벤트, 리전 단위 | 설정한 이벤트를 계속 기록해요 |
| 저장 | 콘솔에서 조회, 내려받기 | S3 버킷에 저장해요 |
| 한계 | 데이터 이벤트와 Insights 이벤트는 안 보여요 | 설정에 따라 달라요 |

이벤트 기록을 보는 데는 CloudTrail 요금이 없다고 문서에 나와요. 90일이 지난 기록이 필요하거나 데이터 이벤트까지 보려면 추적을 만들어야 해요. 추적은 S3 로 보내는 것 외에도 CloudWatch Logs 와 EventBridge 로 보내는 선택지가 있어요. 한도와 가격은 바뀌니 [CloudTrail 사용자 가이드](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)에서 확인해 주세요.

## EventBridge: 안내 데스크 쪽

EventBridge 에서 알아야 할 말은 4개예요.

| 용어 | 뜻 |
|---|---|
| 이벤트 | 환경에서 뭔가 바뀌었다는 알림 1건(JSON) |
| 이벤트 버스 | 이벤트를 받아서 0개 이상의 대상으로 전달하는 길잡이 |
| 규칙 | 어떤 이벤트를 어떤 대상에 보낼지 정한 약속 |
| 대상(target) | 규칙에 맞은 이벤트를 받는 자원이나 접속점 |

규칙 안에는 이벤트 패턴이 들어 있어요. 이벤트 패턴은 "이 이벤트를 대상에 보낼지 말지" 가르는 조건이에요. 패턴은 이벤트와 같은 모양으로 쓰고, 이벤트와 맞거나 안 맞거나 둘 중 하나예요. 규칙 하나가 대상 여러 곳에 동시에 보낼 수도 있어요.

대상 예시로 문서에는 Lambda 함수, SNS 토픽, SQS 대기열, Step Functions 상태 머신이 나와요. 이름만 풀면 코드를 실행하거나, 알림을 보내거나, 일을 줄 세우거나, 여러 단계 작업을 돌리는 곳이에요. 지금은 "알림이나 자동 처리를 받는 곳"으로만 기억해도 충분해요.

AWS 서비스가 보낸 이벤트는 계정의 기본 이벤트 버스로 가요. 그래서 처음에는 기본 버스만 알면 돼요.

## 둘을 잇는 방법

![서버가 켜지면 알림이 가는 흐름과 이벤트 패턴](img/aws-cloudtrail-eventbridge-2.png)

CloudTrail 이 기록한 API 호출은 EventBridge 에서 "AWS API Call via CloudTrail" 이라는 종류(detail-type)의 이벤트가 돼요. 문서에 나온 EC2 StartInstances 예시를 보면 source 는 aws.ec2, eventName 은 StartInstances 예요. 그림의 패턴은 이 값을 그대로 써서 제가 만든 예시예요.

흐름은 이래요.

1. 누군가 서버를 켜요. 이게 API 호출 1건이에요.
2. CloudTrail 이 그 호출을 이벤트로 기록해요.
3. 그 이벤트가 기본 이벤트 버스로 가요.
4. 규칙의 패턴이 이벤트와 맞는지 비교해요.
5. 맞으면 대상(예: 알림)으로 보내요. 안 맞으면 그대로 지나가요.

문서가 못 박은 조건이 몇 개 있어요.

- CloudTrail 이벤트를 EventBridge 로 받으려면 로깅이 켜진 추적이 있어야 해요.
- CloudTrail 이벤트는 기본 이벤트 버스로만 전달돼요.
- 읽기 전용 관리 이벤트는 규칙 상태를 ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS 로 둬야 맞아요. 서버를 켜는 것 같은 쓰기 작업은 기본 상태인 ENABLED 규칙으로 맞아요.
- 데이터 이벤트는 추적이 그 종류를 기록하도록 설정돼 있어야 해요.

즉 "추적이 있어야 하고, 이벤트 종류마다 켜는 조건이 조금씩 달라요."

## 시험에서 이렇게 나와요

구체적인 문항은 미리 알 수 없으니, 개념 구분을 묻는 모양으로 나올 가능성이 높아요.

- "누가 언제 무엇을 했는지 감사하고 싶다"는 CloudTrail 이에요.
- "어떤 이벤트가 생기면 자동으로 무엇을 실행하고 싶다"는 EventBridge 예요.
- "API 호출에 반응하고 싶다"는 둘을 이어서 풀어요.

기록과 반응은 서로 다른 일이라는 걸 구분하는 게 핵심이에요.

"지금 상태를 감시하고 경보를 받고 싶다"는 또 다른 서비스인 CloudWatch 가 맡아요. 차이는 [CloudWatch 편](/posts/aws-cloudwatch/)에서 짧게 비교했어요. CloudTrail 은 누가 무엇을 했나, CloudWatch 는 지금 상태가 어떤가예요.

## 정리

- CloudTrail 은 사용자, 역할, 서비스의 행동을 이벤트로 기록해요. 이벤트 기록으로 최근 90일의 관리 이벤트를 자동으로 볼 수 있고, 오래 두려면 추적을 만들어요.
- EventBridge 는 이벤트를 받아 규칙의 이벤트 패턴과 비교하고, 맞는 것만 대상으로 보내요.
- 둘을 이으려면 로깅이 켜진 추적이 필요하고, CloudTrail 이벤트는 기본 이벤트 버스로 가요.
- 기록은 CloudTrail, 반응은 EventBridge 로 역할이 나뉘어요.

확인한 공식 문서는 [CloudTrail 개념](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html), [이벤트 기록 보기](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html), [EventBridge 소개](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html), [규칙](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html), [이벤트 패턴](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-patterns.html), [대상](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-targets.html), [CloudTrail 이벤트 받기](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-service-event-cloudtrail.html)예요 (2026-12-01 기준).

## 확인 문제

1. "지난주 화요일에 누가 이 서버를 껐는지"를 확인하려는 사람에게 가장 알맞은 서비스는?
   1) EventBridge 2) CloudTrail 3) S3 4) Lambda

2. 계정을 만들면 별도 설정 없이 쓸 수 있는 CloudTrail 이벤트 기록(Event history)에 대한 설명으로 옳은 것은?
   1) 최근 90일의 관리 이벤트를 볼 수 있다
   2) 데이터 이벤트도 모두 보인다
   3) 추적을 만들어야 쓸 수 있다
   4) 영구 보관된다

3. EventBridge 에서 "이 이벤트를 대상에 보낼지 말지"를 가르는 조건은?
   1) 이벤트 버스 2) 대상 3) 이벤트 패턴 4) 추적

4. CloudTrail 이 기록한 API 호출에 EventBridge 규칙으로 반응하려고 할 때 옳은 것은?
   1) 추적 없이도 된다
   2) CloudTrail 이벤트는 기본 이벤트 버스로만 전달된다
   3) 반드시 사용자 정의 버스를 만들어야 한다
   4) 데이터 이벤트는 어떤 설정에서도 받을 수 없다

5. 다음 중 EventBridge 규칙의 대상으로 문서에 나오는 것이 아닌 것은?
   1) Lambda 함수 2) SNS 토픽 3) SQS 대기열 4) CloudTrail 추적

## 정답과 해설

1. 정답 2). 누가 무엇을 했는지 기록하는 서비스가 CloudTrail 이에요. EventBridge 는 이벤트에 반응하는 쪽이에요.
2. 정답 1). 문서에 최근 90일의 관리 이벤트 기록이라고 나와요. 데이터 이벤트와 Insights 이벤트는 안 보이고, 더 오래 두려면 추적을 만들어요.
3. 정답 3). 이벤트 패턴은 이벤트를 대상에 보낼지 판단하는 데이터예요. 버스는 전달 통로, 대상은 받는 곳이에요.
4. 정답 2). 문서에 CloudTrail 이벤트는 기본 이벤트 버스로만 전달된다고 나와요. 추적은 필요하고, 데이터 이벤트는 추적이 그 종류를 기록하면 받을 수 있어요.
5. 정답 4). 대상 문서에 Lambda, SNS, SQS, Step Functions 가 나와요. 추적은 기록 설정이지 이벤트를 받는 대상이 아니에요.
