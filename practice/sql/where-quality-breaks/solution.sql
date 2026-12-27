select
    tbl_name,
    count(*) filter(
       where passed = false
    ) as failed_checks,
    count(distinct lower(trim(rule))) filter(
       where passed = false
    ) as distinct_rules,
    avg(fail_pct) filter(
       where passed = false
    ) as avg_fail_pct
from dq_checks
group by tbl_name
having avg_fail_pct > 30.0
order by avg_fail_pct desc;
