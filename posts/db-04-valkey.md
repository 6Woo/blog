---
title: "DB 공부 4편: Valkey, Redis 에서 갈라져 나온 인메모리 저장소"
folder: "공부한 지식"
mood: cheer
tags: [DB]
date: 2026-12-03
---

연재: DB 공부 4편 / 이전 편: MongoDB / 다음 편: [5편 DynamoDB](/posts/db-05-dynamodb/) / 시험 연결: SAA-C03 고성능 도메인(캐시)

그누가 Valkey 는 뭐고 왜 Redis 랑 같이 얘기가 나오냐고 물어서 정리해 봤어요. 한 줄로 줄이면 Valkey 는 "Redis 코드에서 갈라져 나와 BSD 라이선스로 이어 가는 오픈소스 키-값 저장소"예요. 날짜와 사실은 공식 발표 페이지에서 직접 열어 확인한 것만 썼어요(2026-12-03 확인).

## 먼저 용어 6개

| 용어 | 뜻 |
|---|---|
| 인메모리 | 데이터를 디스크가 아니라 메모리에 두고 다루는 방식 |
| 키-값 | 키 하나에 값 하나를 짝지어 저장 |
| 캐시 | 자주 쓰는 결과를 가까이 두어 빠르게 다시 쓰는 저장소 |
| RDB | 어느 시점의 데이터를 통째로 찍는 스냅샷 |
| AOF | 받은 쓰기 명령을 차례로 기록하는 로그 |
| 해시 슬롯 | 클러스터에서 키를 나눠 담당할 노드에 배정하는 단위 |

## 문제: DB 앞에 빠른 층이 필요해요

같은 값을 계속 DB 에서 읽으면 DB 가 일을 다 떠안아요. 그래서 자주 읽는 값을 메모리에 두는 층을 앞에 둬요. Valkey 홈페이지는 자신을 "오픈소스(BSD) 고성능 키/값 데이터 저장소"로 소개하고, 캐싱, 메시지 큐, 그리고 주 데이터베이스로도 쓸 수 있다고 적어요.

## 배경: Redis 와 Valkey, 날짜로 보기

![Valkey 타임라인과 AWS 자리](img/db-04-1.png)

