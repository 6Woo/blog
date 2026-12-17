---
title: "DB 공부 6편: 인덱스, 책 뒤의 색인과 같은 이야기"
folder: "공부한 지식"
mood: cheer
tags: [DB]
date: 2026-12-17
---

연재: DB 공부 6편 / 이전 편: [5편 DynamoDB](/posts/db-05-dynamodb/)

두꺼운 책에서 단어 하나를 찾을 때 첫 장부터 넘기는 사람은 없어요. 뒤쪽 색인에서 쪽수를 보고 바로 펴요. DB 의 인덱스가 같은 일을 해요. 이 글은 MySQL 8.4 와 InnoDB 기준이고, 2026-12-17 에 MySQL 8.4 Reference Manual 의 해당 절을 직접 열어 확인한 내용만 적었어요. 책 색인 비유는 제가 붙인 거예요.

## 왜 빨라지나: 전체 스캔과 색인 탐색

[매뉴얼](https://dev.mysql.com/doc/refman/8.4/en/mysql-indexes.html)에 따르면 인덱스가 없으면 MySQL 은 첫 행부터 테이블 전체를 읽어야 하고, 테이블이 클수록 비용이 커져요. 인덱스가 있으면 모든 데이터를 보지 않고 찾을 위치를 빠르게 정해요.

늘 이기는 건 아니에요. 같은 절은 대부분의 행을 읽어야 하는 질의라면 순서대로 읽는 쪽이 더 빠르다고 적어요. 그럴 때는 인덱스가 있어도 옵티마이저가 테이블 스캔을 고르기도 해요.

## B-트리: 정렬된 채로 유지되는 나무

MySQL 인덱스 대부분은 B-트리에 저장돼요. 매뉴얼 용어집의 설명은 두 가지예요. 항상 정렬된 상태로 유지돼서 같은 값 찾기와 범위 찾기가 빠르고, 노드 하나가 자식을 여럿 가질 수 있어서 이진 트리와 달라요.

InnoDB 테이블에는 행 데이터를 담는 클러스터형 인덱스가 있고 보통 기본 키가 그 자리예요. 그 밖의 보조 인덱스는 레코드마다 기본 키 컬럼을 함께 담아요.

## 공짜가 아니에요: 쓰기와 공간

Optimization and Indexes 절이 적은 비용은 세 가지예요. 불필요한 인덱스는 공간을 낭비하고, 어떤 인덱스를 쓸지 고르는 시간을 늘리고, 삽입과 수정과 삭제 때마다 함께 갱신돼야 해요. 그래서 컬럼마다 만들지 않고 자주 쓰는 질의에 맞춰 골라요.

## 복합 인덱스와 왼쪽 접두

여러 컬럼을 묶은 인덱스는 순서가 중요해요.

```sql
CREATE INDEX idx_country_created ON users (country, created_at);
```

Multiple-Column Indexes 절은 인덱스의 왼쪽 접두라면 어느 것이든 조회에 쓸 수 있다고 해요.

| WHERE 조건 | 이 인덱스로 조회 |
|---|---|
| `country = 'KR'` | 가능 |
| `country = 'KR' AND created_at >= '2026-01-01'` | 가능 |
| `created_at >= '2026-01-01'` 만 | 불가. 왼쪽 접두가 아님 |

## EXPLAIN 으로 확인하기

질의 앞에 EXPLAIN 을 붙이면 MySQL 이 그 문장을 어떻게 처리할지 실행 계획을 보여 줘요.

```sql
EXPLAIN SELECT * FROM users WHERE country = 'KR';
```

숫자는 데이터마다 다르니 EXPLAIN Output Format 절에서 볼 칸만 골랐어요.

| 칸 | 볼 것 |
|---|---|
| type | ALL 이면 전체 테이블 스캔. ref, range, const 는 인덱스로 좁힌 것 |
| key | 실제로 고른 인덱스. NULL 이면 쓸 인덱스를 찾지 못한 것 |
| rows | 살펴볼 행 수. InnoDB 에서는 추정치 |
| Extra | Using index 는 인덱스만으로 답한 것, Using filesort 는 정렬을 따로 한 것 |

EXPLAIN ANALYZE 는 문장을 실제로 실행하고 시간 정보까지 내요.

## 인덱스로 범위를 좁히지 못하는 흔한 경우

- 컬럼에 함수를 씌운 조건. 범위 최적화 절은 범위 조건을 키 부분을 상수와 비교하는 것으로 정의해요. `WHERE YEAR(created_at) = 2026` 은 컬럼이 아니라 함수 결과를 비교하니 이 모양이 아니라서, `created_at` 의 일반 인덱스로는 범위를 좁히지 못해요(제 해석). `created_at >= '2026-01-01' AND created_at < '2027-01-01'` 로 바꾸면 정의에 맞아요. 식 자체를 색인하는 함수 키 부분(CREATE INDEX 절)이나 생성 컬럼 인덱스가 있으면 그 인덱스를 쓸 수 있어요.
- 와일드카드로 시작하는 LIKE. `LIKE 'kim%'` 는 되고 `LIKE '%kim'` 은 안 돼요(인덱스로 위치를 찾는 탐색 기준이에요).
- 문자열 컬럼을 숫자와 비교. `phone = 1012345678` 처럼 쓰면 그 컬럼의 인덱스로 조회하지 못해요.
- 왼쪽 접두가 아닌 컬럼만 쓴 조건.

## DynamoDB 와 이어 보면

[5편](/posts/db-05-dynamodb/)의 DynamoDB 에도 같은 대비가 있어요. [Query 문서](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.html)는 Query 가 기본 키 값으로 항목을 찾고 파티션 키 값을 반드시 받는다고 적어요. Query 와 Scan 모범 사례 문서는 Scan 이 항상 테이블이나 보조 인덱스 전체를 훑은 뒤 걸러 낸다고 적어요. 전체 스캔과 색인 탐색의 대비와 닮았다는 건 제 비교이고, 문서가 그렇게 표현한 건 아니에요.

## 정리

- 인덱스는 전체를 읽지 않고 위치를 찾게 해 주는 정렬된 구조이고, 대신 공간과 쓰기 비용이 들어요.
- 복합 인덱스는 왼쪽 컬럼부터 써야 하고, 만든 뒤에는 EXPLAIN 의 type 과 key 로 확인해요.

## 함께 읽기

- [DB 공부 2편: RDS, 관리형 관계형 DB 가 대신 해 주는 일](/posts/db-02-rds/): MySQL 을 올려 쓰는 자리

## 근거로 삼은 자료

모두 2026-12-17 에 직접 열어 확인했어요.

- MySQL 8.4 Reference Manual [How MySQL Uses Indexes](https://dev.mysql.com/doc/refman/8.4/en/mysql-indexes.html), [Optimization and Indexes](https://dev.mysql.com/doc/refman/8.4/en/optimization-indexes.html), [Multiple-Column Indexes](https://dev.mysql.com/doc/refman/8.4/en/multiple-column-indexes.html), [Comparison of B-Tree and Hash Indexes](https://dev.mysql.com/doc/refman/8.4/en/index-btree-hash.html): 스캔과 색인, 비용, 왼쪽 접두, LIKE
- 같은 매뉴얼 [Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html), [Glossary](https://dev.mysql.com/doc/refman/8.4/en/glossary.html): 클러스터형과 보조 인덱스, B-tree 항목(용어집은 앞부분만 확인)
- 같은 매뉴얼 [EXPLAIN Output Format](https://dev.mysql.com/doc/refman/8.4/en/explain-output.html), [EXPLAIN Statement](https://dev.mysql.com/doc/refman/8.4/en/explain.html), [Range Optimization](https://dev.mysql.com/doc/refman/8.4/en/range-optimization.html), [CREATE INDEX](https://dev.mysql.com/doc/refman/8.4/en/create-index.html), [Type Conversion](https://dev.mysql.com/doc/refman/8.4/en/type-conversion.html): 출력 칸, 범위 조건 정의, 함수 키 부분, 문자열과 숫자 비교
- DynamoDB 개발자 안내서 [Query](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.html), [Query 와 Scan 모범 사례](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-query-scan.html): Query 와 Scan 의 차이
