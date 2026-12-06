-- Optional player sign-in (email OTP via Supabase Auth). Progress sync only.
-- Run once in the Supabase SQL editor of project ehhljhueboqwyyxjstpa.
create table if not exists public.profiles (
  user_id uuid primary key references auth.users(id) on delete cascade,
  name text check (name is null or char_length(name) <= 24),
  career int not null default 0 check (career >= 0),
  mem jsonb not null default '{}'::jsonb check (pg_column_size(mem) < 200000),
  updated_at timestamptz not null default now()
);
alter table public.profiles enable row level security;
drop policy if exists profiles_select_own on public.profiles;
drop policy if exists profiles_insert_own on public.profiles;
drop policy if exists profiles_update_own on public.profiles;
create policy profiles_select_own on public.profiles for select to authenticated using (user_id = auth.uid());
create policy profiles_insert_own on public.profiles for insert to authenticated with check (user_id = auth.uid());
create policy profiles_update_own on public.profiles for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
revoke all on public.profiles from anon, public;
grant select, insert, update on public.profiles to authenticated;

create or replace function public.delete_my_account() returns void
language plpgsql security definer set search_path = public, auth as $$
begin
  if auth.uid() is null then raise exception 'not_signed_in'; end if;
  delete from auth.users where id = auth.uid();   -- cascades to profiles
end $$;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
