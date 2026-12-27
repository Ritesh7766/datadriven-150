with T as (
    select
        account_status,
        count(transaction_id) as transaction_count,
        sum(total_amount) as total_revenue
    from users join transactions
    using (user_id)
    group by account_status
    having transaction_count > 50
), V as (
    select
        account_status,
        count(user_id) as user_count
    from users
    group by account_status
)
select 
    account_status,
    transaction_count,
    user_count,
    total_revenue
from T join V
using (account_status)
order by total_revenue desc;
