# Lab 01 — Linux 서버 환경 구축 및 SSH 접속

> 상태: 준비 단계. 아래 절차는 실습 가이드이며, 실행·검증 결과는 아직 기록되지 않았습니다.

## 목표

Ubuntu Server 가상머신을 준비하고, OS·네트워크·사용자·파일 권한·서비스 상태를 점검한 뒤 호스트 PC에서 SSH로 접속합니다.

## 1. 실습 환경 준비

- Ubuntu Server LTS 설치 이미지와 가상화 도구를 준비합니다.
- VM 권장 초기 설정: 2 vCPU, RAM 2~4GB, 디스크 20GB 이상 (PC 자원에 따라 조정).
- NAT와 호스트 전용 네트워크 등 해당 가상화 도구에서 지원하는 격리된 실습 네트워크를 선택합니다.
- 외부 인터넷에서 VM에 접근할 수 있도록 포트를 공개하거나 공유기 설정을 변경하지 않습니다.
- 설치 후 VM 스냅샷을 만들어 복구 지점을 준비합니다.

## 2. OS 및 기본 시스템 상태 점검

아래 명령은 준비한 Ubuntu VM의 터미널에서 실행합니다.

```bash
cat /etc/os-release
uname -r
uptime
free -h
df -h
ip -br address
ip route
```

확인 항목: OS 버전, 커널, 메모리·디스크 사용량, VM 인터페이스 및 기본 경로.

## 3. 사용자 및 파일 권한 확인

현재 계정과 그룹, 실습 파일 권한을 확인합니다. 기존 시스템 파일의 권한은 변경하지 않습니다.

```bash
whoami
id
mkdir -p ~/infra-lab
touch ~/infra-lab/sample.txt
chmod 640 ~/infra-lab/sample.txt
ls -l ~/infra-lab/sample.txt
stat ~/infra-lab/sample.txt
```

- 640 권한이 소유자·그룹·기타 사용자에게 무엇을 허용하는지 설명합니다.
- 운영 계정과 관리자 권한의 차이를 기록합니다.

## 4. SSH 및 서비스 관리

실습 VM에서만 실행합니다. 이미 SSH가 설치되어 있다면 설치 단계는 생략합니다.

```bash
sudo apt update
sudo apt install openssh-server
sudo systemctl enable --now ssh
systemctl status ssh --no-pager
ss -lnt
```

호스트 PC에서 실습용 VM의 사용자 이름과 접근 가능한 IP를 사용해 연결합니다. 다음 값은 실제 실습 환경에 맞춰 변경합니다.

```bash
ssh <VM사용자명>@<VM의실습IP>
```

첫 접속 시 호스트 키는 VM의 지문과 대조한 뒤 수락합니다. 최초 접속 오류가 있으면 VM의 SSH 서비스 상태, IP 주소, 가상화 네트워크 모드 및 포트 연결 상태를 순서대로 확인합니다. 인증 정보를 저장소에 기록하거나 시스템 방화벽을 통째로 끄지 않습니다.

## 5. 결과 검증 체크리스트

- [ ] Ubuntu VM 설치 완료 및 OS 정보 기록
- [ ] 메모리·디스크·네트워크 인터페이스 확인
- [ ] 사용자 및 파일 권한 확인
- [ ] SSH 서비스 active 확인
- [ ] 호스트 PC에서 SSH 접속 확인
- [ ] 시스템 변경 사항과 확인 결과를 기록

## 6. 결과 및 증빙

아직 수행 전입니다. 실제 검증 후 [실습 기록 양식](../../templates/lab-record.md)을 복사하여 이 폴더의 `result.md`에 작성합니다. 실행 환경 및 명령 결과는 필요한 부분만 정리하고 민감정보는 가립니다.

## 7. 다음 실습

IP 주소, 서브넷, DNS, 포트 및 네트워크 연결 문제를 확인하는 실습으로 이어집니다.
