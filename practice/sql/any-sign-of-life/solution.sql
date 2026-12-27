with T as (
  select 
    user_id, 
    total_sessions, 
    total_queries,
    last_active_date
  from
  (
    select 
      user_id,
      count(session_id) as total_sessions,
      0 as total_queries,
      null as last_active_date
    from user_sessions
    group by user_id  
  )
  union all
  (
    select
      user_id,
      0 as total_sessions,
      count(query_id) as total_queries,
      null as last_active_date
    from search_queries
    group by user_id
  )
  union all
  (
    select
      user_id,
      0 as total_sessions,
      0 as total_queries,
      max(last_active_date) as last_active_date
    from user_activity_cumulated
    group by user_id
  )
)
select
  user_id,
  sum(total_sessions) as total_sessions,
  sum(total_queries) as total_queries,
  max(last_active_date) as last_active_date
from T
where user_id is not NULL
group by user_id
order by user_id;
