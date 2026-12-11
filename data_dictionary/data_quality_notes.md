# Data Quality Notes

## Validation Checks

The airline dataset will be checked for:

- Duplicate flight records
- Missing airline values
- Missing airport values
- Missing delay values
- Invalid delay values
- Invalid cancellation indicators
- Inconsistent airline or airport codes
- Invalid dates
- Outlier delay values

## Handling

Data-quality issues will be identified, documented and handled according to their business relevance.

Missing values will not be silently replaced without documenting the reason.

The cleaned dataset will be used for Python, Oracle SQL and Power BI analysis.
