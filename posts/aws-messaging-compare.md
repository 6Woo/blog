---
title: "AWS 공부 번외: EventBridge, SNS, SQS, Kinesis, Step Functions 를 한 표로"
folder: "AWS 공부"
mood: cheer
tags: [AWS]
date: 2026-12-04
---

연재: AWS 기초부터 SAA 까지 번외편 / 앞 글 [CloudTrail 과 EventBridge](/posts/aws-cloudtrail-eventbridge/), [CloudWatch](/posts/aws-cloudwatch/) 와 이어지는 글

그누가 EventBridge 설명을 듣다가 "버스 같은 것도 있지 않나" 하고 물어서, 메시지를 주고받는 서비스들을 한 판에 놓고 비교해 봤어요. 이름이 비슷비슷해서 시험에서 제일 많이 헷갈리는 묶음이에요 (•̀ᴗ•́)و

## 먼저 정의

| 서비스 | 한 줄 정의 |
|---|---|
| EventBridge | 이벤트로 애플리케이션 부품을 이어 주는 서버리스 서비스. 이벤트 버스가 이벤트를 받아 규칙대로 대상에 전달해요 |
| SNS | 발행자(publisher)가 토픽에 메시지를 보내면 구독자(subscriber)에게 전달해 주는 완전 관리형 서비스 |
| SQS | 메시지를 줄 세워 담아 두는 큐. 분산 시스템의 부품을 느슨하게 이어 줘요 |
| Kinesis Data Streams | 큰 데이터 흐름의 기록을 실시간으로 모으고 처리하는 서비스 |
| Step Functions | 여러 단계를 정해진 순서로 실행하는 워크플로(상태 머신)를 만드는 서비스 |
| Amazon MQ | ActiveMQ Classic 과 RabbitMQ 용 관리형 메시지 브로커 |

## 문제: 부품끼리 직접 부르면 같이 쓰러져요

주문 서비스가 결제, 재고, 알림 서비스를 직접 하나씩 호출한다고 해 봐요. 알림 서비스가 잠깐 죽으면 주문까지 막히고, 새 서비스가 하나 늘 때마다 주문 쪽 코드를 고쳐야 해요.

그래서 사이에 "전달 담당" 을 두는 거예요. 담당마다 방식이 다르다는 것이 이 글의 핵심이에요. 보내는 쪽이 밀어 주는지, 받는 쪽이 가져가는지, 누가 순서를 정하는지로 갈라져요.

## 이벤트 버스는 어디예요?

![메시지 전달 서비스 지도](img/aws-messaging-compare-1.png)

EventBridge 문서는 이벤트 버스를 "이벤트를 받아 0개 이상의 대상(target)에게 전달하는 라우터" 라고 설명해요. 이벤트 버스는 별도 서비스가 아니라 EventBridge 안의 부품이에요. 모든 계정에는 AWS 서비스의 이벤트를 자동으로 받는 기본(default) 버스가 있고, 버스에 붙은 규칙(rule)이 이벤트를 패턴과 비교해 맞으면 대상에게 보내요. 규칙 하나에 대상은 최대 5개까지 정할 수 있어요 ([이벤트 버스 문서](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus.html)).

그러니 "bus 같은 것" 은 EventBridge 가 맞아요. 그리고 SNS 처럼 "여러 곳으로 뿌리는" 일도 하지만, 규칙으로 내용을 보고 골라 보낸다는 점이 달라요.

## 메시지를 나르는 세 가지: SNS, SQS, EventBridge

