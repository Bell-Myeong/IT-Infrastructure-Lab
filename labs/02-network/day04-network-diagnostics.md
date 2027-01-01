# Day 04 — Linux 네트워크 점검 및 DNS 장애 진단

**실습일:** 2027-01-01  
**상태:** 실습 완료 (일부 도메인 DNS 장애의 근본 원인은 미확정)

## 목표

Ubuntu WSL2의 IP·서브넷·라우팅·DNS 및 TCP 서비스 접속 상태를 확인하고, 실제로 발생한 도메인 조회 실패의 범위를 단계적으로 좁힙니다.

## 1. 네트워크 환경 및 경로 확인

```bash
ip -br link
ip -br -4 addr
ip -4 addr
ip -4 route
ip -4 route get 1.1.1.1
```

| 항목 | 실제 관찰 결과 |
| --- | --- |
| 루프백 인터페이스 | lo, UP 플래그 확인 |
| 네트워크 인터페이스 | eth0, UP |
| IPv4 | 사설 IPv4 주소, /20 접두사 |
| 서브넷 마스크 | 255.255.240.0 |
| 이론상 일반 호스트 주소 수 | 4,094 (네트워크·브로드캐스트 제외) |
| 기본 경로 | eth0의 동일 서브넷 내 게이트웨이 |
| 외부 목적지 경로 | 1.1.1.1로 향하는 경로에 동일 게이트웨이 사용 확인 |
| eth0 MTU | 1404 |

실제 네트워크 주소와 브로드캐스트 주소를 계산하여 호스트 및 게이트웨이가 같은 /20 범위임을 확인했습니다. /20은 호스트 비트 12개로 구성됩니다. 이론상 사용 가능한 호스트 주소 수와 실제 WSL2에 할당 가능한 주소 수는 다를 수 있습니다.

```mermaid
flowchart LR
    W["Ubuntu WSL2 / eth0"] --> G["기본 게이트웨이"]
    G --> I["외부 IP 목적지"]
    W -.-> D["WSL DNS 설정"]
    D -.-> R["Windows DNS 조회 경로"]
```

위 그림은 관찰된 경로와 DNS 점검 대상을 단순화한 개념도입니다. NAT 모드 등 WSL2의 세부 네트워킹 설정은 직접 확인하지 않았습니다. 내부 주소와 MAC 주소는 공개 문서에서 제외합니다.

## 2. 연결 및 DNS 초기 점검

```bash
cat /etc/resolv.conf
resolvectl status
getent ahostsv4 example.com
ping -c 3 -W 2 127.0.0.1
ping -c 3 -W 2 1.1.1.1
ping -c 3 -W 2 example.com
curl -I --connect-timeout 5 --max-time 10 https://example.com
```

| 대상 | 실제 결과 |
| --- | --- |
| 루프백 ICMP | 3/3 응답, 손실률 0%, 평균 RTT 0.042 ms |
| 외부 IP ICMP | 3/3 응답, 손실률 0%, 평균 RTT 16.377 ms |
| DNS 설정 | WSL 자동 생성 resolv.conf, 기본 DNS 터널링 주소와 일치 |
| systemd-resolved | active |
| example.com | 이름 해석 실패 |
| example.com HTTPS | curl 오류 28 — DNS 해석 시간 초과 |
| getent 재시도 | 종료 코드 2, 응답 주소 없음 |

외부 IP가 응답했으므로 실습 시점에 해당 IP까지 통신할 수 있음을 확인했습니다. 단일 ICMP 측정으로 모든 인터넷 경로가 정상임을 보장하지는 않습니다.

## 3. 장애 사례 — 일부 도메인 DNS 조회 실패

### 증상 및 비교 확인

Windows용 명령을 Ubuntu 셸에서 직접 입력했을 때는 명령을 찾지 못했습니다. Windows 실행 파일을 명시한 WSL 상호운용 방식으로 같은 Windows 호스트의 DNS 조회를 확인했습니다.

```bash
powershell.exe -NoProfile -Command "Resolve-DnsName example.com -Type A -DnsOnly"
nslookup.exe example.com
nslookup.exe github.com
nslookup.exe example.com 1.1.1.1
nslookup.exe example.com 8.8.8.8
nslookup.exe example.org
nslookup.exe example.com
```

