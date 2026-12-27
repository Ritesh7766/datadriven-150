select
  cast(strftime('%W', transaction_date) as int) as week_number,
  avg(total_amount) as avg_amount
from transactions
where extract(month from transaction_date) in (1, 2, 3)
and extract(weekday from transaction_date) = 5
group by week_number;