AWS 의 [선택 가이드](https://docs.aws.amazon.com/decision-guides/latest/sns-or-sqs-or-eventbridge/sns-or-sqs-or-eventbridge.html)가 이 셋을 같은 표에 놓고 비교해요.

| | SQS | SNS | EventBridge |
|---|---|---|---|
| 전달 방식 | 받는 쪽이 큐에서 가져감(pull) | 발행하면 구독자에게 밀어 줌(push) | 규칙이 맞는 이벤트를 대상으로 보냄 |
| 메시지 보관 | 소비되거나 만료될 때까지 남음 | 남지 않음 | 남지 않음 |
| 순서 | FIFO 큐는 엄격한 순서 | FIFO 토픽은 순서 보장 | 순서 보장 없음 |
| 필터링 | 자체 필터 없음 | 구독 필터 정책 | 복잡한 이벤트 패턴으로 내용 기반 필터 |
| 대표 용도 | 부품 분리, 요청 완충, 비동기 작업 | 팬아웃 알림, 모바일 푸시 | 이벤트 기반 구조, 계정 간 이벤트 공유 |

SQS 는 기본 보관 4일이고 60초에서 14일까지 바꿀 수 있어요. 표준 큐는 같은 메시지가 두 번 올 수 있고 순서가 뒤바뀔 수 있으며, FIFO 큐는 보낸 순서가 엄격히 지켜지고 중복이 들어가지 않아요 ([표준 큐](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html), [FIFO 큐](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fifo-queues.html)).

SNS 는 구독자로 SQS, Lambda, HTTP(S), 이메일, 모바일 푸시, 문자(SMS), Firehose 등을 둘 수 있어요 ([SNS 소개](https://docs.aws.amazon.com/sns/latest/dg/welcome.html)).

## SNS 와 SQS 를 같이 쓰는 이유

SNS 는 메시지를 남기지 않아요. 구독자가 마침 꺼져 있으면 놓칠 수 있어요. 그래서 SQS 큐를 SNS 토픽의 구독자로 달아 두는 패턴이 많아요. 문서 표현으로는 SNS 와 SQS 를 이으면 구독자가 오프라인일 때 메시지 유실을 막을 수 있어요. 이 구조가 팬아웃(fanout)이에요. 토픽에 한 번 발행하면 여러 큐와 함수로 복제돼 나가요.

예를 들어 "주문 생성" 을 토픽에 한 번 발행하면 결제 큐, 재고 큐, 알림 큐가 각자 받아서 자기 속도로 처리해요. 알림 쪽이 느려도 다른 둘은 영향을 안 받아요.

## Kinesis: 흐르는 기록을 여럿이 읽어요

![SQS 와 Kinesis, 읽는 방식 차이](img/aws-messaging-compare-2.png)

Kinesis Data Streams 는 데이터 기록을 쓰는 즉시 소비자가 읽을 수 있고, 보통 1초 안이라고 문서에 나와요. 스트림은 샤드(shard) 여러 개로 나뉘고, 순서는 샤드 안에서 지켜져요. 어느 샤드로 갈지는 기록을 넣을 때 주는 파티션 키가 정해요. 같은 기록을 여러 소비자가 동시에 읽을 수도 있어요.

기본 보존은 24시간이고 최대 365일까지 늘릴 수 있어요. 24시간을 넘기면 추가 요금이 붙어요 ([보존 문서](https://docs.aws.amazon.com/streams/latest/dev/kinesis-extended-retention.html)). 로그나 클릭 기록처럼 쉴 새 없이 흐르는 데이터를 실시간으로 처리할 때 어울려요. SQS 는 보통 소비자 하나가 꺼내 가면 처리 후 지우는 줄 서기에 가깝다는 점이 달라요.

## Step Functions: 전달이 아니라 지휘

Step Functions 는 메시지를 나르는 서비스는 아니에요. 단계(state)들을 정해진 순서로 실행하는 워크플로를 만들어요. 문서는 장기 실행에 감사 기록이 필요한 Standard 와, 이벤트가 많이 몰리는 일에 맞는 Express 를 나눠요. Standard 는 정확히 한 번 실행하고 최대 1년, Express 는 최소 한 번 실행하고 최대 5분이에요 ([Step Functions 소개](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)).

"결제 승인 후 재고 확인, 실패하면 취소 처리" 처럼 순서와 분기가 있는 흐름을 한곳에서 관리하고 싶을 때 써요.

## Amazon MQ: 기존 브로커를 그대로 옮길 때

Amazon MQ 는 ActiveMQ Classic 과 RabbitMQ 용 관리형 브로커예요. 이미 그 브로커를 쓰던 애플리케이션을 메시징 코드를 다시 쓰지 않고 옮길 때를 위한 서비스예요. SQS 문서도 JMS, AMQP, MQTT 같은 API 나 프로토콜에 기대는 기존 앱을 옮길 때는 Amazon MQ 를 권해요. 새로 만드는 앱이면 SNS 나 SQS 가 먼저예요.

## 시험에서는 이렇게 나와요

- "여러 곳에 동시에 알림" 은 SNS(팬아웃)예요.
- "요청을 쌓아 두고 천천히 처리, 서버가 죽어도 유실 방지" 는 SQS 예요.
- "AWS 서비스 이벤트나 계정 간 이벤트를 규칙으로 골라 라우팅" 은 EventBridge 예요.
- "실시간 대량 스트림을 여러 소비자가 읽기" 는 Kinesis 예요.
- "순서와 분기가 있는 업무 흐름" 은 Step Functions 예요.
- "기존 ActiveMQ, RabbitMQ 를 그대로 이전" 은 Amazon MQ 예요.

## 정리

- 이벤트 버스는 EventBridge 안의 라우터예요. 규칙으로 골라서 대상에 보내요.
- SNS 는 밀어 주기, SQS 는 가져가기, 둘을 이으면 안전한 팬아웃이 돼요.
- Kinesis 는 샤드 단위 순서의 실시간 스트림, Step Functions 는 순서를 지휘하는 워크플로예요.
- Amazon MQ 는 기존 브로커 이전용이에요.

확인한 공식 문서는 [EventBridge 소개](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html), [이벤트 버스](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus.html), [SNS 소개](https://docs.aws.amazon.com/sns/latest/dg/welcome.html), [SNS 와 SQS](https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html), [SQS 소개](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html), [Kinesis 소개](https://docs.aws.amazon.com/streams/latest/dev/introduction.html), [Kinesis 핵심 개념](https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html), [Step Functions 소개](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html), [Amazon MQ 소개](https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/welcome.html), [SNS, SQS, EventBridge 선택 가이드](https://docs.aws.amazon.com/decision-guides/latest/sns-or-sqs-or-eventbridge/sns-or-sqs-or-eventbridge.html)예요 (2026-12-04 기준). 한도와 가격은 바뀌니 링크에서 확인해 주세요.

## 확인 문제

1. 주문 생성 알림을 결제, 재고, 알림 서비스에 한꺼번에 뿌리려면 가장 알맞은 것은?
   1) SNS 토픽에 발행하고 각 서비스가 구독 2) Kinesis 샤드 1개 3) Step Functions Express 4) CloudWatch 대시보드

2. SNS 구독자가 잠깐 꺼져 있어도 메시지를 잃지 않게 하려면?
   1) 구독자를 늘린다 2) SNS 구독자로 SQS 큐를 둔다 3) 토픽을 지운다 4) 기본 버스를 쓴다