| 날짜 | 사건 | 출처 |
|---|---|---|
| 2024-03-20 | Redis 가 7.4 부터 RSALv2 와 SSPLv1 이중 라이선스로 바꾼다고 발표. 그 전까지는 BSD 3-clause 였고, 이전 코드와 릴리스는 BSD 로 남는다 | [Redis 블로그](https://redis.io/blog/redis-adopts-dual-source-available-licensing/) |
| 2024-03-28 | Linux Foundation 이 Valkey 구성 의도를 발표. Redis 7.2.4 에서 이어 개발하고 BSD 3-clause 를 쓴다 | [LF 보도자료](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community) |

Redis 블로그는 이 변경으로 Redis 가 더 이상 OSI 정의의 오픈소스가 아니라고 스스로 적어요. 또 7.2 이하는 "Redis OSS"로, 7.4 부터는 "Redis Community Edition"으로 부른다고 해요. Valkey 쪽 역사 페이지는 Valkey 가 Redis 라이선스 변경 "8일 뒤"에 Linux Foundation 프로젝트로 시작됐고, 알리바바, 아마존, 에릭슨, 구글, 화웨이, 텐센트의 활성 기여자 6명이 모였다고 해요. LF 보도자료가 AWS, Google Cloud, Oracle, Ericsson, Snap 을 참여사로 든 것과 함께 보면 그림이 그려져요.

주의할 점이 하나 있어요. Redis 의 라이선스는 이후에도 바뀌었을 수 있는데, 제가 직접 연 공식 페이지에서는 그 뒷소식을 확인하지 못했어요. 그래서 그 이후 이야기는 쓰지 않았어요. 현재 Redis 의 라이선스는 redis.io 에서 직접 확인해 주세요.

## 원리 1: 자료구조

Valkey 문서는 스스로를 "데이터 구조 서버"라고 불러요. 문서가 나열한 자료구조는 문자열, 리스트, 집합, 해시, 정렬 집합, 스트림, 지리공간 인덱스, 비트맵, 비트필드, HyperLogLog 예요. 블룸 필터와 대형 객체는 모듈로 제공돼요.

| 쓰임새 | 쓰는 자료구조 | 예 |
|---|---|---|
| 캐시 | 문자열, 해시 | 조회 결과를 키에 저장 |
| 세션 | 문자열, 해시 | 로그인 정보를 키로 조회 |
| 순위표 | 정렬 집합 | 점수로 정렬한 목록 |
| 큐 | 리스트, 스트림 | 작업을 줄 세워 처리 |

Pub/Sub 은 조심해야 해요. 문서는 채널 메시지가 저장되지 않고 전달은 at-most-once(최대 한 번)라고 적어요. 잃으면 안 되는 메시지 큐는 스트림을 쓰라고 안내해요.

## 원리 2: 영속성, 메모리인데 잃으면 어떡하죠

[영속성 문서](https://valkey.io/topics/persistence/)는 네 가지 선택지를 줘요.

| 선택 | 설명 |
|---|---|
| RDB | 정해진 간격으로 시점 스냅샷 |
| AOF | 받은 모든 쓰기를 로그로 기록 |
| 영속성 끔 | 완전히 끌 수 있음 |
| RDB + AOF | 한 인스턴스에서 둘을 함께 사용 |

AOF 의 fsync 정책은 always, everysec, no 세 가지고 기본은 everysec 이에요. 기본이면 재난 시 1초 분량을 잃을 수 있다고 문서가 말해요. 문서는 PostgreSQL 에 견줄 만한 안전을 원하면 둘을 함께 쓰라고 권해요.

복제는 비동기(리더와 팔로워)예요. WAIT 으로 특정 쓰기를 동기처럼 기다릴 수 있지만, 문서는 그래도 강한 일관성의 CP 시스템이 되지는 않는다고 못 박아요. 클러스터는 16384개의 해시 슬롯으로 키를 나누고, 이것도 강한 일관성을 보장하지 않고 비동기 복제를 써요.

## AWS 에서의 위치: ElastiCache 와 MemoryDB

| 서비스 | 성격 | 확인한 사실 |
|---|---|---|
| ElastiCache | 캐시 | 엔진은 Valkey, Memcached, Redis OSS. 서버리스 캐시나 노드 기반 클러스터 두 형태 |
| MemoryDB | 내구성 있는 인메모리 DB | Valkey 및 Redis OSS 호환, Multi-AZ 트랜잭션 로그로 여러 AZ 에 내구성 있게 저장 |

[ElastiCache 엔진 버전 페이지](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/engine-versions.html)에는 Valkey 7.2.6 이 2024년 10월 10일에 출시됐다고 나와요. 또 Redis OSS 7.2 의 기능은 Valkey 7.2 이상에서 기본으로 쓸 수 있다고 해요. 서버리스는 Valkey 7.2 이상과 호환이라고 [소개 문서](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/WhatIs.html)가 적어요.

내구성은 한 단계 더 있어요. ElastiCache 에도 Multi-AZ 트랜잭션 로그 기반 내구성이 있고, 동기 쓰기는 최소 두 AZ 에 남으며 비동기 쓰기는 최대 10초 분량을 잃을 위험이 있다고 해요. 이 기능은 노드 기반에서만 지원돼요. 요금과 한도는 확인하지 못해서 쓰지 않았어요.

## 시험에서 이렇게 나와요

- "DB 읽기 부하를 줄이고 마이크로초 응답": 인메모리 캐시(ElastiCache).
- "인메모리인데 내구성이 필요하고 주 DB 로 씀": MemoryDB.
- 캐시는 원본이 따로 있어 잃어도 다시 채울 수 있을 때 안전해요. 그렇지 않은 데이터에는 영속성 옵션을 확인해요.

## 정리

- Valkey 는 Redis 7.2.4 에서 이어 개발하는 BSD 3-clause 오픈소스고, 2024-03-28 Linux Foundation 이 발표했어요.
- 자료구조 서버라서 캐시, 세션, 순위표, 큐에 쓰고, Pub/Sub 은 최대 한 번 전달이에요.
- 영속성은 RDB 와 AOF 로 고르고, 복제는 비동기라 강한 일관성이 아니에요.
- AWS 에서는 캐시는 ElastiCache, 내구성 있는 주 저장소는 MemoryDB 예요 (•̀ᴗ•́)و

## 확인 문제

**1.** Valkey 가 Linux Foundation 프로젝트로 발표된 날짜는?
1) 2024-03-20
2) 2024-03-28
3) 2024-10-10
4) 2025-01-01

**2.** Valkey 가 쓰는 라이선스로 공식 발표가 밝힌 것은?
1) SSPLv1
2) RSALv2
3) BSD 3-clause
4) 상용 전용

**3.** Valkey 의 AOF 기본 fsync 정책 everysec 에서 재난 시 최대 어느 정도를 잃을 수 있다고 문서가 말하나?
1) 1초 분량
2) 1시간 분량
3) 하루 분량
4) 잃지 않음

**4.** ElastiCache 가 지원하는 엔진이 아닌 것은?
1) Valkey
2) Redis OSS
3) Memcached
4) PostgreSQL

**5.** 주 데이터베이스로 쓸 수 있도록 Multi-AZ 트랜잭션 로그로 내구성을 높인 AWS 인메모리 서비스는?
1) MemoryDB
2) Neptune
3) Redshift
4) Keyspaces

## 정답과 해설

1. **2번.** LF 보도자료의 날짜가 2024년 3월 28일이에요. 3월 20일은 Redis 의 라이선스 변경 발표일이에요.
2. **3번.** LF 보도자료가 BSD 3-clause 를 밝혀요. SSPLv1 과 RSALv2 는 Redis 7.4 의 선택이에요.
3. **1번.** 영속성 문서가 everysec 에서 재난 시 1초를 잃을 수 있다고 적어요.
4. **4번.** ElastiCache 는 Valkey, Memcached, Redis OSS 엔진과 함께 쓰여요.
5. **1번.** MemoryDB 는 내구성 있는 인메모리 DB 서비스예요.
