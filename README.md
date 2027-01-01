# IT Infrastructure Lab

사기업 전산직 및 IT 인프라 운영 직무를 목표로 소규모 사내 시스템을 개인 실습 환경에 구축하고, 구성·운영·검증·장애 대응 과정을 기록하는 프로젝트입니다.

**현재 진행 상태: 4/15일 완료. Linux 기본 운영, 로컬 SSH, 네트워크 점검 및 DNS 장애 범위 분석을 수행했습니다. 일부 도메인의 DNS 실패 원인은 미확정입니다.**

## 목표

- Linux 및 네트워크의 기본 운영 역량
- 웹 서비스 배포 및 접근 범위 관리
- 데이터베이스 백업·복구 및 운영
- 모니터링, 로그 확인, 장애 원인 분석과 복구

## 목표 구성도

아래는 실제 배포 결과가 아닌 구축 예정 구조입니다.

```mermaid
flowchart TD
    Host["호스트 PC / 관리자"] --> VM["Ubuntu 24.04 LTS / WSL2"]
    VM --> Web["Nginx 웹 서버"]
    VM --> App["Docker 서비스"]
    App --> DB[("MariaDB")]
    VM --> Monitor["Prometheus"]
    Monitor --> Dashboard["Grafana"]
    DB --> Backup["백업 / 복구 테스트"]
```

검증은 개인 PC의 Ubuntu WSL2 실습 환경에서만 수행합니다. 외부 인터넷에 서비스를 공개하지 않고 테스트 계정 및 가상 데이터만 사용합니다.

## 실습 로드맵

| 단계 | 주요 실습 | 완료 기준 | 상태 |
| --- | --- | --- | --- |
| [01](labs/01-linux-server/README.md) | Linux 서버 준비, 사용자·권한, SSH, 서비스 확인 | Ubuntu WSL2 및 로컬 서비스 확인 | 완료 |
| [02](labs/02-network/day04-network-diagnostics.md) | IP·서브넷, DNS, 포트 및 네트워크 점검 | 네트워크 상태 및 접속 실패 범위 분석 | 완료 (일부 DNS 원인 미확정) |
| 03 | Nginx 웹 서버 및 서비스 로그 | HTTP 응답 및 로그 확인 | 예정 |
| 04 | Docker Compose 서비스 배포 | 컨테이너 상태·네트워크·재기동 확인 | 예정 |
| 05 | MariaDB 데이터 관리, 백업/복구 | 테스트 데이터 복구 검증 | 예정 |
| 06 | Prometheus / Grafana | 주요 지표와 대시보드 확인 | 예정 |
| 07 | 장애 대응 및 운영 문서 | 장애 재현·원인·조치·정상 복구 검증 | 예정 |

완료 표시는 실제 실행 결과와 관련 로그를 확인한 실습에만 사용합니다.

## 기록 방식

각 실습은 목표, 환경, 구성, 명령, 실제 관찰 결과, 문제 원인, 해결 과정 및 검증으로 정리합니다.

- [실습 기록 양식](templates/lab-record.md)
- [장애 대응 기록 양식](templates/incident-report.md)
- [Linux 서버 실습 가이드](labs/01-linux-server/README.md)
- [15일 실습 로드맵](ROADMAP.md)
- [Day 01: WSL2 환경 확인 결과](labs/01-linux-server/day01-wsl2-setup.md)
- [Day 02: Linux 자원 및 파일 권한 관리 결과](labs/01-linux-server/day02-linux-basics.md)
- [Day 03: systemd 및 SSH 서비스 관리 결과](labs/01-linux-server/day03-systemd-ssh.md)
- [Day 04: 네트워크 점검 및 DNS 장애 진단](labs/02-network/day04-network-diagnostics.md)

스크린샷이나 로그를 공개하기 전 계정명, 실제 IP, 비밀번호, 토큰, SSH 개인키 및 개인 정보를 점검하고 필요시 가립니다. 결과 증빙은 재현 가능한 범위 내에서만 공유합니다.

## 개발 및 운영 환경

| 항목 | 환경 및 계획 |
| --- | --- |
| 서버 OS | Ubuntu 24.04.5 LTS (확인 완료) |
| 가상화 | Windows WSL2 (확인 완료) |
| 웹 서비스 | Nginx |
| 컨테이너 | Docker Compose |
| 데이터베이스 | MariaDB |
| 모니터링 | Prometheus, Grafana |

[GitHub 프로필](https://github.com/Bell-Myeong)