| 조회 환경 | 대상 | 관찰 결과 |
| --- | --- | --- |
| Windows 기본 resolver | example.com | 시간 초과 (재시도에서도 동일) |
| Windows 기본 resolver | github.com | IPv4 응답 |
| Windows 기본 resolver | example.org | IPv4 및 IPv6 응답 |
| Windows, Cloudflare DNS 지정 | example.com | 시간 초과 |
| Windows, Google DNS 지정 | example.com | 시간 초과 |

Windows에서도 동일 도메인 조회 실패를 관찰했으므로 WSL2만의 장애로 단정할 수 없습니다. 두 공개 DNS로의 조회 실패 역시 해당 DNS 서버 자체의 장애나 차단을 증명하지는 않습니다.

### 서비스 교차 검증

```bash
getent ahostsv4 github.com
getent ahostsv4 archive.ubuntu.com
getent ahostsv4 www.google.com
curl -I --connect-timeout 5 --max-time 10 https://github.com
curl -I --connect-timeout 5 --max-time 10 https://archive.ubuntu.com/ubuntu/
```

| 도메인 | IPv4 이름 해석 | HTTPS 검증 |
| --- | --- | --- |
| github.com | 성공 | HTTP/2 200 |
| archive.ubuntu.com | 성공 | HTTP/1.1 200 OK |
| www.google.com | 성공 | 미실시 |
| example.com | 실패 | DNS 해석 제한 시간 초과 |

**판단:** 확인한 다른 도메인의 DNS와 두 HTTPS 서비스가 정상 응답했으므로 DNS 전체 장애보다는 특정 조회 대상에서 관찰된 실패로 범위를 좁혔습니다.

**조치 및 한계:** 정상적인 설정을 임의로 변경하지 않고 대체 서비스 검증으로 실습을 계속할 수 있음을 확인했습니다. DNS 서버 변경·캐시 초기화의 실제 적용 여부는 검증하지 않았으며 example.com의 정확한 원인과 복구는 확인하지 못했습니다. 이 사례를 완전 복구로 기록하지 않습니다.

## 4. 로컬 TCP 포트 점검

```bash
systemctl is-active ssh.socket
sudo ss -lntp
python3 tcp-port-check.py
```

[재현용 TCP 확인 스크립트](tcp-port-check.py)는 실습에서 실행한 Python 코드입니다. 저장된 파일 형태로 재구성했습니다.

| 항목 | 결과 |
| --- | --- |
| ssh.socket | active |
| 127.0.0.1:22 | 수신 중, TCP 연결 성공 |
| 127.0.0.1:22222 | 수신 항목 없음, 연결 거부 (Errno 111) |

TCP 연결 검증은 SSH 인증 자체를 검증하는 시험이 아닙니다. SSH 로그인은 Day 03에서 별도로 수행했습니다. 두 포트의 차이를 통해 수신 서비스가 있는 경우와 없는 경우의 결과를 확인했습니다.

## 5. 장애 진단 기준

| 증상 | 우선 확인할 항목 |
| --- | --- |
| IP 또는 인터페이스 상태 이상 | IP 할당, 인터페이스 상태 |
| 외부 IP 연결 문제 | 경로, 게이트웨이, 필터링 |
| IP 통신 가능·이름 해석 실패 | DNS 설정, 호스트 DNS, 복수 도메인 |
| Connection refused | 해당 포트 수신 상태 및 서비스 |
| Connection timed out | 연결 경로, 방화벽 및 응답 지연 |

## 6. 완료 기준

- [x] IP·서브넷 및 라우팅 구조 확인
- [x] 루프백·외부 IP 연결 테스트
- [x] DNS 조회 실패를 발견하고 Windows와 WSL 결과 비교
- [x] 정상 DNS 및 HTTPS 서비스와 교차 검증
- [x] 정상·미사용 로컬 TCP 포트 결과 비교
- [x] 장애 분석 결과·미확정 범위 기록

다음 실습: Nginx 설치 및 로컬 HTTP 서비스 구성. Ubuntu 저장소 HTTPS 접근은 확인했으나 실제 패키지 설치는 다음 실습에서 검증합니다.

개인 계정명, 호스트명, 실제 내부 IP·게이트웨이·MAC 주소, DNS 제공자 식별 정보, HTTP 쿠키·세션 값 및 전체 응답 헤더는 공개하지 않습니다.

참고: [Microsoft Learn — WSL 문제 해결](https://learn.microsoft.com/ko-kr/windows/wsl/troubleshooting), [WSL 설정](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)
