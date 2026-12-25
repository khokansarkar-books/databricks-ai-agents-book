-- Building AI Agents on Databricks (January 2027 edition)
-- 7.3 Parsing with ai_parse_document
-- As printed in the book. See ERRATA.md for corrections.

SELECT path,
       ai_parse_document(content, map(
         'version', '2.0',
         'imageOutputPath', '/Volumes/handbook/support/policy_images/',
         'descriptionElementTypes', '*'
       )) AS parsed
FROM READ_FILES('/Volumes/handbook/support/policy_docs/current/', format => 'binaryFile');
