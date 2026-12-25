-- Building AI Agents on Databricks (January 2027 edition)
-- 10.3 SQL functions as tools
-- As printed in the book. See ERRATA.md for corrections.

CREATE SCHEMA IF NOT EXISTS handbook.support_tools
  COMMENT 'Functions the support agents may call as tools';

CREATE OR REPLACE FUNCTION handbook.support_tools.get_order_status(
  order_id STRING COMMENT 'Order number, digits only, for example 4417'
)
RETURNS TABLE (order_id STRING, status STRING, eta DATE)
COMMENT 'Look up the shipping status and expected delivery date of ONE Acme order by its order ID. Returns no rows if the order does not exist. Do not use for counts or trends across many orders.'
RETURN
  SELECT o.order_id, o.status, o.eta
  FROM handbook.support.orders AS o
  WHERE o.order_id = get_order_status.order_id;
