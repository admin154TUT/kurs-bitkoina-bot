#!/usr/bin/env python3
"""Публичный CLI: BTC/USDT (Binance), USD/RUB (ЦБ РФ) и расчёт BTC/RUB.

Не использует токены, не читает базу бота и не требует установки зависимостей.
Данные носят информационный характер и не являются инвестиционной рекомендацией.
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

BINANCE_URLS = (
    "https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT",
    "https://api1.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT",
    "https://api2.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT",
)
CBR_URL = "https://www.cbr-xml-daily.ru/daily_json.js"
MSK = timezone(timedelta(hours=3))


def get_json(url: str, timeout: float = 15) -> dict:
    req = urllib.request.Request(url, headers={
        "User-Agent": "kurs-bitkoina-bot-docs/1.0",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_bitcoin() -> dict | None:
    for url in BINANCE_URLS:
        try:
            data = get_json(url, 12)
            return {
                "last": float(data["lastPrice"]),
                "change_percent": float(data.get("priceChangePercent", 0)),
                "high": float(data.get("highPrice", 0)),
                "low": float(data.get("lowPrice", 0)),
                "source": "Binance · BTC/USDT",
            }
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError, json.JSONDecodeError):
            continue
    return None


def fetch_dollar() -> dict | None:
    try:
        data = get_json(CBR_URL, 15)
        usd = data["Valute"]["USD"]
        return {
            "value": float(usd["Value"]),
            "previous": float(usd["Previous"]),
            "date": str(data.get("Date", ""))[:10],
            "change_percent": ((float(usd["Value"]) - float(usd["Previous"]))
                               / float(usd["Previous"]) * 100),
            "source": "ЦБ РФ · USD/RUB",
        }
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, json.JSONDecodeError):
        return None


def snapshot() -> dict:
    bitcoin = fetch_bitcoin()
    dollar = fetch_dollar()
    rub = bitcoin["last"] * dollar["value"] if bitcoin and dollar else None
    return {
        "fetched_at": datetime.now(MSK).isoformat(timespec="seconds"),
        "bitcoin_usdt": bitcoin,
        "usd_rub": dollar,
        "bitcoin_rub_estimate": rub,
    }


def fmt(value: float, digits: int = 2) -> str:
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def print_text(data: dict) -> None:
    print("Курс биткоина и доллара")
    btc = data.get("bitcoin_usdt")
    usd = data.get("usd_rub")
    if btc:
        print(f"BTC/USDT: ${fmt(btc['last'])} · за сутки {btc['change_percent']:+.2f}%")
        print(f"Максимум ${fmt(btc['high'])} · минимум ${fmt(btc['low'])}")
    else:
        print("BTC/USDT: Binance сейчас недоступен")
    if usd:
        print(f"USD/RUB ЦБ РФ: {fmt(usd['value'], 4)} ₽ · за день {usd['change_percent']:+.2f}%")
        print(f"Дата курса ЦБ: {usd['date']}")
    else:
        print("USD/RUB: ЦБ РФ сейчас недоступен")
    if data.get("bitcoin_rub_estimate"):
        print(f"Расчётный BTC/RUB: ≈ {fmt(data['bitcoin_rub_estimate'], 0)} ₽")
    print(f"Обновлено: {data['fetched_at']}")


def main() -> int:
    parser = argparse.ArgumentParser(description="BTC/USDT, USD/RUB и расчётный BTC/RUB")
    parser.add_argument("--json", action="store_true", help="вывести JSON")
    args = parser.parse_args()
    data = snapshot()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print_text(data)
    return 0 if data.get("bitcoin_usdt") or data.get("usd_rub") else 1


if __name__ == "__main__":
    raise SystemExit(main())
