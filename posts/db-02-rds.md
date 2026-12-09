---
title: "DB 공부 2편: RDS, 관리형 관계형 DB 가 대신 해 주는 일"
folder: "공부한 지식"
mood: cheer
tags: [DB, AWS]
date: 2026-12-03
---

연재: DB 공부 2편 / 이전 편: DB 지도 / 시험 연결: SAA-C03 복원력과 고성능 도메인

그누가 RDS 가 정확히 뭐냐고 물어서 정리해 봤어요. 한 줄로 줄이면 RDS 는 "관계형 DB 를 직접 깔아 운영하는 수고를 AWS 가 덜어 주는 서비스"예요. 이름에 들어 있는 Relational 이 그 뜻이고요. 이번 편은 [RDS 사용 설명서](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html)(2026-12-03 확인)를 기준으로 썼어요.

## 먼저 용어 6개

| 용어 | 뜻 |
|---|---|
| RDS | Amazon Relational Database Service. 관리형 관계형 DB 서비스 |
| DB 인스턴스 | RDS 에서 돌아가는 DB 서버 한 대 |
| AZ | 가용 영역. 한 리전 안의 물리적으로 떨어진 데이터센터 묶음 |
| 스탠바이 | 평소엔 대기하다 기본 DB 가 고장 나면 넘겨받는 복사본 |
| 읽기 복제본 | 원본의 읽기 전용 복사본 |
| 스냅샷 | 특정 시점의 저장소 백업 |

## 문제: 직접 설치하면 신경 쓸 게 너무 많아요

EC2 에 PostgreSQL 을 직접 깔았다고 해 볼게요. DB 소프트웨어 설치와 패치, OS 패치, 백업 스케줄, 장애 감지와 복구, 스토리지 늘리기까지 전부 내 일이에요. 새벽에 서버 한 대가 죽으면 그것도 내 일이고요.

RDS 설명서는 이 책임 분담을 표로 보여 줘요. 온프레미스, EC2 직접 설치, RDS 세 가지를 비교하면 이런 항목을 RDS 에서는 AWS 가 맡는다고 적혀 있어요: 확장, 고가용성, 백업, DB 소프트웨어 패치와 설치, OS 패치와 설치, 서버 유지보수, 하드웨어 수명 관리. 반대로 "애플리케이션 최적화"는 세 방식 모두 고객 몫이에요. 쿼리 튜닝은 내 일이라는 뜻이에요.

## 원리 1: 지원하는 엔진

RDS 는 DB 엔진을 직접 만든 게 아니라 기존 엔진을 관리형으로 제공해요. 설명서가 적은 엔진은 6개예요.

| 엔진 |
|---|
| IBM Db2 |
| MariaDB |
| Microsoft SQL Server |
| MySQL |
| Oracle Database |
| PostgreSQL |

이 목록은 Aurora 를 뺀 거예요. 설명서가 Aurora 를 별도 가이드로 나눠 놓았어요.

## 원리 2: Aurora 와의 관계

[Aurora 설명서](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html)는 Aurora 를 "MySQL 및 PostgreSQL 과 호환되는 완전 관리형 관계형 DB 엔진"이라고 소개하고, "Amazon RDS 의 일부"라고 밝혀요. RDS 콘솔에서 엔진 옵션으로 Aurora MySQL 이나 Aurora PostgreSQL 을 고르는 식이에요.

두 가지 숫자가 눈에 띄어요. Aurora 클러스터 볼륨은 최대 256 TiB 까지 커질 수 있다고 하고, AWS 는 같은 사양 기준으로 stock MySQL 과 PostgreSQL 의 최대 6배 처리량이라고 주장해요. 뒤의 숫자는 AWS 의 주장이라 내 워크로드에서는 직접 재야 해요.

## 원리 3: Multi-AZ 와 읽기 복제본은 다른 도구예요

이 둘을 헷갈리는 사람이 정말 많아요. 목적이 달라요.

![Multi-AZ 와 읽기 복제본](img/db-02-1.png)

| 구분 | Multi-AZ | 읽기 복제본 |
|---|---|---|
| 목적 | 중복과 장애 대응 | 읽기 부하 분산 |
| 복제 방식 | 인스턴스 배포는 동기(설명서) | 비동기(설명서) |
| 읽기 처리 | 인스턴스 배포의 스탠바이는 읽기를 못 받음 | 읽기 전용 요청을 받음 |

Multi-AZ 에는 두 형태가 있어요. 스탠바이가 하나면 "Multi-AZ DB 인스턴스 배포", 두 개면 "Multi-AZ DB 클러스터 배포"라고 불러요. 인스턴스 배포는 장애 대응만 하고 읽기 트래픽은 받지 않아요. 클러스터 배포는 스탠바이가 둘이고, 장애 대응을 하면서 읽기 트래픽도 받을 수 있어요.

