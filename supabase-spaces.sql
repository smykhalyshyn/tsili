-- Цілі: спільні програми й цілі.
-- Один рядок = одна спільна програма (разом з її цілями, задачами, критеріями, замірами, статусами)
-- або одна спільна самостійна ціль. Доступ: власник і люди, чиї пошти є в members.

create table if not exists public.goals_spaces (
  id          uuid primary key default gen_random_uuid(),
  owner       uuid not null default auth.uid() references auth.users (id) on delete cascade,
  owner_email text not null default lower(coalesce(auth.jwt() ->> 'email', '')),
  members     text[] not null default '{}',
  data        jsonb not null default '{}'::jsonb,
  updated_at  timestamptz not null default now()
);

alter table public.goals_spaces enable row level security;

drop policy if exists "goals_spaces read" on public.goals_spaces;
drop policy if exists "goals_spaces insert" on public.goals_spaces;
drop policy if exists "goals_spaces update" on public.goals_spaces;
drop policy if exists "goals_spaces delete" on public.goals_spaces;

create policy "goals_spaces read" on public.goals_spaces for select
  using (owner = auth.uid() or lower(coalesce(auth.jwt() ->> 'email', '')) = any (members));
create policy "goals_spaces insert" on public.goals_spaces for insert
  with check (owner = auth.uid());
create policy "goals_spaces update" on public.goals_spaces for update
  using (owner = auth.uid() or lower(coalesce(auth.jwt() ->> 'email', '')) = any (members));
create policy "goals_spaces delete" on public.goals_spaces for delete
  using (owner = auth.uid());

-- Лише власник змінює список людей; учасник може тільки прибрати себе. Власника змінити не можна.
create or replace function public.goals_spaces_guard() returns trigger
language plpgsql security definer set search_path = public as $$
declare me text := lower(coalesce(auth.jwt() ->> 'email', ''));
begin
  if tg_op = 'UPDATE' then
  if new.owner <> old.owner or new.owner_email <> old.owner_email then
    raise exception 'owner cannot be changed';
  end if;
  if new.members is distinct from old.members and auth.uid() <> old.owner then
    if not (me = any (old.members) and new.members = array_remove(old.members, me)) then
      raise exception 'only the owner can change members';
    end if;
  end if;
  end if;
  new.members := (select coalesce(array_agg(distinct lower(trim(m))), '{}') from unnest(new.members) m where trim(m) <> '');
  return new;
end $$;

drop trigger if exists goals_spaces_guard on public.goals_spaces;
create trigger goals_spaces_guard before insert or update on public.goals_spaces
  for each row execute function public.goals_spaces_guard();

grant select, insert, update, delete on table public.goals_spaces to authenticated;
