# Day 03 — systemd 및 OpenSSH 서비스 관리

**실습일:** 2026-12-31  
**상태:** 완료 (실행 결과 확인)

## 목표

Linux의 서비스 관리 체계를 이해하고 OpenSSH를 설치하여 로컬 접속만 허용합니다. 설정 검사, 실제 인증, 서비스 기동·중지·재시작, 포트 수신 및 로그를 통해 동작을 검증합니다.

## 환경 및 초기 상태

| 항목 | 실제 확인 결과 |
| --- | --- |
| OS | Ubuntu 24.04.5 LTS / Windows WSL2 |
| systemd | 255.4-1ubuntu8.17 |
| 시스템 상태 | running |
| 초기 실행 중인 서비스 | 14개 |
| 초기 OpenSSH 서버 | 미설치 |
| 초기 TCP 22번 포트 | 수신 없음 |
| 설치된 OpenSSH 서버 | 1:9.6p1-3ubuntu13.20 |

```bash
systemctl --version
systemctl is-system-running
systemctl list-units --type=service --state=running
dpkg -l openssh-server
systemctl status ssh.service ssh.socket --no-pager
ss -lnt
```

SSH 설치 전 서비스와 포트 점유를 확인했습니다. 기존 서비스 목록에서는 cron, rsyslog, systemd-journald, systemd-resolved 등을 확인했습니다.

## 1. 설치 및 로컬 수신 범위 제한

Ubuntu 24.04의 SSH는 기본적으로 systemd 소켓 활성화를 사용합니다. 실습에서는 외부 인터페이스 대신 IPv4 루프백 주소 `127.0.0.1:22`만 수신하도록 설정합니다. 별도 드롭인 설정을 사용하고 기본 설정 파일 전체를 덮어쓰지 않습니다.

참고 구성:
- [ssh.socket 드롭인](config/ssh.socket.d/99-lab-local.conf)
- [sshd 설정 스니펫](config/sshd_config.d/99-lab-local.conf)

위 파일은 실습에 사용한 설정 절차와 실제 검증된 유효 설정을 바탕으로 작성한 재현용 예시이며, 기기의 원본 파일을 직접 복사한 것은 아닙니다.

```bash
sudo apt update
sudo apt install -y openssh-server
sudo systemctl daemon-reload
sudo systemctl stop ssh.service ssh.socket
sudo systemctl enable --now ssh.socket
systemctl status ssh.socket --no-pager
sudo ss -lntp '( sport = :22 )'
```

설치 로그에서 신규 패키지 5개 설치 및 openssh-client 업그레이드를 확인했습니다. 소켓은 `active (listening)` 상태였으며 실제 로컬 수신 주소는 `127.0.0.1:22`였습니다. 드롭인과 systemd generator가 만든 `addresses.conf`가 모두 표시되었습니다.

## 2. 문제 해결: 설정 검사 실패

| 항목 | 내용 |
| --- | --- |
| 증상 | `sudo sshd -t` 실패 |
| 오류 | `Missing privilege separation directory: /run/sshd` |
| 확인된 원인 | SSH 데몬 검사 시 필요한 런타임 디렉터리가 존재하지 않음 |
| 조치 | root 소유, 0755 모드로 디렉터리 생성 |
| 검증 | 설정 검사 성공 후 실제 SSH 로그인 성공 |

```bash
sudo install -d -m 0755 -o root -g root /run/sshd
sudo sshd -t && echo "SSH configuration OK"
sudo sshd -T | grep -E '^(listenaddress|permitrootlogin|passwordauthentication) '
```

실제 출력:

```text
SSH configuration OK
listenaddress 127.0.0.1:22
permitrootlogin no
passwordauthentication yes
```

`/run`은 런타임 영역이므로 이 조치는 현재 실행 환경을 위한 것입니다. 재부팅 후 상태나 지속성을 검증한 결과는 아닙니다. root 직접 로그인은 비활성화했으며 비밀번호 인증은 이번 로컬 실습에서만 사용했습니다.

