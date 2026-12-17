with source_total as (
    select sum(quantity * unit_price * (1 - discount)) as amount
    from (
        select quantity, unit_price, discount
        from {{ source('raw', 'order_details') }}

        union all

        select quantity, unit_price, discount
        from {{ source('raw', 'legacy_order_details') }}
    )
),
warehouse_total as (
    select sum(net_amount) as amount
    from {{ ref('fact_sales') }}
)
select
    source_total.amount as source_amount,
    warehouse_total.amount as warehouse_amount,
    warehouse_total.amount - source_total.amount as difference
from source_total
cross join warehouse_total
where abs(warehouse_total.amount - source_total.amount) > 0.01