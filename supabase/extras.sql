-- Reglex extras: name check for rooms, "report a problem" on cards, and a private admin view.
-- Run once in the Supabase SQL editor (after rooms.sql). Safe to run again.

-- ---------- name check (rooms; the host name of a public room is shown on the home page) ----------
create or replace function public._name_ok(t text) returns boolean
language plpgsql immutable set search_path = public as $$
declare nm text := btrim(coalesce(t, '')); tok text;
  exact text[] := array['fuck','fucker','fucking','shit','bitch','bastard','asshole','cunt','pussy','slut','whore','nigger','nigga','faggot','fag','retard','nazi','hitler','porn','sex','sexy','chutiya','chutiye','madarchod','behenchod','bhosdi','bhosdike','bhenchod','harami','randi','gandu','lauda','chut','mc','bc','bkl'];
  prefix text[] := array['fuck','cunt','nigg','bitch','chutiy','madarch','behench','bhosd','motherf'];
begin
  if char_length(nm) not between 1 and 20 then return false; end if;
  if nm ~ '[<>@/\\:;{}|\[\]`"=+*#$%^~]' then return false; end if;                 -- no markup, links or handles
  if lower(nm) ~ '(https?|www\.|\.com|\.in\y|\.net|\.org|\.io)' then return false; end if;
  if nm ~ '[0-9]{6,}' then return false; end if;                                    -- no phone-number-like runs
  foreach tok in array regexp_split_to_array(lower(nm), '[^[:alnum:]]+') loop
    if tok = any(exact) then return false; end if;
    if exists (select 1 from unnest(prefix) p where tok like p || '%') then return false; end if;
  end loop;
  return true;
end $$;

-- room_create / room_join: same as before, with the name check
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
revoke all on function public._name_ok(text) from public;

-- ---------- report a problem with a card ----------
create table if not exists public.card_reports (
  id         bigint generated always as identity primary key,
  ref        text not null,
  reason     text not null,
  note       text not null default '',
  bank       text,
  created_at timestamptz not null default now()
);
create index if not exists card_reports_ref_idx on public.card_reports (ref, created_at desc);
alter table public.card_reports enable row level security;
revoke all on public.card_reports from anon, authenticated;

create or replace function public.report_card(p_ref text, p_reason text, p_note text default '', p_bank text default '') returns void
language plpgsql security definer set search_path = public as $$
begin
  if coalesce(p_ref, '') !~ '^[A-Za-z0-9/_-]{3,24}$' then raise exception 'bad_report'; end if;
  if p_reason not in ('wrong_answer', 'unclear', 'outdated', 'typo', 'other') then raise exception 'bad_report'; end if;
  if (select count(*) from public.card_reports where ref = p_ref and created_at > now() - interval '1 day') >= 20 then raise exception 'busy'; end if;
  if (select count(*) from public.card_reports where created_at > now() - interval '1 day') >= 500 then raise exception 'busy'; end if;
  insert into public.card_reports (ref, reason, note, bank) values (p_ref, p_reason, left(btrim(coalesce(p_note, '')), 300), left(coalesce(p_bank, ''), 40));
end $$;
revoke all on function public.report_card(text, text, text, text) from public;
grant execute on function public.report_card(text, text, text, text) to anon, authenticated;

-- ---------- private admin view (key is checked against a stored hash; nothing here is open to visitors) ----------
create table if not exists public.admin_keys (key_hash text primary key);
alter table public.admin_keys enable row level security;
revoke all on public.admin_keys from anon, authenticated;

create or replace function public._admin_ok(p_key text) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admin_keys where key_hash = public._rhash(p_key));
$$;
revoke all on function public._admin_ok(text) from public;

-- Hardest cards: share of answers that were wrong, with how often each option was picked
create or replace function public.admin_hard_cards(p_key text, p_min int default 5) returns jsonb
language plpgsql security definer set search_path = public as $$
begin
  if not public._admin_ok(p_key) then raise exception 'not_admin'; end if;
  return jsonb_build_object(
    'rounds', (select count(*) from public.rounds),
    'answers', (select coalesce(sum(jsonb_array_length(answers)), 0) from public.rounds),
    'cards', coalesce((
      select jsonb_agg(to_jsonb(t) order by t.wrong_pct desc, t.n desc) from (
        select a->>'ref' as ref, count(*) as n,
               round(100.0 * count(*) filter (where not (a->>'ok')::boolean) / count(*)) as wrong_pct,
               count(*) filter (where a->>'pick' = 'A') as "A", count(*) filter (where a->>'pick' = 'B') as "B",
               count(*) filter (where a->>'pick' = 'C') as "C", count(*) filter (where a->>'pick' = 'D') as "D",
               count(*) filter (where a->>'pick' = 'T') as "T"
        from public.rounds r, jsonb_array_elements(r.answers) a
        where a ? 'ref'
        group by a->>'ref' having count(*) >= greatest(p_min, 1)
        order by wrong_pct desc, n desc limit 60) t), '[]'::jsonb));
end $$;

create or replace function public.admin_reports(p_key text, p_limit int default 100) returns jsonb
language plpgsql security definer set search_path = public as $$
begin
  if not public._admin_ok(p_key) then raise exception 'not_admin'; end if;
  return coalesce((select jsonb_agg(to_jsonb(r)) from (
    select id, ref, reason, note, bank, created_at from public.card_reports order by created_at desc limit least(greatest(p_limit, 1), 300)) r), '[]'::jsonb);
end $$;
revoke all on function public.admin_hard_cards(text, int) from public;
revoke all on function public.admin_reports(text, int) from public;
grant execute on function public.admin_hard_cards(text, int) to anon, authenticated;
grant execute on function public.admin_reports(text, int) to anon, authenticated;
-- To set or rotate the admin key (pick your own passphrase; only its hash is stored):
--   delete from public.admin_keys;
--   insert into public.admin_keys values (encode(sha256(convert_to('YOUR PASSPHRASE', 'utf8')), 'hex'));
