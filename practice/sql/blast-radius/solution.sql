with T as (
    select
        svc_name,
        count(*) filter (
            where lower(status) in ('failed', 'rolled_back')
        ) as failures,
        count(*) filter (
            where lower(status) != 'in_progress'
        ) as finished,
        sum(dur_secs) filter (
            where lower(status) in ('failed', 'rolled_back')
        ) as failure_time,
        sum(dur_secs) as total_time
    from deploy_logs
    group by svc_name
)
select
    svc_name,
    round(100.0 * failures / finished, 2) as failure_pct,
    coalesce(
        round(100.0 * failure_time / total_time, 2), 0
    ) as failure_time_pct
from T
order by svc_name;
