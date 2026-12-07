---
title: "DevSecOps 공부 범위 지도: AWS 에서 무엇을 어떤 순서로 볼까"
folder: "AWS 공부"
mood: fight
tags: [AWS]
date: 2026-12-06
---

연재: DevSecOps 되기 1편(범위 지도) / 시험 연결: AWS Certified Security - Specialty(SCS-C03), AWS Certified DevOps Engineer - Professional(DOP-C02)

그누가 "최종 목표는 DevSecOps 다, 그런데 뭘 공부해야 하는지부터 모르겠다"고 해서 범위 지도부터 그려 봤어요. 그누가 AWS 쪽으로 가기로 해서 모든 영역을 AWS 서비스에 붙여서 정리했어요. 서비스 설명은 2026-12-06 에 공식 문서로 확인한 내용이에요 (•̀ᴗ•́)و

## 문제: 범위가 너무 넓어서 시작이 안 돼요

DevSecOps 는 한 가지 기술 이름이 아니에요. 개발(Dev)과 운영(Ops) 사이에 보안(Sec)을 처음부터 끼워 넣는다는 방식 이름이에요. [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/)은 보안 문제를 가능한 한 일찍 찾는 shift-left 문화를 목표로 두고, 파이프라인 항목으로 시크릿 스캔, SCA, SAST, IaC 스캔, SBOM 과 서명, DAST 를 나열해요.

도구 이름만 세어도 수십 개예요. 그래서 이 글은 도구가 아니라 영역으로 나누고, 영역마다 AWS 의 대표 서비스와 공식 출처를 붙였어요.

## 영역 10개, 우선순위 3단계

우선순위는 제 판단이에요. 근거는 두 가지예요. 하나는 아래 SCS-C03 도메인 비중이고, 다른 하나는 "이게 없으면 뒤에 쌓는 것이 소용없는가"예요.

