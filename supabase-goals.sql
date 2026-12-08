-- Цілі: таблиця для даних застосунку (один рядок JSON на користувача).
-- Виконати один раз у Supabase → SQL Editor, у тому ж проєкті, що й Кухня.

create table if not exists public.goals_state (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  data       jsonb       not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

alter table public.goals_state enable row level security;

-- Кожен бачить і змінює лише свій рядок.
drop policy if exists "goals_state own select" on public.goals_state;
drop policy if exists "goals_state own insert" on public.goals_state;
drop policy if exists "goals_state own update" on public.goals_state;

create policy "goals_state own select" on public.goals_state
  for select using (auth.uid() = user_id);
create policy "goals_state own insert" on public.goals_state
  for insert with check (auth.uid() = user_id);
create policy "goals_state own update" on public.goals_state
  for update using (auth.uid() = user_id) with check (auth.uid() = user_id);

-- Доступ для увійдених користувачів (рядки все одно обмежені політиками вище).
grant select, insert, update on table public.goals_state to authenticated;
