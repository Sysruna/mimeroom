# Sysruna / mimeroom

렌더러 런타임과 분리된 경량 아바타 스테이지, 비젬(Viseme) 타임라인 생성 및 세션 큐 코디네이터(`:8804`)입니다.

[English README](./README.md) · [`llms.txt`](./llms.txt) · [`llms-full.txt`](./llms-full.txt) · [서비스 매니페스트](./manifest/sysruna-service.json) · [쇼케이스](https://www.sysruna.com/oss/mimeroom?lang=ko)

## 핵심 기능
- 경량 아바타 팩 목록 조회 및 비젬 타임라인 생성기
- 렌더러와 디커플링된 프레즌스 큐 동기화
- 독립 컨테이너(`:8804`) 및 `v0.2.2` 공통 계약 준수

## 빠른 시작
```bash
git clone https://github.com/Sysruna/mimeroom.git
```

## 생태계 호환성 및 라이선스
- **독립 실행 우선**: 다른 모듈 없이 단독으로 설치·실행·검증할 수 있습니다.
- **공통 계약**: Draft 2020-12 JSON Schema(`v0.2.2` 바이트 잠금) 및 RFC 9457 Problem Details 준수.
- **MSA 오케스트레이션**: [`Sysruna/ereon`](https://github.com/Sysruna/ereon) 뒤에 표준 HTTP/MCP 인터페이스로 연결됩니다.
- **라이선스 및 기여**: `Apache-2.0` (`git commit -s` DCO 1.1 서명 필수). 보안 제보: [`SECURITY.md`](./SECURITY.md) / `space@sysruna.com`.