| 순위 | 영역 | AWS 대표 서비스 | 공식 출처 |
|---|---|---|---|
| 1 | 계정과 권한 | IAM, Organizations SCP, IAM Access Analyzer | [IAM 모범 사례](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), [SCP](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) |
| 1 | 로깅과 탐지 | CloudTrail, Config, GuardDuty, Security Hub | [GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html), [Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html) |
| 1 | 암호화와 시크릿 | KMS, Secrets Manager | [KMS](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html), [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) |
| 2 | IaC 보안 | CloudFormation Guard, Checkov, Trivy | [Guard](https://docs.aws.amazon.com/cfn-guard/latest/ug/what-is-guard.html), [Checkov](https://www.checkov.io/) |
| 2 | 파이프라인 보안 | CodePipeline, CodeBuild, 코드 스캔(Semgrep 등) | [CodePipeline 보안 모범 사례](https://docs.aws.amazon.com/codepipeline/latest/userguide/security-best-practices.html), [CodeBuild 데이터 보호](https://docs.aws.amazon.com/codebuild/latest/userguide/data-protection.html) |
| 2 | 컨테이너와 쿠버네티스 | ECR 이미지 스캔, Inspector, EKS | [ECR 스캔](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html), [EKS 보안 모범 사례](https://docs.aws.amazon.com/eks/latest/best-practices/security.html) |
| 2 | 네트워크 경계 | VPC 보안 그룹과 NACL, WAF | [WAF](https://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html) |
| 3 | 공급망 보안 | Inspector SBOM 내보내기, AWS Signer, ECR 이미지 서명 | [SBOM](https://docs.aws.amazon.com/inspector/latest/user/sbom-export.html), [ECR 서명](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-signing.html) |
| 3 | 데이터 분류 | Macie | [Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html) |
| 3 | 위협 모델링 | 도구 무관(문서와 토론) | [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/) |

1순위 세 개는 "계정이 뚫려도 번지지 않게, 뚫린 걸 알아채게, 훔쳐도 못 읽게"에 해당해요. 2순위는 "코드와 인프라가 배포되기 전에 걸러내기"이고, 3순위는 앞 둘이 갖춰진 다음에 효과가 큰 것들이에요.

## 숫자로 보는 시험 비중

AWS 에는 보안 전문 자격증이 하나 있어요. [Security - Specialty 시험 가이드](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html)의 SCS-C03 도메인 비중이에요.

| 도메인 | 비중 |
|---|---|
| 1 탐지 | 16% |
| 2 사고 대응 | 14% |
| 3 인프라 보안 | 18% |
| 4 IAM | 20% |
| 5 데이터 보호 | 18% |
| 6 보안 기반과 거버넌스 | 14% |

합계 100% 예요. IAM 이 20% 로 가장 크고, 나머지가 14~18% 로 고르게 퍼져 있어요. 한두 영역만 깊게 파서는 안 되고 넓게 알아야 한다는 뜻이에요. 위 표에서 1순위 세 영역이 IAM, 탐지, 데이터 보호에 대응해요.

DevOps 쪽도 볼게요. [DOP-C02 시험 가이드](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02.html)는 SDLC 자동화 22%, 구성 관리와 IaC 17%, 보안과 규정 준수 17% 예요. 2순위 영역(IaC, 파이프라인)이 여기에 대응해요.

## 영역마다 "무엇을 알아야 하나"

### 계정과 권한
정책 평가 로직, 역할과 STS, SCP 가 모든 영역의 바닥이에요. SCP 는 권한을 주는 게 아니라 조직 안에서 가질 수 있는 최대 권한만 제한해요. 그리고 관리 계정에는 적용되지 않아요. 이 두 문장이 시험과 실무에서 둘 다 나와요. IAM Access Analyzer 는 외부 공유, 미사용 접근을 찾고 정책을 검증해 줘요.

### 로깅과 탐지
CloudTrail 이 기록하고, Config 가 구성 변경 이력을 보고, GuardDuty 가 위협을 찾고, Security Hub 가 모아서 보여줘요. 이름이 비슷해서 역할 구분이 첫 관문이에요. Security Hub 는 최근 제품 구성이 바뀌고 있어요. 공식 문서에는 기존 서비스가 "Security Hub CSPM" 이라는 이름으로 남아 있고, 제품 페이지는 "AWS Security Hub" 라는 이름을 따로 써요. 두 이름의 관계와 날짜는 제가 확인하지 못했으니 공부할 때는 두 이름을 모두 확인하세요.

### 암호화와 시크릿
KMS 는 키를 만들고 관리해요. 키는 KMS 밖으로 암호화 없이 나가지 않아요. Secrets Manager 는 DB 자격 증명이나 API 키를 보관하고 자동 교체 일정을 걸 수 있어요. 파이프라인에서 비밀번호를 환경 변수나 코드에 박지 않는 습관이 여기서 나와요. CodePipeline 문서도 토큰이나 비밀번호를 액션 설정에 직접 넣지 말고 Secrets Manager 참조를 쓰라고 안내해요.

### IaC 와 파이프라인
인프라를 코드로 쓰면 배포 전에 스캔할 수 있어요. CloudFormation Guard 는 템플릿을 규칙으로 검사하는 정책 코드 도구이고, Checkov 는 Terraform, CloudFormation, Kubernetes 매니페스트를 배포 전에 검사해요. 같은 맥락으로 Trivy 는 이미지, 저장소, IaC 설정 오류를 찾고 Semgrep 은 코드 취약점(SAST)을 찾아요. 기준이 되는 보안 표준은 CIS AWS Foundations Benchmark 예요. Security Hub 문서 기준으로 최신은 v5.0.0 이에요.

### 컨테이너와 쿠버네티스
ECR 스캔은 기본과 향상 두 종류예요. 기본은 OS 취약점만 보고, 향상은 Inspector 와 연동해 언어 패키지 취약점까지 보며 지속 스캔을 해요. EKS 는 AWS 가 공식 보안 모범 사례 가이드를 내놓아서 목차만 읽어도 지도가 돼요.

### 공급망
Inspector 는 SBOM(소프트웨어 구성 목록)을 CycloneDX 1.4 또는 SPDX 2.3 형식 JSON 으로 내보내요. ECR 은 AWS Signer 와 연동해 이미지에 서명해요. 이 둘이 "이 이미지에 뭐가 들어 있고, 누가 만들었나"를 답해요. 프레임워크로는 [NIST SSDF(SP 800-218) 1.1](https://csrc.nist.gov/pubs/sp/800/218/final)과 [SLSA v1.2](https://slsa.dev/spec/v1.2/)가 있어요.

## 이 글에서 일부러 뺀 것

범용 도구 전체 비교, 타 클라우드, 쿠버네티스 자체 운영(EKS 로 이어지는 부분만 포함)은 뺐어요. 그누가 AWS 중심으로 가기로 했고, 여기까지만 해도 12주가 꽉 차요. 기존 연재와 겹치는 [1편 계정과 IAM](https://blog.gwo-o.info/posts/aws-01-account-iam/)과 [3편 VPC](https://blog.gwo-o.info/posts/aws-03-vpc/)는 다시 쓰지 않고 링크로 이어 갈게요.

## 요약

- DevSecOps 는 도구가 아니라 "보안을 앞으로 당기는 방식"이에요.
- 영역 10개를 3단계로 나눴어요. 1순위는 권한, 탐지, 암호화와 시크릿이에요.
- SCS-C03 은 IAM 20%, 인프라 18%, 데이터 보호 18%, 탐지 16%, 사고 대응 14%, 거버넌스 14% 예요.
- 다음 글은 그누가 지금 어디까지 아는지 점검한 갭 분석이에요. 그다음이 12주 커리큘럼이에요.

## 확인 문제

1. SCP 에 대한 설명으로 맞는 것은?
   1) 멤버 계정 사용자에게 권한을 직접 부여한다 2) 조직 안에서 가질 수 있는 최대 권한을 제한한다 3) 관리 계정에도 항상 적용된다 4) 리소스 정책을 대체한다
2. ECR 이미지 스캔의 향상(Enhanced) 방식의 특징은?
   1) OS 취약점만 본다 2) Inspector 와 연동하고 언어 패키지까지 지속 스캔한다 3) 수동 스캔만 가능하다 4) 이미지 서명을 대신한다
3. SBOM 내보내기에 쓰는 형식 두 가지는?
   1) CycloneDX 와 SPDX 2) JSON 과 XML 3) PEM 과 DER 4) SAML 과 OIDC
4. SCS-C03 에서 비중이 가장 큰 도메인은?
   1) 탐지 2) 사고 대응 3) IAM 4) 보안 기반과 거버넌스
5. 파이프라인에서 토큰과 비밀번호를 다루는 올바른 방법은?
   1) 액션 설정에 직접 적는다 2) 코드 저장소에 암호화해서 올린다 3) Secrets Manager 참조를 쓴다 4) 빌드 로그에 출력해 확인한다

## 정답과 해설

1. 2번. SCP 는 권한을 주지 않고 가드레일만 설정하며, 관리 계정에는 적용되지 않아요.
2. 2번. 향상 스캔은 Inspector 연동으로 OS 와 언어 패키지를 보고 지속 스캔을 지원해요.
3. 1번. Inspector SBOM 내보내기는 CycloneDX 1.4 또는 SPDX 2.3 호환 JSON 이에요.
4. 3번. IAM 20% 로 가장 커요.
5. 3번. CodePipeline 보안 모범 사례가 Secrets Manager 참조를 안내해요.
