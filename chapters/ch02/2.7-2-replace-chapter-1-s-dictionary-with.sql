-- Building AI Agents on Databricks (January 2027 edition)
-- 2.7 Hands-on: set up the book's workspace — Step 2 — Replace Chapter 1's dictionary with a real table
-- As printed in the book. See ERRATA.md for corrections.

CREATE TABLE IF NOT EXISTS handbook.support.orders (
  order_id STRING COMMENT 'Order number, digits only',
  status   STRING COMMENT 'placed, shipped, delivered or returned',
  eta      DATE   COMMENT 'Expected delivery date'
) COMMENT 'One row per customer order';

INSERT INTO handbook.support.orders VALUES
  ('4417', 'shipped',   DATE'2026-11-18'),
  ('4418', 'delivered', DATE'2026-11-10'),
  ('4419', 'placed',    DATE'2026-11-24');
