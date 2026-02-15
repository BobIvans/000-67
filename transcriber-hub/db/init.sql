create extension if not exists "uuid-ossp";

create table if not exists messages (
  id uuid primary key default uuid_generate_v4(),
  source text not null,
  created_at timestamptz not null default now(),
  author text,
  status text not null default 'queued',
  transcript text,
  lang text,
  tags text[] default '{}',
  audio_path text,
  meta jsonb default '{}'::jsonb
);

create index if not exists idx_messages_created_at on messages(created_at desc);
create index if not exists idx_messages_tags on messages using gin(tags);
