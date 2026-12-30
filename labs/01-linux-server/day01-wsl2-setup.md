# Day 01 — Ubuntu WSL2 설치 및 환경 확인

**실습일:** 2026-12-30  
**상태:** 완료 (실행 결과 확인)

## 목표

Windows PC에서 독립된 Ubuntu WSL2 배포판을 사용하여 Linux 운영 실습 환경을 마련하고 OS, 커널, 초기화 시스템 및 패키지 관리 상태를 확인합니다.

## 환경

| 항목 | 확인 결과 |
| --- | --- |
| 호스트 | Windows |
| Linux 배포판 | Ubuntu 24.04.5 LTS (Noble Numbat) |
| 커널 | 6.18.33.2-microsoft-standard-WSL2 |
| PID 1 | systemd |
| 패키지 관리 | APT |

기존 Docker Desktop 및 Podman용 WSL 배포판은 별도로 존재하므로 이번 실습은 Ubuntu에서 진행했습니다.

## 실행 및 검증

| 명령 | 실제 관찰 결과 |
| --- | --- |
| `cat /etc/os-release` | Ubuntu 24.04.5 LTS, 코드명 noble |
| `uname -r` | 6.18.33.2-microsoft-standard-WSL2 |
| `ps -p 1 -o comm=` | systemd |
| `sudo apt update` | 패키지 목록 갱신 완료 |

APT 결과:

```text
Fetched 39.3 MB in 9s (4398 kB/s)
Reading package lists... Done
Building dependency tree... Done
Reading state information... Done
184 packages can be upgraded.
```

패키지 저장소에 접근해 인덱스를 가져올 수 있음을 확인했습니다. 실제 패키지 업그레이드는 이번 결과로 검증하지 않았습니다.

## 문제 해결 기록

- 증상: Ubuntu 셸에서 `wsl -d Ubuntu-24.04` 실행 시 `wsl: command not found`.
- 원인: Windows PowerShell에서 사용하는 WSL 실행 명령을 이미 접속된 Linux 셸에 입력했습니다.
- 확인: `/etc/os-release` 및 커널 출력으로 이미 Ubuntu WSL2에 접속된 상태임을 확인했습니다.
- 조치: Ubuntu 셸에서는 Linux 점검 명령을 직접 사용했습니다.
- 재검증: OS, WSL2 커널, systemd 및 APT 결과가 정상적으로 확인되었습니다.

## 결과

- [x] Ubuntu 실행 및 OS 버전 확인
- [x] WSL2 커널 확인
- [x] systemd 실행 확인
- [x] APT 인덱스 갱신 확인

다음 실습: Linux 사용자·그룹, 디스크·메모리, 파일 및 권한 관리.

> 실행 결과는 필요한 부분만 발췌했으며 개인 계정명, 호스트명 및 인증 입력은 제외했습니다. 설치 과정 자체의 로그와 패키지 업그레이드 결과는 포함하지 않습니다.
