# Sample review

## Context

A report export patch added `CsvExportFactory`, `CsvExportService`, and `CsvExportAdapter`. The factory always creates the adapter, the service forwards to it, and the adapter is the only place using the standard-library CSV writer. Authorization remains in route middleware.

## Reasoning

The three export types do not represent separate policies or integrations, have one caller, and add no test seam beyond the CSV operation itself. The route can call one focused `write_csv` function. The authorization middleware remains because it protects access to reports. Multi-line row construction remains because it names the fields clearly.

## Simplified

Replaced the forwarding factory/service/adapter chain with one CSV-writing function next to the export flow.

## Preserved

Kept authorization middleware, escaping behavior from the standard-library writer, response format, and readable row construction.

## Verification

`python3 -m unittest tests.test_export -v` — passed.

## Remaining complexity

Authorization and CSV escaping remain explicit because they protect security and data correctness.
