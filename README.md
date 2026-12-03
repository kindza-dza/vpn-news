# vpn-news
Ежедневная сводка канала @kindzadzavpn.

- `posts/ГГГГ-ММ-ДД.json` — утренний выпуск (09:00), `posts/ГГГГ-ММ-ДД-pm.json` — вечерний (20:00), `date` равен имени файла: `{"date","text","links","followup"}` (text — HTML Telegram, без рекламы)
- `reserve/*.json` + `reserve/index.json` — запасные посты без привязки к дате
- `history.json` — что уже готовилось: `[{"date","links","topics"}]`
- `check.py` — проверка перед отправкой в репозиторий
