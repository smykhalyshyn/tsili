-- Telegram feedback notifications (Edge Function feedback-notify, shared by Кухня and Цілі).
-- The function remembers the developer's Telegram chat in notify_settings; it runs as service_role,
-- which needs read/write on that table (without it the chat was only found via recent bot updates and
-- notifications stopped once Telegram dropped them, ~24 h).
grant select, insert, update on table public.notify_settings to service_role;

-- Secrets used by the function (Edge Functions → Secrets):
--   TELEGRAM_BOT_TOKEN        — bot for Кухня (and fallback)
--   TELEGRAM_BOT_TOKEN_TSILI  — separate bot for Цілі (items with context.app = 'tsili')
