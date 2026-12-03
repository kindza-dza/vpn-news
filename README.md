# vpn-news
Ежедневная сводка канала @kindzadzavpn.

- `posts/ГГГГ-ММ-ДД.json` — пост дня: `{"date","text","links","followup"}` (text — HTML Telegram, без рекламы)
- `reserve/*.json` + `reserve/index.json` — запасные посты без привязки к дате
- `history.json` — что уже готовилось: `[{"date","links","topics"}]`
- `check.py` — проверка перед отправкой в репозиторий
