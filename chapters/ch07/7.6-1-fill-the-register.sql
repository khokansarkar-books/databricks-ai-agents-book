-- Building AI Agents on Databricks (January 2027 edition)
-- 7.6 Hands-on: build the policy_chunks table — Step 2 — Fill the register
-- As printed in the book. See ERRATA.md for corrections.

INSERT INTO handbook.support.policy_register VALUES
  ('returns_policy_2026.pdf',  'Returns policy',  'Support',   'ALL', DATE'2026-01-01'),
  ('shipping_policy_2026.pdf', 'Shipping policy', 'Logistics', 'ALL', DATE'2026-01-01'),
  ('warranty_terms_2026.pdf',  'Warranty terms',  'Legal',     'ALL', DATE'2026-03-01');
