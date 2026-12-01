-- Protech Digital order system. Run once in Supabase > SQL Editor.
create extension if not exists pgcrypto;

create table if not exists orders (
  id uuid primary key default gen_random_uuid(),
  ref text unique not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  customer_name text not null,
  email text not null,
  phone text not null,
  business text,
  notes text,
  domain text,
  items jsonb not null default '[]',
  total numeric not null,
  web_total numeric not null default 0,
  balance_due numeric not null default 0,
  monthly_plan jsonb not null default '[]',
  months_billed int not null default 0,
  months_total int not null default 0,
  next_bill_at timestamptz,
  pay_option text not null check (pay_option in ('full','deposit')),
  status text not null default 'awaiting_payment'
    check (status in ('awaiting_payment','in_progress','completed','suspended','cancelled'))
);

create table if not exists invoices (
  id uuid primary key default gen_random_uuid(),
  order_id uuid not null references orders(id) on delete cascade,
  created_at timestamptz not null default now(),
  number text unique not null,
  kind text not null check (kind in ('full','deposit','balance','monthly')),
  description text,
  amount numeric not null,
  status text not null default 'unpaid' check (status in ('unpaid','paid','cancelled')),
  token text unique not null,
  paid_at timestamptz,
  paid_via text,
  paystack_ref text,
  reminders_sent int not null default 0,
  max_reminders int not null default 6,
  last_sent_at timestamptz
);
create index if not exists invoices_unpaid_idx on invoices (status, last_sent_at);
create index if not exists invoices_order_idx on invoices (order_id);
create index if not exists orders_bill_idx on orders (next_bill_at);

create table if not exists staff (
  email text primary key,
  role text not null check (role in ('admin','editor')),
  created_at timestamptz not null default now()
);

-- Lock everything down: only the server (service role key) can read or write.
alter table orders enable row level security;
alter table invoices enable row level security;
alter table staff enable row level security;
