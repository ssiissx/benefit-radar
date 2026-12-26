# 혜택 레이더

보조금24와 온통청년에서 수집한 지원사업을 지역, 대상, 신청 기간에 따라 탐색하는 모바일 웹앱입니다. 추천 근거와 신청 원문을 확인하고 관심 사업을 이 브라우저에 모아 둘 수 있습니다.

[혜택 살펴보기](https://ssiissx.github.io/benefit-radar/)

## 실행과 데이터 관리

- 저장소에서 `python -m http.server 8000`을 실행하고 [로컬 화면](http://localhost:8000)을 엽니다. 이미 수집한 데이터로 화면을 볼 수 있습니다.
- 수집기는 `python -m pip install -r requirements.txt`로 준비합니다. `profile.example.json` 형식의 `PROFILE_JSON`과 출처별 `GOV24_API_KEY`, `YOUTH_API_KEY`를 환경 변수 또는 GitHub Actions Secrets로 설정합니다.
- `python collect.py`는 데이터를 갱신합니다. 텔레그램 알림을 쓰려면 `TELEGRAM_BOT_TOKEN`과 `TELEGRAM_CHAT_ID`를 설정합니다.
- 공개 저장소의 추천 결과와 추천 사유에서 개인 조건을 유추할 수 있습니다. 민감한 조건은 공개용 수집에 사용하지 마세요. 신청 자격과 기한은 반드시 기관 공고에서 확인하세요.

## 지원사업 탐색 범위 확대와 갱신 지연 안내

검색 결과를 40건씩 불러옵니다. 하단의 다음 보기 버튼으로 마지막 결과까지 확인할 수 있습니다. 데이터 갱신 후 48시간이 지나면 상단에 안내가 표시됩니다.

### 모바일 동작 확인

저장소 루트에서 Python과 Chromium으로 실행합니다.

```sh
python -m pip install playwright
python -m playwright install chromium
python tests/mobile.py
```