읽기 복제본은 "DB 인스턴스의 읽기 전용 복사본"이고, 원본의 변경을 엔진 자체 복제 기능으로 비동기로 받아요. 비동기라서 복제가 밀리면 복제본에서 옛 값이 읽힐 수 있다는 점을 기억해 두세요. 설명서는 RDS 가 읽기 복제본의 오토스케일링을 지원하지 않는다고도 적어요. 복제본의 복제본은 MariaDB, MySQL 과 일부 PostgreSQL 버전에서만 되고 Db2, Oracle, SQL Server 에서는 안 돼요.

## 원리 4: 백업

[자동 백업 문서](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.html)가 알려 주는 것들이에요.

- 내가 정한 백업 시간대에 저장소 볼륨 스냅샷을 만들고, 정한 보존 기간만큼 보관해요.
- 보존 기간 안이라면 어느 시점으로든 복구(point-in-time restore)할 수 있어요.
- 처음 스냅샷은 전체, 이후는 증분이에요.
- 수동 스냅샷은 리전당 100개까지 만들 수 있어요.
- 자동 백업은 인스턴스를 지우면 같이 지워져요(보존 옵션을 고르지 않는 한). 수동 스냅샷은 안 지워져요.

보존 기간의 최소와 최대 일수는 제가 열어 본 이 페이지에서는 확인하지 못했어요. 숫자는 이 문서 링크에서 직접 확인해 주세요.

## 예시: 가상의 서비스에 적용해 보면

가상의 쇼핑 서비스 example-shop 을 생각해 봐요. 주문 데이터는 틀리면 안 되니 관계형이에요. 처음에는 RDS 의 PostgreSQL 한 대로 시작해요. 서비스가 커져 서버가 죽으면 곤란해지면 Multi-AZ 를 켜요. 상품 조회가 늘어 읽기 때문에 느려지면 읽기 복제본을 붙여 조회를 그쪽으로 보내요. 이렇게 "필요가 생길 때 해당 기능을 얹는다"가 기본 흐름이에요 ^^7

## 시험에서 이렇게 나와요

- "AZ 장애에도 DB 가 자동으로 넘어가야 함": Multi-AZ.
- "읽기가 몰려서 DB 가 느림": 읽기 복제본(또는 캐시).
- "과거 특정 시각으로 되돌려야 함": 자동 백업의 point-in-time restore.
- 복제본을 장애 대응용으로 고르는 건 함정이에요. 복제본은 비동기라 목적이 달라요.

## 정리

- RDS 는 관계형 DB 의 설치, 패치, 백업, 장애 대응을 AWS 가 맡는 서비스예요. 쿼리 튜닝은 여전히 내 몫이에요.
- 엔진은 Db2, MariaDB, SQL Server, MySQL, Oracle, PostgreSQL 이고, Aurora 는 RDS 의 일부인 별도 엔진이에요.
- Multi-AZ 는 장애 대응, 읽기 복제본은 읽기 분산이에요.
- 한도와 가격은 바뀌니 [RDS 설명서](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html)에서 확인해요.

## 확인 문제

**1.** RDS 에서 고객이 계속 책임지는 것은?
1) OS 패치
2) 하드웨어 수명 관리
3) 쿼리 튜닝 같은 애플리케이션 최적화
4) 전원과 냉각

**2.** RDS 가 지원하는 엔진이 아닌 것은?
1) PostgreSQL
2) MariaDB
3) Oracle Database
4) MongoDB

**3.** Multi-AZ DB 인스턴스 배포의 스탠바이에 대한 설명으로 맞는 것은?
1) 읽기 요청을 받는다
2) 다른 AZ 에 있고 장애 대응용이며 읽기 트래픽은 받지 않는다
3) 비동기로 복제되는 읽기 복제본이다
4) 다른 리전에 둔다

**4.** 읽기 복제본의 복제 방식은?
1) 비동기
2) 항상 동기
3) 복제하지 않음
4) 수동 복사

**5.** Aurora 와 RDS 의 관계로 맞는 것은?
1) 서로 무관한 별개 서비스
2) Aurora 는 RDS 의 일부이며 MySQL, PostgreSQL 과 호환
3) Aurora 는 문서형 DB
4) Aurora 는 RDS 를 대체해 사라졌다

## 정답과 해설

1. **3번.** 설명서 표에서 애플리케이션 최적화는 세 방식 모두 고객 몫이에요.
2. **4번.** 지원 엔진은 Db2, MariaDB, SQL Server, MySQL, Oracle, PostgreSQL 이에요.
3. **2번.** 인스턴스 배포는 장애 대응을 하지만 읽기 트래픽은 받지 않아요.
4. **1번.** 설명서가 RDS 는 읽기 복제본으로 비동기 복사한다고 적어요.
5. **2번.** Aurora 설명서가 "Amazon RDS 의 일부"이자 MySQL, PostgreSQL 호환이라고 밝혀요.
