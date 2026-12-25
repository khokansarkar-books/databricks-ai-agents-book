-- Chapter 9, 9.5 Steps 1 and 2: returns table for the Support analytics Genie Agent,
-- and a trusted function it can call.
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

CREATE OR REPLACE FUNCTION handbook.support.returns_by_reason(start_date DATE, end_date DATE)
RETURNS TABLE (reason STRING, returns BIGINT, refunds DECIMAL(12,2))
COMMENT 'Number of returns and total refunds by reason between two dates, inclusive'
RETURN
  SELECT reason, count(*) AS returns, sum(refund_amount) AS refunds
  FROM handbook.support.returns
  WHERE returned_on BETWEEN start_date AND end_date
  GROUP BY reason;
