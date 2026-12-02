
  
  create view "northwind_dw"."main_staging"."stg_legacy_order_details__dbt_tmp" as (
    select
    'legacy' as source_system,
    id as order_detail_id,
    order_id,
    product_id,
    quantity,
    unit_price,
    cast(discount as decimal(10, 2)) as discount,
    status_id,
    try_cast(nullif(trim(date_allocated), '') as date) as date_allocated,
    try_cast(nullif(trim(purchase_order_id), '') as bigint) as purchase_order_id,
    try_cast(nullif(trim(inventory_id), '') as bigint) as inventory_id
from "northwind_dw"."raw"."legacy_order_details"
  );
