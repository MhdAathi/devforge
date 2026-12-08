-- Append-only audit record for sensitive admin and data-changing actions (PR-SEC-01).
-- Not executed in the DevForge repository: review it, then run it on a local database first.
-- Never store secrets, message bodies or full personal data in `detail`.

create table public.audit_log (
  id bigint generated always as identity primary key,
  actor_id uuid,
  action text not null check (char_length(action) between 1 and 80),
  target text check (char_length(target) <= 200),
  detail jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

alter table public.audit_log enable row level security;
-- No policy for anon or authenticated: they can neither read nor write the log.
revoke all on table public.audit_log from anon, authenticated;

-- The only way in is this function, called from a server-only module with the server's own role.
create function public.write_audit(p_actor uuid, p_action text, p_target text default null, p_detail jsonb default '{}')
returns void
language sql
security definer
set search_path = ''
as $$
  insert into public.audit_log (actor_id, action, target, detail) values (p_actor, p_action, p_target, p_detail);
$$;
revoke all on function public.write_audit(uuid, text, text, jsonb) from public, anon, authenticated;
grant execute on function public.write_audit(uuid, text, text, jsonb) to service_role;

-- Append-only: nobody gets update or delete, including the service role.
revoke update, delete, truncate on table public.audit_log from service_role;