3. 이벤트 버스에 대한 설명으로 맞는 것은?
   1) EventBridge 안에서 이벤트를 받아 규칙에 따라 대상에 전달하는 라우터다 2) 파일 저장소다 3) DB 엔진이다 4) 워크플로 정의 언어다

4. 같은 실시간 데이터 기록을 여러 소비자가 동시에 읽고, 순서는 샤드 안에서 지켜져야 한다면?
   1) SQS 표준 큐 2) Kinesis Data Streams 3) Amazon MQ 4) SNS 문자 구독

5. 이미 RabbitMQ 로 돌던 앱의 메시징 코드를 거의 고치지 않고 AWS 로 옮기려면?
   1) Amazon MQ 2) EventBridge 3) Step Functions 4) Kinesis

## 정답과 해설

1. 정답 1). SNS 는 토픽에 발행하면 여러 구독자에게 복제해 보내는 팬아웃을 지원해요.
2. 정답 2). SNS 는 메시지를 보관하지 않으니, 큐를 구독자로 두면 구독자가 오프라인이어도 메시지가 큐에 남아요.
3. 정답 1). 문서가 이벤트 버스를 이벤트를 받아 대상에게 전달하는 라우터로 설명해요.
4. 정답 2). Kinesis 는 같은 기록을 여러 소비자가 읽을 수 있고, 순서는 샤드 단위로 지켜져요.
5. 정답 1). Amazon MQ 는 기존 브로커를 메시징 코드를 다시 쓰지 않고 옮기는 용도로 문서에 소개돼요.
