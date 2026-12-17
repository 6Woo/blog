---
title: "Claude Code 입문 2편: CLAUDE.md 와 권한 설정으로 AI 에게 울타리 치기"
folder: "AI 작업실"
mood: fight
tags: [AI, ClaudeCode, 입문]
date: 2026-12-17
---

[AI 에게 코딩을 시킬 때 입문자가 먼저 정할 다섯 가지](/posts/ai-coding-beginner-5-rules/)의 후속이에요. 1편이 습관이었다면 2편은 그 습관을 파일에 적어 두는 방법이에요. 파일은 둘이에요. 안내문인 `CLAUDE.md`, 그리고 권한을 정하는 `settings.json` 이에요.

내용은 Claude Code 공식 문서 네 쪽(Memory, Settings, Permissions, Best practices)을 2026-12-17 에 열어 대조한 것만 적었어요. 예제는 가상의 todo 앱 프로젝트예요.

## 먼저 한눈에

| | `CLAUDE.md` | `settings.json` 의 `permissions` |
|---|---|---|
| 성격 | AI 가 읽는 안내문 | 도구가 집행하는 규칙 |
| 누가 지키나 | 모델이 읽고 판단해요 | Claude Code 가 직접 막아요 |
| 맞는 내용 | 명령어, 관례, 주의점 | 예외가 없어야 하는 금지와 허용 |

## 1. CLAUDE.md: 매번 다시 설명하던 것을 적는 곳

문서에 따르면 `CLAUDE.md` 는 Claude 에게 지속되는 지침을 주는 마크다운 파일이고, Claude 는 세션을 시작할 때마다 이 파일을 읽어요. 두는 자리에 따라 범위가 달라져요.

| 범위 | 경로 | 누구에게 적용되나 |
|---|---|---|
| 프로젝트 | `./CLAUDE.md` 또는 `./.claude/CLAUDE.md` | 저장소를 함께 쓰는 팀 |
| 사용자 | `~/.claude/CLAUDE.md` | 나, 모든 프로젝트에서 |
| 로컬 | `./CLAUDE.local.md` | 나, 이 프로젝트에서만 |

`CLAUDE.local.md` 는 `.gitignore` 에 넣으라고 문서에 적혀 있어요.

처음부터 직접 쓸 필요는 없어요. `/init` 을 실행하면 코드를 분석해 빌드 명령, 테스트 방법, 관례를 담은 초안을 만들어요. 파일이 이미 있으면 덮어쓰지 않고 개선안을 내요. `/memory` 는 사용자와 프로젝트 범위의 파일 목록을 보여 주고, 고르면 편집기로 열어 줘요.

## 2. 무엇을 적고 무엇을 뺄까

Best practices 문서의 기준은 한 줄이에요. ==코드만 봐서는 알 수 없는 것만== 적어요. 모든 줄이 모든 작업에서 AI 의 주의를 조금씩 가져가기 때문이에요. Memory 문서는 파일 하나를 200줄 아래로 두고, "들여쓰기는 2칸"처럼 확인할 수 있는 문장으로 쓰라고 권해요.

todo 앱이라면 이 정도면 돼요.

```markdown
# 명령
- 테스트: npm test
- 타입 검사: npm run typecheck

# 관례
- 날짜는 UTC 로 저장하고 화면에서만 현지 시간으로 바꿔요

# 주의
- 통합 테스트에는 DATABASE_URL 이 필요해요. 형식은 .env.example 참고
```

빼는 것은 두 가지예요.

- 폴더 구조와 아키텍처 설명. 문서는 Claude 가 저장소를 직접 읽으니 거기 없는 것만 적으라고 해요.
- ==비밀값.== 이건 문서에 금지 문구가 있는 게 아니라 문서 내용에서 제가 끌어낸 결론이에요. 프로젝트 `CLAUDE.md` 는 버전 관리로 팀과 공유되고 매 세션마다 통째로 읽혀요. 키를 적으면 저장소와 대화 양쪽에 남아요. 위 예제처럼 값이 아니라 "어디를 보면 되는지"만 적어요.

## 3. 안내문은 울타리가 아니에요

Memory 문서는 `CLAUDE.md` 를 맥락으로 다룰 뿐 강제되는 설정이 아니라고 적어요. Best practices 문서도 같은 말을 해요. "`.env` 를 읽지 마"라고 적으면 거의 매번 따르지만, 그 "거의"로 부족한 규칙은 도구가 집행하는 설정으로 옮기라는 거예요.

