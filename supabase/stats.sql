-- Reglex: who is playing, for the private admin page. Needs first5.sql and extras.sql. Safe to run again. Read-only.
-- A player is a device id; rounds saved before device ids existed fall back to the name.
create or replace function public.admin_stats(p_key text, p_days int default 30) returns jsonb
language plpgsql stable security definer set search_path = public as $$
declare n int := least(greatest(coalesce(p_days, 30), 1), 365);
begin
  if not public._admin_ok(p_key) then raise exception 'not_admin'; end if;
  return (
    with r as (select coalesce(player_id::text, 'name:' || name) as who, coalesce(role, 'not given') as role, total, answered, finished,
                      (started_at at time zone 'Asia/Kolkata')::date as day
               from public.rounds where started_at > now() - make_interval(days => n)),
         p as (select who, count(distinct day) as days, bool_or(finished) as fin, max(day) as last from r group by who)
    select jsonb_build_object('days', n,
      'players', (select count(*) from p), 'finished_players', (select count(*) from p where fin), 'returned', (select count(*) from p where days > 1),
      'rounds', (select count(*) from r), 'finished_rounds', (select count(*) from r where finished),
      'roles', (select coalesce(jsonb_agg(to_jsonb(x) order by x.players desc), '[]'::jsonb) from (
          select role, count(distinct who) as players, count(*) as rounds, round(100.0 * count(*) filter (where finished) / count(*)) as finish_pct from r group by role) x),
      'daily', (select coalesce(jsonb_agg(to_jsonb(x) order by x.day desc), '[]'::jsonb) from (
          select day, count(distinct who) as players, count(*) as rounds, count(*) filter (where finished) as finished from r group by day order by day desc limit 14) x)));
end $$;
revoke all on function public.admin_stats(text, int) from public;
grant execute on function public.admin_stats(text, int) to anon, authenticated;
