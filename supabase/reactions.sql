-- Room reactions: players tap an emoji, everyone in the room sees it float up.
-- Fixed emoji list, one reaction per player per 2 s, rows pruned after 2 minutes.
create table if not exists public.room_reactions (
  id bigserial primary key,
  code text not null references public.rooms(code) on delete cascade,
  pid uuid not null references public.room_players(id) on delete cascade,
  emoji text not null,
  at timestamptz not null default now()
);
create index if not exists room_reactions_code_id on public.room_reactions (code, id desc);
alter table public.room_reactions enable row level security;
revoke all on public.room_reactions from anon, authenticated;

create or replace function public.room_react(p_code text, p_pid uuid, p_ptoken text, p_emoji text) returns void
language plpgsql security definer set search_path = public as $$
declare r public.rooms; pl public.room_players;
begin
  if p_emoji is null or p_emoji not in ('👏','😂','🔥','😮','🤔','💪') then raise exception 'bad_emoji'; end if;
  select * into r from public.rooms where code = upper(btrim(coalesce(p_code, '')));
  if not found then raise exception 'no_room'; end if;
  if r.status not in ('live', 'done') then raise exception 'not_live'; end if;
  select * into pl from public.room_players where id = p_pid and code = r.code and status = 'accepted';
  if not found or pl.token_hash <> public._rhash(p_ptoken) then raise exception 'not_player'; end if;
  if exists (select 1 from public.room_reactions where pid = pl.id and at > now() - interval '2 seconds') then
    return; -- too fast: drop quietly
  end if;
  delete from public.room_reactions where code = r.code and at < now() - interval '2 minutes';
  insert into public.room_reactions (code, pid, emoji) values (r.code, pl.id, p_emoji);
end $$;
revoke all on function public.room_react(text, uuid, text, text) from public;
grant execute on function public.room_react(text, uuid, text, text) to anon, authenticated;

-- room_state now also returns the last 10 s of reactions ('reactions': [{id,pid,name,emoji}], oldest first).
create or replace function public.room_state(p_code text, p_pid uuid default null, p_ptoken text default null, p_host_token text default null)
returns jsonb language plpgsql security definer set search_path = public as $$
declare
  r public.rooms; pl public.room_players; v_role text := 'none'; v_players jsonb; v_me jsonb := null;
  v_reveal jsonb := null; v_answered int := 0; v_elapsed bigint; v_rx jsonb;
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
  select coalesce(jsonb_agg(jsonb_build_object('id', x.id, 'pid', x.pid, 'name', x.name, 'emoji', x.emoji) order by x.id), '[]'::jsonb)
    into v_rx
  from (select q.id, q.pid, p.name, q.emoji from public.room_reactions q join public.room_players p on p.id = q.pid
        where q.code = r.code and q.at > now() - interval '10 seconds' order by q.id desc limit 20) x;
  v_elapsed := floor(extract(epoch from (now() - r.q_started_at)) * 1000);
  return jsonb_build_object('role', v_role, 'code', r.code, 'status', r.status, 'n', r.n, 'mode', r.mode,
    'paced', r.paced, 'host_plays', r.host_plays, 'bank', r.bank, 'chapters', r.chapters, 'public', r.is_public, 'cur', r.cur, 'phase', r.phase,
    'elapsed', v_elapsed, 'answered', v_answered, 'players', v_players, 'me', v_me, 'reveal', v_reveal, 'reactions', v_rx);
end $$;
