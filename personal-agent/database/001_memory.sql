-- Run only in the intended Supabase project after review.
create table public.agent_memories (
 id uuid primary key default gen_random_uuid(),
 user_id uuid not null references auth.users(id) on delete cascade,
 content text not null,
 category text not null default 'general',
 created_at timestamptz not null default now(),
 updated_at timestamptz not null default now()
);
alter table public.agent_memories enable row level security;
revoke all on public.agent_memories from anon;
grant select, insert, update, delete on public.agent_memories to authenticated;
create policy agent_memory_owner on public.agent_memories
 for all to authenticated
 using ((select auth.uid()) = user_id)
 with check ((select auth.uid()) = user_id);