그 설정이 `settings.json` 이에요. 이것도 자리에 따라 범위가 갈려요. `~/.claude/settings.json` 은 내 모든 프로젝트에, `.claude/settings.json` 은 그 폴더에서 일하는 모두에게, `.claude/settings.local.json` 은 이 프로젝트의 나에게만 적용돼요.

## 4. 허용, 확인, 거부

`permissions` 아래에 규칙을 세 종류로 적어요. `allow` 는 묻지 않고 실행, `ask` 는 매번 확인, `deny` 는 차단이에요. todo 앱의 `.claude/settings.json` 은 이렇게 쓸 수 있어요.

```json
{
  "permissions": {
    "allow": ["Bash(npm run lint)", "Bash(npm run test *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)", "Read(./.env.*)", "Read(./secrets/**)"]
  }
}
```

`allow` 와 `deny` 줄은 문서 예시의 형식 그대로이고, `ask` 줄은 같은 문법으로 제가 덧붙였어요. 알아 둘 점이 셋 있어요.

- 평가 순서는 `deny`, `ask`, `allow` 예요. 넓은 `deny` 에 걸리면 더 좁은 `allow` 가 있어도 막혀요.
- 지금 적용된 규칙과 그 규칙이 어느 파일에서 왔는지는 `/permissions` 로 봐요.
- `Read` 거부 규칙에도 구멍이 있어요. 문서는 `cat` 같은 명령까지는 잡지만, 파일을 직접 여는 스크립트에는 적용되지 않는다고 밝혀요. 더 막으려면 `/sandbox` 를 쓰라고 안내해요.

## 5. 권한 모드와 사람이 확인하는 이유

규칙에 걸리지 않은 작업을 어떻게 다룰지는 권한 모드가 정해요. 기본값은 `defaultMode` 키로 바꾸고, 세션 안에서는 Shift+Tab 으로 돌려요. 문서에는 `plan`, `dontAsk` 모드도 있지만 여기서는 넷만 볼게요.

| 모드 | 문서의 설명 |
|---|---|
| `default` | 대부분의 편집, 셸 명령, 네트워크 요청 전에 물어요. 화면에는 Manual 로 표시돼요 |
| `acceptEdits` | 파일 편집과 `mkdir`, `mv` 같은 흔한 파일 명령을 자동 수락해요 |
| `auto` | 일상적인 확인 없이 진행하고, 분류기가 실행 전에 요청과 맞는지 검사해요 |
| `bypassPermissions` | 확인을 건너뛰어요. 문서는 버려도 되는 컨테이너에서만 말이 된다고 해요 |

문서는 양쪽 끝의 비용을 모두 적어요. Manual 은 안전하지만 열 번째 확인쯤부터는 읽지 않고 승인하게 된다고 해요. `auto` 의 분류기도 판단이라 틀릴 수 있으니, "절대 안 됨"은 `deny` 규칙이나 훅에 두라고 해요.

그래서 사람이 확인할 자리는 좁고 분명하게 잡아요. 원격 저장소에 올리기, 배포, 삭제처럼 되돌리기 어려운 작업이에요. 일상 작업은 `allow` 로 풀고 위험한 것만 `ask` 에 남겨야 확인 창을 실제로 읽게 돼요.

## 정리

1. `CLAUDE.md` 는 안내문이에요. `/init` 으로 초안을 만들고 줄여 나가요.
2. 코드에서 알 수 없는 것만 적고, 비밀값은 적지 않아요.
3. 예외가 없어야 하는 규칙은 `settings.json` 의 `deny` 로 옮겨요.
4. 일상 작업은 `allow`, 되돌리기 어려운 작업은 `ask` 로 나눠요.

울타리를 먼저 쳐 두면 안에서는 더 넓게 맡길 수 있어요 ^^7

## 근거로 삼은 문서

모두 2026-12-17 에 열어 확인했어요.

- Claude Code [Memory](https://code.claude.com/docs/en/memory): `CLAUDE.md` 의 위치와 범위, `/init`, `/memory`, 200줄 권장, 강제 설정이 아니라는 설명
- Claude Code [Settings](https://code.claude.com/docs/en/settings): 설정 파일 세 곳의 경로와 적용 대상, `permissions` 예시
- Claude Code [Permissions](https://code.claude.com/docs/en/permissions): `allow`, `ask`, `deny` 의 뜻과 평가 순서, `/permissions`, 권한 모드 표, `Read` 규칙의 한계
- Claude Code [Best practices](https://code.claude.com/docs/en/best-practices): 무엇을 적고 뺄지, `deny` 로 옮길 규칙, 모드별 비용, `/sandbox`, Shift+Tab
