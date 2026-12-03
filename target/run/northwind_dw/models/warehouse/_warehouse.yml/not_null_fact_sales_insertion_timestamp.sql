
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select insertion_timestamp
from "northwind_dw"."main_warehouse"."fact_sales"
where insertion_timestamp is null



  
  
      
    ) dbt_internal_test