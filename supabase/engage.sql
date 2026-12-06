-- Reserved names for signed-in players, host export of a finished room, report status for the admin page.
-- Applied to project ehhljhueboqwyyxjstpa. Safe to run again.

-- ---------- reserved names ----------
create table if not exists public.reserved_names (
  user_id uuid primary key references auth.users(id) on delete cascade,
  name text not null check (char_length(name) between 1 and 20),
  name_lc text not null unique
);
alter table public.reserved_names enable row level security;
revoke all on public.reserved_names from anon, authenticated, public;

create or replace function public._name_reserved(nm text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if exists (select 1 from public.reserved_names where name_lc = lower(btrim(nm)) and user_id is distinct from auth.uid()) then
    raise exception 'name_reserved';
  end if;
end $$;
revoke all on function public._name_reserved(text) from public, anon, authenticated;

create or replace function public.claim_name(p_name text) returns text
language plpgsql security definer set search_path = public as $$
declare nm text := btrim(coalesce(p_name, ''));
begin
  if auth.uid() is null then raise exception 'not_signed_in'; end if;
  if char_length(nm) not between 1 and 20 or not public._name_ok(nm) then raise exception 'bad_name'; end if;
  if exists (select 1 from public.reserved_names where name_lc = lower(nm) and user_id <> auth.uid()) then raise exception 'name_reserved'; end if;
  insert into public.reserved_names (user_id, name, name_lc) values (auth.uid(), nm, lower(nm))
    on conflict (user_id) do update set name = excluded.name, name_lc = excluded.name_lc;
  return nm;
end $$;

create or replace function public.my_reserved_name() returns text
language sql security definer set search_path = public as $$
  select name from public.reserved_names where user_id = auth.uid() $$;

create or replace function public.release_name() returns void
language sql security definer set search_path = public as $$
  delete from public.reserved_names where user_id = auth.uid() $$;

revoke all on function public.claim_name(text), public.my_reserved_name(), public.release_name() from public, anon;
grant execute on function public.claim_name(text), public.my_reserved_name(), public.release_name() to authenticated;

-- room_create and room_join now refuse a name another signed-in player has reserved
create or replace function public.room_create(
  p_n int, p_mode text, p_paced boolean, p_host_plays boolean, p_name text, p_bank text, p_chapters text default '', p_public boolean default false
) returns jsonb
language plpgsql security definer set search_path = public as $$
declare
  v_code text; v_ht text := gen_random_uuid()::text; v_pt text; v_pid uuid;
  i int := 0; k int; alpha text := 'BCDFGHJKLMNPQRSTVWXZ'; nm text := btrim(coalesce(p_name, ''));
  chs text := coalesce(btrim(p_chapters), '');
begin
  if p_n not in (5, 10, 15, 20) or p_mode not in ('classic', 'blitz') then raise exception 'bad_settings'; end if;
  if chs <> '' and chs !~ '^[A-Za-z]{1,4}(,[A-Za-z]{1,4}){0,7}$' then raise exception 'bad_settings'; end if;
  if p_host_plays and not public._name_ok(nm) then raise exception 'bad_name'; end if;
  if p_host_plays then perform public._name_reserved(nm); end if;
  if char_length(coalesce(p_bank, '')) not between 1 and 40 then raise exception 'bad_settings'; end if;
  delete from public.rooms where created_at < now() - interval '24 hours';
  if (select count(*) from public.rooms where status in ('lobby', 'live')) >= 300 then raise exception 'busy'; end if;
  if coalesce(p_public, false) and (select count(*) from public.rooms where is_public and status = 'lobby') >= 40 then raise exception 'busy'; end if;
  loop
    v_code := '';
    for k in 1..5 loop v_code := v_code || substr(alpha, 1 + floor(random() * 20)::int, 1); end loop;
    exit when not exists (select 1 from public.rooms where code = v_code);
    i := i + 1; if i > 20 then raise exception 'busy'; end if;
  end loop;
  insert into public.rooms (code, host_hash, bank, n, mode, paced, host_plays, chapters, is_public)
    values (v_code, public._rhash(v_ht), p_bank, p_n, p_mode, coalesce(p_paced, false), coalesce(p_host_plays, true), chs, coalesce(p_public, false));
  if p_host_plays then
    v_pt := gen_random_uuid()::text;
    insert into public.room_players (code, name, token_hash, status, is_host)
      values (v_code, nm, public._rhash(v_pt), 'accepted', true) returning id into v_pid;
  end if;
  return jsonb_build_object('code', v_code, 'host_token', v_ht, 'pid', v_pid, 'ptoken', v_pt);
end $$;

create or replace function public.room_join(p_code text, p_name text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare r public.rooms; nm text := btrim(coalesce(p_name, '')); v_pt text := gen_random_uuid()::text; v_pid uuid;
begin
  if not public._name_ok(nm) then raise exception 'bad_name'; end if;
  perform public._name_reserved(nm);
  select * into r from public.rooms where code = upper(btrim(coalesce(p_code, '')));
  if not found then raise exception 'no_room'; end if;
  if r.status <> 'lobby' then raise exception 'started'; end if;
  if (select count(*) from public.room_players where code = r.code) >= 40 then raise exception 'full'; end if;
  begin
    insert into public.room_players (code, name, token_hash) values (r.code, nm, public._rhash(v_pt)) returning id into v_pid;
  exception when unique_violation then raise exception 'name_taken';
  end;
  update public.rooms set updated_at = now() where code = r.code;
  return jsonb_build_object('code', r.code, 'pid', v_pid, 'ptoken', v_pt, 'bank', r.bank, 'n', r.n,
                            'mode', r.mode, 'paced', r.paced);
end $$;
revoke all on function public.room_create(int, text, boolean, boolean, text, text, text, boolean) from public;
grant execute on function public.room_create(int, text, boolean, boolean, text, text, text, boolean) to anon, authenticated;
revoke all on function public.room_join(text, text) from public;
grant execute on function public.room_join(text, text) to anon, authenticated;

-- ---------- host export of a finished room ----------
create or replace function public.room_export(p_code text, p_host_token text) returns jsonb
language plpgsql security definer set search_path = public as $$
declare r public.rooms;
begin
  select * into r from public.rooms where code = upper(btrim(coalesce(p_code, '')));
  if not found then raise exception 'no_room'; end if;
  if p_host_token is null or r.host_hash <> public._rhash(p_host_token) then raise exception 'not_host'; end if;
  if r.status not in ('done', 'closed') then raise exception 'not_finished'; end if;
  return jsonb_build_object('code', r.code, 'n', r.n, 'mode', r.mode, 'players', coalesce((
    select jsonb_agg(jsonb_build_object('name', p.name, 'answers', coalesce((
      select jsonb_agg(jsonb_build_object('idx', a.idx, 'pick', a.pick, 'ok', a.ok, 'pts', a.pts, 'ms', a.ms) order by a.idx)
      from public.room_answers a where a.pid = p.id), '[]'::jsonb)) order by p.joined_at)
    from public.room_players p where p.code = r.code and p.status = 'accepted'), '[]'::jsonb));
end $$;
revoke all on function public.room_export(text, text) from public;
grant execute on function public.room_export(text, text) to anon, authenticated;

-- ---------- report status for the admin page ----------
alter table public.card_reports add column if not exists status text not null default 'open'
  check (status in ('open', 'fixed', 'dismissed'));

create or replace function public.admin_reports(p_key text, p_limit int default 100) returns jsonb
language plpgsql security definer set search_path = public as $$
begin
  if not public._admin_ok(p_key) then raise exception 'not_admin'; end if;
  return coalesce((select jsonb_agg(to_jsonb(r)) from (
    select id, ref, reason, note, bank, status, created_at from public.card_reports
    order by (status = 'open') desc, created_at desc limit least(greatest(p_limit, 1), 300)) r), '[]'::jsonb);
end $$;

create or replace function public.admin_set_report(p_key text, p_id bigint, p_status text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if not public._admin_ok(p_key) then raise exception 'not_admin'; end if;
  if p_status not in ('open', 'fixed', 'dismissed') then raise exception 'bad_status'; end if;
  update public.card_reports set status = p_status where id = p_id;
end $$;
revoke all on function public.admin_reports(text, int), public.admin_set_report(text, bigint, text) from public;
grant execute on function public.admin_reports(text, int), public.admin_set_report(text, bigint, text) to anon, authenticated;
