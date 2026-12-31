# Lab 01 — Linux 환경 구축 및 기본 운영

> Ubuntu WSL2 환경, 시스템 자원, 사용자·권한 및 로컬 SSH 서비스 검증 완료.

## 목표

Windows에서 별도 Ubuntu WSL2 배포판을 준비하고 OS, 시스템 자원, 사용자, 파일 권한 및 서비스 상태를 확인합니다.

## Day 01 — 환경 준비

Windows PowerShell에서 배포판을 확인하고 Ubuntu가 없는 경우에만 설치합니다.

```powershell
wsl --list --verbose
wsl --list --online
wsl --install -d Ubuntu-24.04
wsl -d Ubuntu-24.04
```

기존 Docker Desktop 및 Podman 배포판의 삭제나 기본 배포판 변경은 필요하지 않습니다. Ubuntu 셸에 접속한 후에는 다음 Linux 명령을 실행합니다.

```bash
cat /etc/os-release
uname -r
ps -p 1 -o comm=
sudo apt update
```

**실제 결과:** [Day 01 환경 확인 기록](day01-wsl2-setup.md)

## Day 02 — 사용자·그룹·파일 권한 및 시스템 점검 (완료)

Ubuntu의 Linux 홈 디렉터리에서 실습합니다. Windows 마운트 경로(/mnt/c 등)는 Linux 파일 권한이 다르게 적용될 수 있으므로 실습 파일은 홈에 생성합니다.

```bash
cd ~
uptime
free -h
df -h /
whoami
id
groups
mkdir -p ~/infra-lab/day02
cd ~/infra-lab/day02
echo "IT Infrastructure Lab" > test.txt
ls -l test.txt
cat test.txt
chmod 640 test.txt
ls -l test.txt
chmod 600 test.txt
ls -l test.txt
stat test.txt
```

640 및 600 권한의 차이, 사용자와 그룹, 시스템 자원 상태를 설명합니다. 실습 파일 외 기존 시스템 파일의 권한은 변경하지 않습니다.

**실제 결과:** [Day 02 Linux 기본 운영 기록](day02-linux-basics.md)

## Day 03 — systemd 및 SSH (완료)

OpenSSH 설치, 루프백 주소 수신 제한, 설정 검사 및 오류 해결, 실제 로컬 인증, 소켓 시작·중지·재시작과 로그 확인을 수행했습니다. 외부 공개 및 외부 호스트 접속은 실습 대상이 아닙니다.

**실제 결과:** [Day 03 systemd 및 SSH 기록](day03-systemd-ssh.md)

**재현용 설정:** [소켓 드롭인](config/ssh.socket.d/99-lab-local.conf) · [SSH 설정 스니펫](config/sshd_config.d/99-lab-local.conf)

## 검증 체크리스트

- [x] Ubuntu 접속 및 OS·커널 정보 확인
- [x] systemd 및 APT 확인
- [x] 메모리·디스크 상태 확인
- [x] 사용자·그룹 및 파일 권한 확인
- [x] SSH 서비스 및 로컬 접속 검증
- [x] Day 01~02 실습 결과 기록
- [x] Day 03 실습 및 문제 해결 기록

실제 실행 결과만 [실습 기록 양식](../../templates/lab-record.md)에 맞춰 작성하고 개인 정보 및 인증 정보는 공개하지 않습니다. 이후 네트워크 실습으로 이어집니다.
