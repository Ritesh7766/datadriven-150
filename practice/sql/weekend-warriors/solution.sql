select 
    event_type,
    count(*) filter (
        where extract(dow from event_timestamp::date) in (0, 6)
    ) as weekend_count,
    count(*) filter (
        where extract(dow from event_timestamp::date) not in (0, 6)
    ) as weekday_count
from event_data
group by event_type
order by weekend_count desc;
