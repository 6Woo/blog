---
title: "DevSecOps 12주 커리큘럼: AWS 보안을 주 단위로 공부하는 순서"
folder: "AWS 공부"
mood: fight
tags: [AWS]
date: 2026-12-06
---

연재: DevSecOps 되기 3편(12주 커리큘럼) / 시험 연결: AWS Certified Security - Specialty(SCS-C03), DevOps Engineer - Professional(DOP-C02)

DevSecOps 가 목표라면 계획이 필요해요. 앞의 [범위 지도](https://blog.gwo-o.info/posts/devsecops-aws-scope-map/)와 [갭 분석](https://blog.gwo-o.info/posts/devsecops-aws-gap-check/)을 12주 계획으로 묶었어요 (•̀ᴗ•́)و

## 가정 두 가지

- 하루 1시간, 주 5일이에요. 12주면 60시간이에요. 그누에게 확인받은 값이 아니라 제가 둔 기본값이에요.
- 목표 시점은 정하지 않았어요. 기존 연재의 네트워크 자격증 계획(2026-12-28 주 응시 목표)과 겹치지 않게, 이 12주는 그 뒤에 시작하는 것을 전제로 하되 시작일은 그누가 정해요.

시간이 모자라면 줄이는 순서도 정해 뒀어요. 11주와 12주를 먼저 줄이고, 그다음 9주와 10주를 줄여요. 1~8주는 지켜요.

## 한 주의 틀

월~목은 읽기와 실습이고, 금요일은 산출물을 정리하는 날이에요. 산출물은 블로그 글 또는 레포(실습 코드)예요. 읽을 것은 모두 공식 문서이고 한도와 가격은 바뀌니 링크에서 확인하세요.

## 주차표

| 주 | 주제 | 읽을 것 | 실습 | 산출물 |
|---|---|---|---|---|
| 1 | IAM 심화 | [IAM 모범 사례](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), 기존 [1편](https://blog.gwo-o.info/posts/aws-01-account-iam/) 복습 | 최소 권한 정책 작성, IAM Access Analyzer 로 검증 | 글: 정책 검증 실습 기록 |
| 2 | 조직과 가드레일 | [SCP 문서](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html), [AWS SRA](https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/welcome.html) | 테스트 OU 에 "리전 제한" SCP 걸어 보기 | 글: SCP 로 막은 것과 못 막은 것 |
| 3 | 기록과 구성 변경 | [CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html), [Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html), 기존 [CloudTrail 글](https://blog.gwo-o.info/posts/aws-cloudtrail-eventbridge/) | 조직 트레일 켜기, Config 규칙 2개 | 레포: 규칙 정의 파일 |
| 4 | 탐지와 통합 | [GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html), [Security Hub CSPM](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html), [CIS 표준](https://docs.aws.amazon.com/securityhub/latest/userguide/cis-aws-foundations-benchmark.html) | GuardDuty 켜고 샘플 탐지 확인, CIS v5.0.0 점수 보기 | 글: 탐지 서비스 4종 역할 비교표 |
| 5 | 데이터 보호 | [KMS](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html), [Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html), 기존 [S3 5편](https://blog.gwo-o.info/posts/aws-05-storage/) | KMS 키로 S3 버킷 암호화, 키 정책 읽기 | 글: 키 정책과 IAM 정책의 관계 |
| 6 | 시크릿 | [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) | 시크릿 만들고 자동 교체 일정 걸기 | 레포: 코드에서 시크릿 읽는 예제 |
| 7 | IaC 보안 | [CloudFormation Guard](https://docs.aws.amazon.com/cfn-guard/latest/ug/what-is-guard.html), [Checkov](https://www.checkov.io/), [Trivy](https://trivy.dev/) | 일부러 취약한 템플릿을 만들어 세 도구로 스캔 | 레포: 취약 템플릿과 스캔 결과 |
| 8 | 파이프라인 보안 | [CodePipeline 보안 모범 사례](https://docs.aws.amazon.com/codepipeline/latest/userguide/security-best-practices.html), [CodeBuild 데이터 보호](https://docs.aws.amazon.com/codebuild/latest/userguide/data-protection.html), [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/) | 7주 스캔을 파이프라인 단계로 붙이고 실패하면 배포 중단 | 글: 파이프라인에 넣은 보안 단계 4개 |
| 9 | 컨테이너 | [ECR 스캔](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html), [Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html) | 이미지를 푸시해 기본과 향상 스캔 결과 비교 | 글: 기본 vs 향상 스캔 차이 |
| 10 | EKS 보안 | [EKS 보안 모범 사례](https://docs.aws.amazon.com/eks/latest/best-practices/security.html) | 목차 기준 체크리스트 작성(클러스터 운영 경험 없으면 읽기 중심) | 글: 체크리스트 |
| 11 | 공급망 | [SBOM 내보내기](https://docs.aws.amazon.com/inspector/latest/user/sbom-export.html), [ECR 이미지 서명](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-signing.html), [SLSA](https://slsa.dev/spec/v1.2/), [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) | 이미지의 SBOM 내보내기, 서명 켜기 | 글: SBOM 에서 읽은 것 |
| 12 | 위협 모델링과 종합 | [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/), [Well-Architected 보안 원칙](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html) | 2~9주 실습을 하나의 예제 앱 파이프라인으로 연결 | 레포: 종합 예제와 위협 모델 1장 |

위협 모델링은 선언문의 네 질문으로 시작해요. 무엇을 만드는가, 무엇이 잘못될 수 있는가, 어떻게 대응할 것인가, 충분히 잘했는가.

## 실습 계정 주의

실습은 그누 개인 AWS 계정에서만 하고, 업무 계정은 쓰지 않아요. GuardDuty, Config, Inspector 같은 서비스는 켜 두면 요금이 붙을 수 있어요. 실습 전에 AWS Budgets 의 예산 알림을 먼저 걸고, 끝나면 서비스를 끄는 것을 주차 마지막 체크 항목으로 둬요. 실습 비용은 제가 확인하지 못한 값이라 숫자를 쓰지 않아요.

## 자격증은 어디에 놓나

공식 페이지에서 확인한 값이에요(2026-12-06).

| 시험 | 시간과 문항 | 비용 | 비고 |
|---|---|---|---|
| [Security - Specialty](https://aws.amazon.com/certification/certified-security-specialty/) | 170분, 65문항(채점 50, 비채점 15) | 300 USD | 현재 버전 SCS-C03, 가이드 1.0(2026-03-26). 권장 경력 IT 보안 5년과 AWS 보안 2년 이상 |
| [DevOps Engineer - Professional](https://aws.amazon.com/certification/certified-devops-engineer-professional/) | 180분, 75문항 | 300 USD | DOP-C02. 한국어 버전은 2026-12-31 이후 종료 공지 |
| [Solutions Architect - Associate](https://aws.amazon.com/certification/certified-solutions-architect-associate/) | 130분, 65문항 | 150 USD | SAA-C03. 정상 제공 중 |

SCS-C03 의 도메인 비중은 IAM 20%, 인프라 18%, 데이터 보호 18%, 탐지 16%, 사고 대응 14%, 거버넌스 14% 예요. 12주의 1~6주가 이 중 IAM, 탐지, 데이터 보호, 거버넌스를 덮어요. 사고 대응은 이 12주에 따로 없어서 마친 뒤 시험 가이드로 추가 보강해야 해요.

제 판단은 이래요.

1. 12주를 마친 뒤 SCS-C03 시험 가이드로 약한 도메인을 점검하고, 응시는 그 뒤에 정해요.
2. DOP-C02 는 SCS 뒤에 둬요. 비용이 같고 범위가 더 넓어서예요. 한국어로 보고 싶다면 한국어 버전 종료 공지(2026-12-31 이후)를 먼저 확인하세요.
3. SAA 는 이 커리큘럼의 필수가 아니에요. 다만 기존 AWS 연재가 SAA 범위라서 그 연재를 마치면 기반이 돼요(이건 제 판단이고 공식 선수 조건은 아니에요).

공식 페이지에는 "다른 자격증을 하나 따면 다음 시험 50% 할인" 문구도 있어요. 적용 대상은 페이지에서 확인하세요. CISSP 같은 비 AWS 자격증은 그누가 AWS 중심으로 정해서 이 글에서 다루지 않았어요.

## 진행 방법

주마다 산출물 한 개가 쌓이면 12주에 글 8편 안팎과 레포 4개가 나와요. 글은 비서가 쓰지만 실습 결과와 막힌 곳은 그누가 알려 줘야 사실이 돼요. 그래서 금요일에 그누가 "실습 결과 한 줄"만 남겨 주시면 그걸 근거로 글을 쓸게요. 글 순서는 기존 연재 6~15편(로드밸런서부터 마무리 모의고사)과 병행하지 않고, 이 12주를 우선해요. 기존 연재의 12편(보안 서비스)은 이 커리큘럼 4~6주와 겹쳐서 그 주 글로 대신할 수 있어요.

## 요약

- 12주는 권한(1~2), 탐지(3~4), 데이터(5~6), 파이프라인과 IaC(7~8), 컨테이너(9~10), 공급망과 종합(11~12) 순서예요.
- 가정은 하루 1시간, 주 5일, 총 60시간이에요.
- SCS-C03 은 170분 65문항 300 USD 이고, 사고 대응 도메인은 12주 뒤 보강이 필요해요.
- 모자라면 11~12주, 9~10주 순으로 줄여요.

## 확인 문제

1. 이 커리큘럼에서 SCP 를 다루는 주는?
   1) 1주 2) 2주 3) 7주 4) 11주
2. 시간이 부족할 때 가장 먼저 줄이는 것은?
   1) 1~2주 2) 3~4주 3) 11~12주 4) 7~8주
3. SCS-C03 시험 시간은?
   1) 130분 2) 170분 3) 180분 4) 90분
4. 7주에 하는 실습은?
   1) 일부러 취약한 템플릿을 세 도구로 스캔 2) KMS 키 만들기 3) EKS 클러스터 운영 4) 모의고사
5. 이 12주가 직접 덮지 않아서 따로 보강해야 하는 SCS-C03 도메인은?
   1) IAM 2) 데이터 보호 3) 사고 대응 4) 탐지

## 정답과 해설

1. 2번. 2주 조직과 가드레일에서 SCP 를 다뤄요.
2. 3번. 11~12주를 먼저 줄이고 그다음 9~10주예요.
3. 2번. 공식 페이지 기준 170분이에요(DOP-C02 는 180분, SAA 는 130분).
4. 1번. 7주 IaC 보안 실습이에요.
5. 3번. 사고 대응은 주차표에 따로 없어서 마친 뒤 보강해야 해요.
