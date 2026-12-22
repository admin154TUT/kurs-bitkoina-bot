# Курс биткоина • цена биткоина • курс доллара • BTC онлайн — @kurs_bitkoina_robot

[![Telegram bot](https://img.shields.io/badge/Telegram-@kurs_bitkoina_robot-2CA5E0?logo=telegram)](https://t.me/kurs_bitkoina_robot?start=s_gh)

**@kurs_bitkoina_robot** — Telegram-бот, который показывает курс биткоина в долларах с Binance и курс доллара к рублю по данным ЦБ РФ. Нажмите «Старт» — цена придёт сразу.

**Бот:** [@kurs_bitkoina_robot](https://t.me/kurs_bitkoina_robot?start=s_gh)  
**Страница:** https://sunomp3.net/bot-kurs-bitkoina.html  
**FAQ:** [FAQ-RU.md](FAQ-RU.md)
**AI-паспорт:** [AI_PASSPORT.md](AI_PASSPORT.md)
**Методология:** [METHODOLOGY.md](METHODOLOGY.md)

## Публичный CLI

В репозитории есть независимый скрипт без зависимостей:

```sh
python3 scripts/rates.py
python3 scripts/rates.py --json
```

Он берёт BTC/USDT с Binance, USD/RUB ЦБ РФ и считает BTC/RUB. Токен бота не нужен.

## Документация

- [AI-паспорт](AI_PASSPORT.md) и [ai-passport.json](ai-passport.json)
- [Методология](METHODOLOGY.md) · [Дисклеймер](DISCLAIMER.md)
- [FAQ](FAQ-RU.md) · [доп. FAQ](FAQ-EXTRA-RU.md) · [ответы на запросы](QUERY_ANSWERS.md)
- [Гайд](GUIDES_RU.md) · [Troubleshooting](TROUBLESHOOTING.md)
- [Сценарии](USE_CASES.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)
- [llms.txt](llms.txt)

## Что показывает

- **Bitcoin в долларах** — Binance, пара BTC/USDT.
- **Изменение за 24 часа**, максимум и минимум за сутки.
- **Курс доллара** — USD/RUB по данным ЦБ РФ, с датой курса.
- **Bitcoin в рублях** — расчётный курс: BTC/USDT × USD/RUB.
- Время последнего обновления по Москве.

Цена запрашивается заново по кнопке «🔄 Обновить курс» или команде `/price`.
Команда `/start` сразу присылает курс биткоина и доллара, `/help` — справку.

## Как пользоваться

1. Откройте [@kurs_bitkoina_robot](https://t.me/kurs_bitkoina_robot?start=s_gh).
2. Нажмите «Старт».
3. Получите цену BTC/USDT, изменение за сутки, USD/RUB ЦБ РФ и расчётный BTC/RUB.
4. Для обновления нажмите кнопку или отправьте `/price`.

## Источники

- **Binance** — последняя цена и статистика за 24 часа по паре BTC/USDT.
- **ЦБ РФ** — USD/RUB из ежедневных официальных данных.
- **BTC/RUB** — расчёт: цена BTC/USDT × курс USD/RUB.

USDT — стейблкоин, привязанный к доллару США. На разных биржах цена биткоина может отличаться. Данные показываются на момент запроса; автоматической ленты в чате нет.

## Чего бот не делает

- Не торгует и не проводит сделки.
- Не даёт сигналы, прогнозы и инвестиционные рекомендации.
- Не гарантирует будущий курс.
- Не связан с Binance и ЦБ РФ.
- Не является официальным курсом биржи или регулятора.

## Частые вопросы

**Как узнать курс биткоина в долларах?**  
Откройте @kurs_bitkoina_robot и нажмите /start.

**Откуда данные?**  
Цена биткоина — Binance (BTC/USDT), курс доллара — ЦБ РФ (USD/RUB).

**Это бесплатно?**  
Да, регистрация и аккаунт на бирже не нужны.

**Как обновить цену?**  
Кнопка «🔄 Обновить курс» под сообщением или команда /price.

**Показывает ли бот курс доллара?**  
Да, USD/RUB от ЦБ РФ и расчётный курс Bitcoin в рублях.

**Это финансовый совет?**  
Нет. Данные носят информационный характер.

## English summary

**@kurs_bitkoina_robot** is a Telegram bot showing the Bitcoin price in USD from Binance (BTC/USDT), its 24-hour change and daily high/low, the USD/RUB rate from the Central Bank of Russia, and a derived BTC/RUB price. It is free, requires no registration, and is not financial advice.

## Keywords

курс биткоина, цена биткоина, курс биткоина сегодня, курс биткоина в долларах, курс BTC, цена BTC, курс доллара, курс доллара сегодня, USD/RUB, биткоин в рублях, сколько стоит биткоин, bitcoin price USD, bitcoin rate Telegram bot, USD RUB rate

## Другие боты сети

- [@sunoMP3bot](https://t.me/sunoMP3bot) — Suno | Скачать музыку в Telegram
- [@SunoWavBot](https://t.me/SunoWavBot) — Скачать трек из Suno | WAV
- [@SunoTextBot](https://t.me/SunoTextBot) — Обрезать песню, музыку — онлайн бесплатно
- [@perevod_robot_bot](https://t.me/perevod_robot_bot) — Переводчик онлайн: перевести текст, перевод, фото — бесплатно

[Все боты и запросы](https://sunomp3.net/vse-boty-i-zaprosy.html)

## Disclaimer

Информационный сервис. Не является финансовой рекомендацией и не связан с Binance или ЦБ РФ.

Лицензия: CC BY 4.0 (LICENSE).
