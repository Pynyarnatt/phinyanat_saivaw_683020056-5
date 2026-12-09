
    

    create  table
      "northwind_dw"."main_warehouse"."dim_date__dbt_tmp"
  
    
    as (
      with date_spine as (
    select unnest(
        generate_series(
            date '2003-01-01',
            date '2006-12-31',
            interval 1 day
        )
    )::date as date_day
)

select
    cast(strftime(date_day, '%Y%m%d') as integer) as date_key,
    date_day,
    current_timestamp as insertion_timestamp
from date_spine
    );
    
  