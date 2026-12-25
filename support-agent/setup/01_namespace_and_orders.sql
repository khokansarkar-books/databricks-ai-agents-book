-- Chapter 2, 2.7 Steps 1 to 3: catalog, schema, policy volume, orders table and grants.
CREATE CATALOG IF NOT EXISTS handbook;
CREATE SCHEMA IF NOT EXISTS handbook.support
  COMMENT 'Customer-support agent from the handbook';
CREATE VOLUME IF NOT EXISTS handbook.support.policy_docs;

CREATE TABLE IF NOT EXISTS handbook.support.orders (
  order_id STRING COMMENT 'Order number, digits only',
  status   STRING COMMENT 'placed, shipped, delivered or returned',
  eta      DATE   COMMENT 'Expected delivery date'
) COMMENT 'One row per customer order';

INSERT INTO handbook.support.orders VALUES
  ('4417', 'shipped',   DATE'2026-11-18'),
  ('4418', 'delivered', DATE'2026-11-10'),
  ('4419', 'placed',    DATE'2026-11-24');

-- Create the account group `support-agents` first (2.7 Step 3).
GRANT USE CATALOG ON CATALOG handbook TO `support-agents`;
GRANT USE SCHEMA, SELECT ON SCHEMA handbook.support TO `support-agents`;
