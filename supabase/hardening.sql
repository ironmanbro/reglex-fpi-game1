-- Security hardening (audit of 6 Dec 2026). Applied to project ehhljhueboqwyyxjstpa. Safe to run again.

-- 1. The admin key check is no longer a public oracle. admin_* functions still call it (they run as the owner).
revoke all on function public._admin_ok(text) from public, anon, authenticated;

-- 2. profiles: only what the page needs
revoke all on public.profiles from anon, authenticated, public;
grant select, insert, update on public.profiles to authenticated;

-- 3. The old scores table is not used by the game: no more anonymous inserts. Rows are kept.
drop policy if exists "Anyone can add a score" on public.scores;
revoke all on public.scores from anon, authenticated, public;

-- 4. save_round: validate every answer, cap size and daily volume. Existing rounds can still be updated.
create or replace function public.save_round(
  p_id uuid, p_name text, p_total integer, p_answered integer, p_correct integer, p_score integer, p_finished boolean, p_answers jsonb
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
  insert into public.rounds as r (id, name, total, answered, correct, score, finished, answers)
  values (p_id, left(btrim(p_name), 24), p_total, p_answered, p_correct, p_score, coalesce(p_finished, false), p_answers)
  on conflict (id) do update
    set answered = excluded.answered, correct = excluded.correct, score = excluded.score,
        finished = r.finished or excluded.finished, answers = excluded.answers, updated_at = now()
    where excluded.answered >= r.answered and r.name = excluded.name and r.total = excluded.total;
end $$;
revoke all on function public.save_round(uuid, text, integer, integer, integer, integer, boolean, jsonb) from public;
grant execute on function public.save_round(uuid, text, integer, integer, integer, integer, boolean, jsonb) to anon, authenticated;
