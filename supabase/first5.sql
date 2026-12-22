-- Reglex: 5-file daily, plus an anonymous device id and role on saved rounds.
-- Run once in Supabase -> SQL Editor, BEFORE the matching page is deployed. Safe to run again.
alter table public.rounds drop constraint if exists rounds_total_check;
alter table public.rounds add constraint rounds_total_check check (total in (5, 10, 15, 20, 25));
alter table public.rounds add column if not exists player_id uuid;
alter table public.rounds add column if not exists role text check (role in ('custody', 'global', 'fund', 'learn'));

-- The old score check (100 to 525 points per right answer) rejects honest rounds: a lost oath takes
-- points away, and a certified Inspector file with every bonus is worth 1100.
do $$ declare c text; begin
  for c in select conname from pg_constraint
    where conrelid = 'public.rounds'::regclass and contype = 'c' and pg_get_constraintdef(oid) ilike '%score%'
  loop execute format('alter table public.rounds drop constraint %I', c); end loop;
end $$;
alter table public.rounds add constraint rounds_score_check check (score between 0 and correct * 1100);

-- The old 8-argument function must go, or calls from cached pages become ambiguous.
drop function if exists public.save_round(uuid, text, integer, integer, integer, integer, boolean, jsonb);
create or replace function public.save_round(
  p_id uuid, p_name text, p_total integer, p_answered integer, p_correct integer, p_score integer, p_finished boolean, p_answers jsonb,
  p_player uuid default null, p_role text default null
) returns void
language plpgsql security definer set search_path = public as $$
declare a jsonb;
begin
  p_answers := coalesce(p_answers, '[]'::jsonb);
  if jsonb_typeof(p_answers) <> 'array' or jsonb_array_length(p_answers) > 25 or pg_column_size(p_answers) > 4000 then
    raise exception 'bad_round';
  end if;
  for a in select * from jsonb_array_elements(p_answers) loop
    if jsonb_typeof(a) <> 'object'
       or (select count(*) from jsonb_object_keys(a)) > 4
       or coalesce(a->>'ref', '') !~ '^[A-Za-z0-9/_-]{3,24}$'
       or coalesce(a->>'pick', '') not in ('A', 'B', 'C', 'D', 'T')
       or coalesce(a->>'level', '') not in ('1', '2', '3')
       or jsonb_typeof(a->'ok') is distinct from 'boolean' then
      raise exception 'bad_round';
    end if;
  end loop;
  if not exists (select 1 from public.rounds where id = p_id)
     and (select count(*) from public.rounds where started_at > now() - interval '1 day') >= 5000 then
    raise exception 'busy';
  end if;
  insert into public.rounds as r (id, name, total, answered, correct, score, finished, answers, player_id, role)
  values (p_id, left(btrim(p_name), 24), p_total, p_answered, p_correct, p_score, coalesce(p_finished, false), p_answers, p_player,
          case when p_role in ('custody','global','fund','learn') then p_role end)
  on conflict (id) do update
    set answered = excluded.answered, correct = excluded.correct, score = excluded.score,
        finished = r.finished or excluded.finished, answers = excluded.answers, updated_at = now()
    where excluded.answered >= r.answered and r.name = excluded.name and r.total = excluded.total;
end $$;
revoke all on function public.save_round(uuid, text, integer, integer, integer, integer, boolean, jsonb, uuid, text) from public;
grant execute on function public.save_round(uuid, text, integer, integer, integer, integer, boolean, jsonb, uuid, text) to anon, authenticated;

create or replace view public.rounds_report with (security_invoker = true) as
  select name, score, correct, answered, total,
         case when finished then 'Completed' else 'Left after ' || answered || ' of ' || total end as status,
         round(100.0 * correct / nullif(answered, 0)) as accuracy_pct,
         started_at, updated_at, id, player_id, role
  from public.rounds order by updated_at desc;
revoke all on public.rounds_report from anon, authenticated;
