-- Reglex Rooms: host a mini competition. Run once in Supabase -> SQL Editor.
-- Tables are closed to visitors (RLS on, no grants). The page only calls the functions below.
-- Host and player tokens are random; only their SHA-256 hash is stored.

create table if not exists public.rooms (
  code        text primary key check (code ~ '^[A-Z]{5}$'),
  host_hash   text not null,
  bank        text not null check (char_length(bank) <= 40),
  n           int  not null check (n in (5, 10, 15, 20)),
  mode        text not null check (mode in ('classic', 'blitz')),
  paced       boolean not null default false,
  host_plays  boolean not null default true,
  chapters    text not null default '' check (chapters = '' or chapters ~ '^[A-Za-z]{1,4}(,[A-Za-z]{1,4}){0,7}$'),
  status      text not null default 'lobby' check (status in ('lobby', 'live', 'done', 'closed')),
  cur         int  not null default 0,
  phase       text not null default 'q' check (phase in ('q', 'reveal')),
  q_started_at timestamptz not null default now(),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

create table if not exists public.room_players (
  id         uuid primary key default gen_random_uuid(),
  code       text not null references public.rooms(code) on delete cascade,
  name       text not null check (char_length(name) between 1 and 20),
  token_hash text not null,
  status     text not null default 'pending' check (status in ('pending', 'accepted', 'rejected')),
  is_host    boolean not null default false,
  joined_at  timestamptz not null default now()
);
create unique index if not exists room_players_name_idx on public.room_players (code, lower(name));

create table if not exists public.room_answers (
  code text not null references public.rooms(code) on delete cascade,
  pid  uuid not null references public.room_players(id) on delete cascade,
  idx  int  not null check (idx between 0 and 19),
  pick int  not null check (pick between -1 and 3),
  ok   boolean not null,
  pts  int  not null check (pts between 0 and 525),
  ms   int  not null check (ms between 0 and 3600000),
  at   timestamptz not null default now(),
  primary key (code, pid, idx),
  check ((not ok and pts = 0) or (ok and pick >= 0 and pts >= 100))
);

alter table public.rooms add column if not exists chapters text not null default ''
  check (chapters = '' or chapters ~ '^[A-Za-z]{1,4}(,[A-Za-z]{1,4}){0,7}$');
drop function if exists public.room_create(int, text, boolean, boolean, text, text);
alter table public.rooms add column if not exists is_public boolean not null default false;
drop function if exists public.room_create(int, text, boolean, boolean, text, text, text);

alter table public.rooms        enable row level security;
alter table public.room_players enable row level security;
alter table public.room_answers enable row level security;
revoke all on public.rooms, public.room_players, public.room_answers from anon, authenticated;

create or replace function public._rhash(t text) returns text
language sql immutable set search_path = public as $$
  select encode(sha256(convert_to(coalesce(t, ''), 'utf8')), 'hex');
$$;

create or replace function public._rhost(p_code text, p_token text) returns public.rooms
language plpgsql security definer set search_path = public as $$
declare r public.rooms;
begin
  select * into r from public.rooms where code = upper(btrim(coalesce(p_code, '')));
  if not found then raise exception 'no_room'; end if;
  if r.host_hash <> public._rhash(p_token) then raise exception 'not_host'; end if;
  return r;
end $$;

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
  if p_host_plays and not (char_length(nm) between 1 and 20) then raise exception 'bad_name'; end if;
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
  if not (char_length(nm) between 1 and 20) then raise exception 'bad_name'; end if;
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

create or replace function public.room_decide(p_code text, p_host_token text, p_pid uuid, p_accept boolean) returns void
language plpgsql security definer set search_path = public as $$
declare r public.rooms;
begin
  r := public._rhost(p_code, p_host_token);
  if r.status <> 'lobby' then raise exception 'started'; end if;
  if p_accept and (select count(*) from public.room_players where code = r.code and status = 'accepted') >= 30 then
    raise exception 'full';
  end if;
  update public.room_players set status = case when p_accept then 'accepted' else 'rejected' end
    where id = p_pid and code = r.code and not is_host;
  update public.rooms set updated_at = now() where code = r.code;
end $$;

create or replace function public.room_start(p_code text, p_host_token text) returns void
language plpgsql security definer set search_path = public as $$
declare r public.rooms;
begin
  r := public._rhost(p_code, p_host_token);
  if r.status <> 'lobby' then raise exception 'started'; end if;
  if (select count(*) from public.room_players where code = r.code and status = 'accepted') < 1 then
    raise exception 'no_players';
  end if;
  update public.room_players set status = 'rejected' where code = r.code and status = 'pending';
  update public.rooms set status = 'live', cur = 0, phase = 'q', q_started_at = now(), updated_at = now() where code = r.code;
end $$;

create or replace function public.room_answer(
  p_code text, p_pid uuid, p_ptoken text, p_idx int, p_pick int, p_ok boolean, p_pts int, p_ms int
) returns void
language plpgsql security definer set search_path = public as $$
declare r public.rooms; pl public.room_players; have int; total int;
begin
  select * into r from public.rooms where code = upper(btrim(coalesce(p_code, '')));
  if not found then raise exception 'no_room'; end if;
  select * into pl from public.room_players where id = p_pid and code = r.code;
  if not found or pl.token_hash <> public._rhash(p_ptoken) or pl.status <> 'accepted' then raise exception 'not_player'; end if;
  if r.status <> 'live' then raise exception 'not_open'; end if;
  if r.paced then
    if p_idx <> r.cur or r.phase <> 'q' then raise exception 'late'; end if;
  else
    select count(*) into have from public.room_answers where pid = pl.id;
    if p_idx <> have then raise exception 'out_of_turn'; end if;
  end if;
  if p_idx < 0 or p_idx >= r.n then raise exception 'out_of_turn'; end if;
  insert into public.room_answers (code, pid, idx, pick, ok, pts, ms)
    values (r.code, pl.id, p_idx, p_pick, p_ok and p_pick >= 0, case when p_ok and p_pick >= 0 then p_pts else 0 end,
            greatest(0, least(coalesce(p_ms, 0), 3600000)))
    on conflict do nothing;
  select count(*) into total from public.room_players where code = r.code and status = 'accepted';
  if r.paced then
    select count(distinct pid) into have from public.room_answers where code = r.code and idx = r.cur;
    if have >= total then update public.rooms set phase = 'reveal', updated_at = now() where code = r.code; end if;
  else
    select count(*) into have from public.room_answers where code = r.code;
    if have >= total * r.n then update public.rooms set status = 'done', updated_at = now() where code = r.code; end if;
  end if;
  update public.rooms set updated_at = now() where code = r.code;
end $$;

create or replace function public.room_reveal(p_code text, p_host_token text) returns void
language plpgsql security definer set search_path = public as $$
declare r public.rooms;
begin
  r := public._rhost(p_code, p_host_token);
  if r.status <> 'live' or not r.paced then raise exception 'not_open'; end if;
  update public.rooms set phase = 'reveal', updated_at = now() where code = r.code;
end $$;

create or replace function public.room_next(p_code text, p_host_token text) returns void
language plpgsql security definer set search_path = public as $$
declare r public.rooms;
begin
  r := public._rhost(p_code, p_host_token);
  if r.status <> 'live' or not r.paced or r.phase <> 'reveal' then raise exception 'not_open'; end if;
  if r.cur + 1 >= r.n then
    update public.rooms set status = 'done', updated_at = now() where code = r.code;
  else
    update public.rooms set cur = cur + 1, phase = 'q', q_started_at = now(), updated_at = now() where code = r.code;
  end if;
end $$;

create or replace function public.room_close(p_code text, p_host_token text) returns void
language plpgsql security definer set search_path = public as $$
declare r public.rooms;
begin
  r := public._rhost(p_code, p_host_token);
  update public.rooms set status = 'closed', updated_at = now() where code = r.code and status in ('lobby', 'live');
end $$;

create or replace function public.room_state(
  p_code text, p_pid uuid default null, p_ptoken text default null, p_host_token text default null
) returns jsonb
language plpgsql security definer set search_path = public as $$
declare
  r public.rooms; pl public.room_players; v_role text := 'none'; v_players jsonb; v_me jsonb := null;
  v_reveal jsonb := null; v_answered int := 0; v_elapsed bigint;
begin
  select * into r from public.rooms where code = upper(btrim(coalesce(p_code, '')));
  if not found then raise exception 'no_room'; end if;
  if r.status in ('lobby', 'live') and r.updated_at < now() - interval '3 hours' then
    update public.rooms set status = 'closed' where code = r.code;
    r.status := 'closed';
  end if;
  if p_host_token is not null and r.host_hash = public._rhash(p_host_token) then
    v_role := 'host';
  elsif p_pid is not null then
    select * into pl from public.room_players where id = p_pid and code = r.code;
    if found and pl.token_hash = public._rhash(p_ptoken) then v_role := 'player'; end if;
  end if;
  if v_role = 'none' then
    return jsonb_build_object('role', 'none', 'status', r.status, 'n', r.n, 'mode', r.mode, 'paced', r.paced,
                              'bank', r.bank, 'chapters', r.chapters, 'public', r.is_public);
  end if;
  if v_role = 'host' and r.host_plays then
    select * into pl from public.room_players where code = r.code and is_host;
  end if;
  select coalesce(jsonb_agg(x order by (x->>'score')::int desc, (x->>'correct')::int desc, (x->>'ms')::bigint asc, x->>'name'), '[]'::jsonb)
    into v_players
  from (
    select jsonb_build_object('pid', p.id, 'name', p.name, 'status', p.status, 'is_host', p.is_host,
             'score', coalesce(sum(a.pts), 0), 'correct', count(a.pid) filter (where a.ok),
             'answered', count(a.pid), 'ms', coalesce(sum(a.ms), 0)) as x
    from public.room_players p left join public.room_answers a on a.pid = p.id
    where p.code = r.code and (v_role = 'host' or p.status = 'accepted' or p.id = pl.id)
    group by p.id
  ) s;
  if pl.id is not null then
    select jsonb_build_object('pid', pl.id, 'status', pl.status, 'answers',
      coalesce((select jsonb_agg(jsonb_build_object('idx', idx, 'pick', pick, 'ok', ok, 'pts', pts, 'ms', ms) order by idx)
                from public.room_answers where pid = pl.id), '[]'::jsonb)) into v_me;
  end if;
  if r.paced and r.status in ('live', 'done', 'closed') then
    select count(distinct pid) into v_answered from public.room_answers where code = r.code and idx = r.cur;
    if r.phase = 'reveal' or r.status in ('done', 'closed') then
      select jsonb_build_object(
        'picks', jsonb_build_array(
          count(*) filter (where pick = 0), count(*) filter (where pick = 1),
          count(*) filter (where pick = 2), count(*) filter (where pick = 3), count(*) filter (where pick = -1)),
        'results', coalesce(jsonb_agg(jsonb_build_object('pid', a.pid, 'name', p.name, 'ok', a.ok, 'pts', a.pts, 'pick', a.pick)
                                      order by a.pts desc, p.name), '[]'::jsonb))
        into v_reveal
      from public.room_answers a join public.room_players p on p.id = a.pid
      where a.code = r.code and a.idx = r.cur;
    end if;
  end if;
  v_elapsed := floor(extract(epoch from (now() - r.q_started_at)) * 1000);
  return jsonb_build_object('role', v_role, 'code', r.code, 'status', r.status, 'n', r.n, 'mode', r.mode,
    'paced', r.paced, 'host_plays', r.host_plays, 'bank', r.bank, 'chapters', r.chapters, 'public', r.is_public, 'cur', r.cur, 'phase', r.phase,
    'elapsed', v_elapsed, 'answered', v_answered, 'players', v_players, 'me', v_me, 'reveal', v_reveal);
end $$;


-- Public rooms still in the lobby, newest first. Shows no tokens and no player list.
create or replace function public.room_public_list() returns jsonb
language sql security definer stable set search_path = public as $$
  select coalesce(jsonb_agg(x order by (x->>'at') desc), '[]'::jsonb) from (
    select jsonb_build_object('code', r.code, 'n', r.n, 'mode', r.mode, 'paced', r.paced, 'chapters', r.chapters,
      'host', coalesce((select p.name from public.room_players p where p.code = r.code and p.is_host limit 1), 'A host'),
      'players', (select count(*) from public.room_players p where p.code = r.code and p.status = 'accepted'),
      'at', r.created_at) as x
    from public.rooms r
    where r.is_public and r.status = 'lobby' and r.updated_at > now() - interval '45 minutes'
    order by r.created_at desc limit 12
  ) s;
$$;

-- One player's answers, limited to what the asker may already see.
-- Host-paced live: files before the current one, plus the current one once revealed.
-- Own pace live: only files the asker has answered too. Finished room: everything.
-- A host who is not playing sees everything.
create or replace function public.room_player_log(
  p_code text, p_pid uuid, p_ptoken text, p_host_token text, p_target uuid
) returns jsonb
language plpgsql security definer set search_path = public as $$
declare
  r public.rooms; pl public.room_players; t public.room_players; v_all boolean := false; v_lim int := 0; v_log jsonb;
begin
  select * into r from public.rooms where code = upper(btrim(coalesce(p_code, '')));
  if not found then raise exception 'no_room'; end if;
  if p_host_token is not null and r.host_hash = public._rhash(p_host_token) then
    if not r.host_plays then v_all := true; end if;
    select * into pl from public.room_players where code = r.code and is_host;
  else
    select * into pl from public.room_players where id = p_pid and code = r.code and status = 'accepted';
    if not found or pl.token_hash <> public._rhash(p_ptoken) then raise exception 'not_player'; end if;
  end if;
  select * into t from public.room_players where id = p_target and code = r.code and status = 'accepted';
  if not found then raise exception 'not_player'; end if;
  if r.status in ('done', 'closed') then v_all := true; end if;
  if not v_all then
    if r.paced then
      v_lim := r.cur + case when r.phase = 'reveal' then 1 else 0 end;
    else
      v_lim := coalesce((select count(*) from public.room_answers where pid = pl.id), 0);
    end if;
  end if;
  select coalesce(jsonb_agg(jsonb_build_object('idx', a.idx, 'ok', a.ok, 'pts', a.pts) order by a.idx), '[]'::jsonb)
    into v_log from public.room_answers a where a.pid = t.id and (v_all or a.idx < v_lim);
  return jsonb_build_object('pid', t.id, 'name', t.name, 'n', r.n, 'all', v_all, 'log', v_log);
end $$;

revoke all on function public._rhash(text), public._rhost(text, text) from public, anon, authenticated;
grant execute on function
  public.room_create(int, text, boolean, boolean, text, text, text, boolean),
  public.room_join(text, text),
  public.room_decide(text, text, uuid, boolean),
  public.room_start(text, text),
  public.room_answer(text, uuid, text, int, int, boolean, int, int),
  public.room_reveal(text, text),
  public.room_next(text, text),
  public.room_close(text, text),
  public.room_state(text, uuid, text, text),
  public.room_public_list(),
  public.room_player_log(text, uuid, text, text, uuid)
to anon, authenticated;
