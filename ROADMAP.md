# 15일 IT 인프라 실습 로드맵

**기간:** 2026.12.29 ~ 2027.01.18 (월~금, 총 15일; 주말 제외)

**실습 환경:** Windows + WSL2 + Ubuntu 24.04 LTS (환경 확인 완료)

하루 약 1~2시간, 실제로 수행한 실습의 결과와 검증 기록을 매일 최소 한 건씩 남기는 것을 목표로 합니다. 계획은 작업이 끝났다는 뜻이 아니며, 검증한 뒤 진행 상태를 갱신합니다. 1월 1일은 주말만 제외하는 계획에 따라 짧은 실습으로 배정했습니다. 쉬는 경우 이후 일정을 하루 순연합니다.

| 일차 | 날짜 | 실습 목표 | 결과물 / 커밋 기준 | 상태 |
| --- | --- | --- | --- | --- |
| 01 | 12/29 (화) | Ubuntu WSL2 설치 및 환경 확인 | [OS·커널·PID 1 확인 기록](labs/01-linux-server/day01-wsl2-setup.md) | 완료 (12/30 실습) |
| 02 | 12/30 (수) | Linux 사용자·파일·디스크·권한 관리 | [실습 명령 및 실제 결과](labs/01-linux-server/day02-linux-basics.md) | 완료 (12/30 실습) |
| 03 | 12/31 (목) | systemd 및 SSH 서비스 관리 | [서비스 상태와 로컬 SSH 접속 검증](labs/01-linux-server/day03-systemd-ssh.md) | 완료 (12/31 실습) |
| 04 | 01/01 (금) | IP·라우팅·DNS·포트 상태 확인 | [네트워크 점검 및 DNS 장애 진단](labs/02-network/day04-network-diagnostics.md) | 완료 (01/01 실습, 일부 DNS 원인 미확정) |
| 05 | 01/04 (월) | Nginx 설치 및 웹 서비스 구성 | 설정 및 로컬 HTTP 응답 증빙 | 예정 |
| 06 | 01/05 (화) | 웹 서버 로그 및 오류 대응 | 테스트 환경 오류 재현·원인·복구 정리 | 예정 |
| 07 | 01/06 (수) | Docker 환경 및 컨테이너 관리 | 컨테이너 실행·종료·로그 확인 | 예정 |
| 08 | 01/07 (목) | Docker Compose 서비스 구축 | compose.yaml 및 서비스 검증 결과 | 예정 |
| 09 | 01/08 (금) | MariaDB 테스트 DB 구축 | 샘플 데이터, 사용자 및 연결 확인 | 예정 |
| 10 | 01/11 (월) | DB 백업 및 복구 실습 | 백업·복원 명령과 데이터 일치 결과 | 예정 |
| 11 | 01/12 (화) | Prometheus 모니터링 | 로컬 대상 및 메트릭 조회 기록 | 예정 |
| 12 | 01/13 (수) | Grafana 대시보드 구성 | 가린 화면과 주요 지표 설명 | 예정 |
| 13 | 01/14 (목) | 격리된 실습 서비스 장애 대응 | 장애 기록, 복구 및 검증 | 예정 |
| 14 | 01/15 (금) | 통합 시스템 검증 및 구조도 | 최종 구성도와 체크리스트 | 예정 |
| 15 | 01/18 (월) | 포트폴리오 최종 정리 | README, 문제 해결 사례, 결과 링크 | 예정 |

## 일일 기록 원칙

- 실제 실습 이후 확인한 결과만 기록합니다.
- [실습 기록 양식](templates/lab-record.md) 및 [장애 대응 기록 양식](templates/incident-report.md)을 사용합니다.
- 공개 저장소의 기본 브랜치 main에 검증한 설정·문서 등 의미 있는 변경을 커밋합니다. 브랜치를 사용하는 경우 검토 후 main에 반영합니다.
- 실제 작업 없이 빈 커밋을 만들거나, 날짜를 조작하지 않습니다.
- 개인 계정·주소·비밀 키·실제 운영 시스템 정보·원시 로그 등은 공개하지 않습니다.
- 커밋 작성 이메일은 GitHub 계정에 연결된 주소인지 확인합니다. GitHub 제공 비공개 noreply 주소를 사용할 수 있습니다.

## 커밋 메시지 예시

- `docs: record Ubuntu WSL2 setup and environment checks`
- `docs: verify Linux file permissions and user groups`
- `feat: configure local Nginx service`
- `docs: document database backup and restore validation`
- `docs: record lab incident diagnosis and recovery`

위 메시지는 예시이며, 실제 수행한 작업에 맞는 내용을 사용합니다. 실습 환경과 기술 구성은 확인 결과에 따라 조정합니다.
