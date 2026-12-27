-- users with no page views
-- total amout of transaction in 2026
-- sorted by amount in ascending order

select username, total_amount
from users left join page_views
using (user_id) join transactions
using (user_id)
where view_id is null
and extract(year from transaction_date) = 2026
order by total_amount;
