# Java Spring Boot + Google ADK Fabrix Agent PoC

BA(Brity Automation) 에이전트를 Fabrix로 재구축하기 전에 검증하기 위한 멀티 에이전트 PoC입니다.

## 구조

```text
HTML 테스트 페이지
  -> Java Spring Boot 백엔드
  -> Python FastAPI Google ADK Agent 서버
  -> root_agent
  -> mail_search_agent
  -> search_mails Tool
  -> Mock Works 메일검색
```

```text
adk-fabrix-poc/
├─ backend-java/
└─ agent-python/
```

## Python Agent 서버 실행

```bash
cd agent-python
pip install -r requirements.txt
python main.py
```

실행 주소:

```text
http://localhost:8000
```

## Java 백엔드 실행

JDK 17 이상이 필요합니다. Gradle은 포함된 Gradle Wrapper가 자동으로 내려받아 실행합니다.

```bash
cd backend-java
./gradlew bootRun
```

실행 주소:

```text
http://localhost:8080
```

## 테스트 페이지

브라우저에서 다음 주소를 엽니다.

```text
http://localhost:8080
```

기본 질문:

```text
지난주 김철수한테 온 메일 찾아줘
```

기본 extraParams:

```json
{
  "userId": "loginUser001",
  "tenantId": "MOIS",
  "email": "user@mois.go.kr",
  "deptCode": "D001",
  "roles": ["USER"],
  "worksUserId": "loginUser001"
}
```

## API

### Java 백엔드

```http
POST /api/chat
Content-Type: application/json
```

Java 백엔드는 `extraParams.tenantId`로 `backend-java/src/main/resources/config/organizations.yaml`의 기관 설정을 조회한 뒤 Python Agent 서버의 `/agent/chat`을 호출합니다.

### Python Agent 서버

```http
POST /agent/chat
Content-Type: application/json
```

Python 서버는 `contents`, `extraParams`, `organizationConfig`를 runtime context에 저장합니다. `search_mails` Tool 인자는 질문에서 추출되는 검색 조건만 받으며, 사용자/기관 정보는 `common/runtime_context.py`를 통해 읽습니다.

## 테스트 시나리오

1. `tenantId=MOIS`, 질문 `지난주 김철수한테 온 메일 찾아줘`
   - Java 백엔드가 MOIS 기관 설정을 조회합니다.
   - Python `root_agent`가 `mail_search_agent`를 선택합니다.
   - `mail_search_agent`가 `search_mails` Tool을 호출합니다.
   - Mock Works 메일검색 결과가 반환됩니다.

2. `tenantId=TEST`
   - debug의 `query.systemId`가 `TEST_SYSTEM_ID`로 반환됩니다.
   - debug의 `query.domain`이 `test.go.kr`로 반환됩니다.

3. `tenantId=UNKNOWN`
   - Java 백엔드가 `기관 설정을 찾을 수 없습니다: tenantId=UNKNOWN` 오류 응답을 반환합니다.

4. `worksUserId` 변경
   - debug의 `query.worksUserId`에 변경된 값이 반영됩니다.

## 직접 호출 예시

```bash
curl -X POST http://localhost:8000/agent/chat \
  -H 'Content-Type: application/json' \
  -d '{
    "contents": ["지난주 김철수한테 온 메일 찾아줘"],
    "extraParams": {
      "userId": "loginUser001",
      "tenantId": "MOIS",
      "email": "user@mois.go.kr",
      "deptCode": "D001",
      "roles": ["USER"],
      "worksUserId": "loginUser001"
    },
    "organizationConfig": {
      "name": "행정안전부",
      "rootAgentId": "mois-root-agent",
      "works": {
        "baseUrl": "http://apisix-gateway.iop-api.svc.cluster.local",
        "systemId": "KCD74100MRST00001",
        "domain": "mois.go.kr",
        "timezone": "Asia/Seoul",
        "mailEnabled": true,
        "scheduleEnabled": true
      }
    }
  }'
```