## 3. SSH 실제 접속 검증

```bash
sudo ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
ssh -o HostKeyAlgorithms=ssh-ed25519 "$(whoami)@127.0.0.1"
```

서버의 ED25519 공개 호스트 키 지문과 최초 접속 시 표시된 지문이 일치함을 확인하고 등록했습니다. 일반 사용자 비밀번호 인증에 성공하여 Ubuntu 셸이 열렸습니다.

SSH 세션에서:
```bash
whoami
echo "$SSH_CONNECTION"
exit
```

관찰 결과: 로그인 계정 일치, 연결 출발지·목적지 모두 `127.0.0.1`, 서버 포트 22, 정상 로그아웃. 계정명, 지문 및 임시 클라이언트 포트는 공개 기록에서 제외했습니다.

## 4. 서비스 상태 및 소켓 제어

```bash
systemctl is-active ssh.service
systemctl is-active ssh.socket
sudo systemctl stop ssh.socket ssh.service
sudo ss -lntp '( sport = :22 )'
sudo systemctl start ssh.socket
sudo systemctl restart ssh.socket
systemctl status ssh.socket --no-pager
sudo ss -lntp '( sport = :22 )'
```

| 단계 | 실제 관찰 결과 |
| --- | --- |
| 첫 SSH 접속 종료 후 | ssh.service, ssh.socket 모두 active |
| 두 유닛 중지 | TCP 22번 수신 항목 없음 |
| 소켓 시작 및 재시작 | ssh.socket active (listening) |
| 최종 포트 확인 | systemd가 127.0.0.1:22에서 수신 |

`ssh.socket`은 연결을 기다리고, 접속 요청이 오면 `ssh.service`를 활성화합니다. 따라서 소켓 수신과 데몬 실행 상태는 구분하여 점검합니다.

## 5. 서비스 로그 확인

```bash
sudo journalctl -u ssh.service -u ssh.socket -n 30 --no-pager
```

실제 로그에서 다음 사건을 확인했습니다.

| 사건 | 검증 근거 (발췌 또는 요약) |
| --- | --- |
| 소켓 수신 | Listening on ssh.socket |
| 연결에 따른 데몬 기동 | Started ssh.service |
| 인증 성공 | Accepted password (계정명·임시 포트 제외) |
| 서비스 종료 | Received signal 15; terminating |
| 소켓 종료 및 재활성화 | Closed ssh.socket → Listening on ssh.socket |

## 6. 완료 기준과 한계

- [x] systemd 및 초기 서비스 상태 확인
- [x] OpenSSH 설치 및 로컬 수신 범위 확인
- [x] 설정 검사 오류 해결 및 유효 설정 확인
- [x] 호스트 키 비교 및 일반 사용자 SSH 인증 성공
- [x] 소켓 중지·시작·재시작 및 포트 상태 확인
- [x] 서비스·인증 로그 확인

같은 WSL2 인스턴스 내부의 로컬 SSH 연결을 검증했습니다. 외부 호스트 접속, 공개키 사용자 인증, 재부팅 후 지속성 및 소켓 재시작 이후의 별도 재로그인은 이번 실습에서 검증하지 않았습니다. 재시작 후에는 실제 포트 수신 상태를 확인했습니다. 외부 접속을 허용하는 실서비스 구성은 별도 접근 제어와 키 인증 검토가 필요합니다.

계정명, 호스트명, 내부 인터페이스 IP, 호스트 키 지문, 임시 클라이언트 포트 및 원시 전체 로그는 공개하지 않습니다.

**다음 실습:** WSL2 네트워크, IP·라우팅·DNS·포트 점검.

참고: [Ubuntu 24.04 LTS 릴리스 노트 — OpenSSH](https://documentation.ubuntu.com/release-notes/24.04/#openssh)
