-- Building AI Agents on Databricks (January 2027 edition)
-- 9.5 Hands-on: the support analytics Genie Agent — Step 1 — Create the returns table, described column by column
-- As printed in the book. See ERRATA.md for corrections.

CREATE TABLE IF NOT EXISTS handbook.support.returns (
  return_id     STRING        COMMENT 'Unique return number',
  order_id      STRING        COMMENT 'Order being returned; joins to orders.order_id',
  region        STRING        COMMENT 'Customer region: UK or US',
  reason        STRING        COMMENT 'One of: damaged, wrong_item, changed_mind, late',
  refund_amount DECIMAL(10,2) COMMENT 'Refund paid, in the order currency',
  returned_on   DATE          COMMENT 'Date the return was received'
) COMMENT 'One row per returned order';

INSERT INTO handbook.support.returns VALUES
  ('R-1001', '4418', 'UK', 'damaged',      49.99, DATE'2026-11-03'),
  ('R-1002', '4419', 'US', 'changed_mind', 19.00, DATE'2026-11-05'),
  ('R-1003', '4417', 'UK', 'wrong_item',   89.50, DATE'2026-11-10'),
  ('R-1004', '4418', 'US', 'damaged',      12.25, DATE'2026-11-11');
