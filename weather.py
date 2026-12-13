# 작성: 2026-12-13 20:12
"""부산 북구 화명동의 날씨와 미세먼지를 가져와 weather.txt에 덧붙여 저장합니다.

실행 방법: python weather.py
데이터 출처: Open-Meteo (https://open-meteo.com) - API 키 필요 없음
"""

import json
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

# ── 바꾸고 싶으면 여기만 고치세요 ─────────────────────────
PLACE = "부산 북구 화명동"
LATITUDE = 35.2327
LONGITUDE = 129.0107
OUTPUT = Path(__file__).resolve().parent / "weather.txt"
TRIES = 3          # 실패하면 최대 몇 번까지 시도할지
WAIT_SECONDS = 10  # 다시 시도하기 전에 기다리는 시간(초)
# ─────────────────────────────────────────────────────────

LOCATION = f"latitude={LATITUDE}&longitude={LONGITUDE}&timezone=Asia%2FSeoul"
WEATHER_URL = (
    f"https://api.open-meteo.com/v1/forecast?{LOCATION}&forecast_days=1&wind_speed_unit=ms"
    "&current=temperature_2m,apparent_temperature,relative_humidity_2m,weather_code,wind_speed_10m"
    "&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max"
)
AIR_URL = f"https://air-quality-api.open-meteo.com/v1/air-quality?{LOCATION}&current=pm10,pm2_5"

# 날씨 코드(WMO 국제 표준 번호)를 한국어로 바꾸는 표
WEATHER_NAMES = {
    0: "맑음", 1: "대체로 맑음", 2: "구름 조금", 3: "흐림",
    45: "안개", 48: "서리 안개",
    51: "약한 이슬비", 53: "이슬비", 55: "강한 이슬비",
    56: "약한 어는 이슬비", 57: "강한 어는 이슬비",
    61: "약한 비", 63: "비", 65: "강한 비",
    66: "약한 어는 비", 67: "강한 어는 비",
    71: "약한 눈", 73: "눈", 75: "강한 눈", 77: "싸락눈",
    80: "약한 소나기", 81: "소나기", 82: "강한 소나기",
    85: "약한 소낙눈", 86: "강한 소낙눈",
    95: "뇌우", 96: "우박을 동반한 뇌우", 99: "강한 우박을 동반한 뇌우",
}

# 한국 환경부 기준: (좋음, 보통, 나쁨)의 최댓값. 넘으면 매우나쁨
PM10_LIMITS = (30, 80, 150)
PM25_LIMITS = (15, 35, 75)


def fetch(url):
    """주소에서 데이터를 받아옵니다. 실패하면 잠시 쉬었다가 다시 시도합니다."""
    for attempt in range(1, TRIES + 1):
        try:
            with urllib.request.urlopen(url, timeout=20) as response:
                return json.load(response)
        except (OSError, ValueError):
            if attempt == TRIES:
                raise
            time.sleep(WAIT_SECONDS)


def show(value, unit, digits=1):
    """숫자에 단위를 붙입니다. 값이 비어 있으면 '정보 없음'으로 적습니다."""
    return "정보 없음" if value is None else f"{value:.{digits}f}{unit}"


def dust(value, limits):
    """미세먼지 수치와 등급을 함께 적습니다."""
    if value is None:
        return "정보 없음"
    value = round(value)
    for limit, grade in zip(limits, ("좋음", "보통", "나쁨")):
        if value <= limit:
            break
    else:
        grade = "매우나쁨"
    return f"{value}㎍/㎥ {grade}"


def weather_lines():
    data = fetch(WEATHER_URL)
    now, today = data["current"], data["daily"]
    code = now["weather_code"]
    return [
        f"날씨: {WEATHER_NAMES.get(code, f'알 수 없음(코드 {code})')}"
        f" / 현재 {show(now['temperature_2m'], '°C')}"
        f" (체감 {show(now['apparent_temperature'], '°C')})",
        f"오늘: 최저 {show(today['temperature_2m_min'][0], '°C')}"
        f" / 최고 {show(today['temperature_2m_max'][0], '°C')}"
        f" / 강수확률 {show(today['precipitation_probability_max'][0], '%', 0)}",
        f"습도: {show(now['relative_humidity_2m'], '%', 0)}"
        f" / 바람: {show(now['wind_speed_10m'], 'm/s')}",
    ]


def air_lines():
    now = fetch(AIR_URL)["current"]
    return [
        f"미세먼지(PM10): {dust(now['pm10'], PM10_LIMITS)}",
        f"초미세먼지(PM2.5): {dust(now['pm2_5'], PM25_LIMITS)}",
    ]


def main():
    lines = [f"[{datetime.now():%Y-%m-%d %H:%M}] {PLACE}"]
    ok = True
    # 한쪽이 실패해도 다른 쪽 정보는 저장합니다.
    for name, get_lines in (("날씨", weather_lines), ("미세먼지", air_lines)):
        try:
            lines += get_lines()
        except (OSError, ValueError, KeyError, IndexError) as error:
            ok = False
            lines.append(f"{name}: 가져오기 실패 ({error})")

    text = "\n".join(lines) + "\n"
    with OUTPUT.open("a", encoding="utf-8") as file:
        file.write(text + "\n")

    if sys.stdout:  # 화면 없이 자동 실행될 때는 출력하지 않습니다.
        sys.stdout.reconfigure(errors="replace")
        print(text + f"저장 위치: {OUTPUT}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
