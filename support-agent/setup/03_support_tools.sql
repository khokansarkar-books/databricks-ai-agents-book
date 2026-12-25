-- Chapter 10, 10.3 and 10.7 Step 2: the order tool as a Unity Catalog function,
-- and grants for the agent's service principal.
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

-- Check: one row, then no rows (10.3)
SELECT * FROM handbook.support_tools.get_order_status('4417');
SELECT * FROM handbook.support_tools.get_order_status('9999');

-- Replace `support-agent-sp` with your agent's service principal (10.7 Step 2).
GRANT USE CATALOG ON CATALOG handbook TO `support-agent-sp`;
GRANT USE SCHEMA, EXECUTE ON SCHEMA handbook.support_tools TO `support-agent-sp`;
GRANT SELECT ON TABLE handbook.support.orders TO `support-agent-sp`;
