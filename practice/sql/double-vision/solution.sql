select 
    email, 
    count(*) as occurence_count,
    min(signup_date) as earliest_signup,
    max(signup_date) as latest_signup
from users
group by email
having email is not null
and occurence_count > 1
order by occurence_count desc;
