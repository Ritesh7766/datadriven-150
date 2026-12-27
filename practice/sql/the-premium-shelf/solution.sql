select
  product_id,
  lower(product_name) as product_name,
  sum(total_amount) / sum(quantity) as avg_unit_price
from transactions join products
using (product_id)
group by product_id, product_name
having avg_unit_price >= 100
order by product_id;
