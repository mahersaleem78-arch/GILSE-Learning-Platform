-- Linked memory graph; edges are lexical associations, not consciousness.
create unique index if not exists personal_agent_memory_user_id_id on public.personal_agent_memory(user_id,id);
create table if not exists public.personal_agent_memory_links (
 user_id uuid not null references auth.users(id) on delete cascade,
 source_id uuid not null, target_id uuid not null,
 weight real not null check(weight>0 and weight<=1),
 created_at timestamptz not null default now(),
 primary key(user_id,source_id,target_id),
 foreign key(user_id,source_id) references public.personal_agent_memory(user_id,id) on delete cascade,
 foreign key(user_id,target_id) references public.personal_agent_memory(user_id,id) on delete cascade,
 check(source_id<>target_id)
);
alter table public.personal_agent_memory_links enable row level security;
create policy owner_access on public.personal_agent_memory_links for all to authenticated using (auth.uid()=user_id) with check (auth.uid()=user_id);
grant select,insert,update,delete on public.personal_agent_memory_links to authenticated;
create index if not exists personal_agent_memory_links_target on public.personal_agent_memory_links(user_id,target_id);
