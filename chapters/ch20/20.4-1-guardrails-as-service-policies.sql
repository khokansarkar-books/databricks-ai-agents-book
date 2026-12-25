-- Building AI Agents on Databricks (January 2027 edition)
-- 20.4 Guardrails as service policies
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REPLACE FUNCTION support.governance.block_refund_redirect(event VARIANT)
RETURNS VARIANT
LANGUAGE SQL
RETURN
  CASE
    WHEN event:type::string = 'request'
      AND regexp_like(lower(event:context.message::string),
                      'refund.*(different|another|new) (card|account)')
    THEN to_variant_object(named_struct(
      'result', 'DENY',
      'reason', 'Refunds can only go to the original payment method.'))
    ELSE to_variant_object(named_struct('result', 'ALLOW', 'reason', ''))
  END;
