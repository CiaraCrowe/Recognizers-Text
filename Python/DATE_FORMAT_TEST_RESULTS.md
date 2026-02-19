# Date Format Test Results

## Summary

The Microsoft Recognizers-Text library uses **culture-specific date formats**:

- **`Culture.English` (`en-us`)**: Uses **MDY format** (Month/Day/Year) - American format
- **`Culture.EnglishOthers` (`en-*`)**: Uses **DMY format** (Day/Month/Year) - British/Australian format

## Test Results

### ✅ en-US (MDY Format) - Working Correctly

Input format: `MM/DD/YYYY`

| Input       | Interpretation                | Result       |
|-------------|-------------------------------|--------------|
| 11/20/2018  | Month=11, Day=20, Year=2018   | 2018-11-20   |
| 3/7/2017    | Month=3, Day=7, Year=2017     | 2017-03-07   |
| 12/25/2020  | Month=12, Day=25, Year=2020   | 2020-12-25   |
| 1/15/2019   | Month=1, Day=15, Year=2019    | 2019-01-15   |

### ⚠️ en-* (DMY Format) - Potential Bug Found

Input format: `DD/MM/YYYY`

| Input       | Expected (DMY)                | Actual Result | Status |
|-------------|-------------------------------|---------------|--------|
| 3/7/2017    | Day=3, Month=7 → 2017-07-03   | 2017-03-07    | ❌ BUG |
| 20/11/2018  | Day=20, Month=11 → 2018-11-20 | 2018-11-20    | ✅     |
| 25/12/2020  | Day=25, Month=12 → 2020-12-25 | 2020-12-25    | ✅     |
| 15/1/2019   | Day=15, Month=1 → 2019-01-15  | 2019-01-15    | ✅     |

### 🔍 Ambiguous Date Issue

The date `3/7/2017` is ambiguous:
- **en-US (MDY)**: Should be March 7, 2017 → `2017-03-07` ✅
- **en-* (DMY)**: Should be July 3, 2017 → `2017-07-03` ❌ (returns `2017-03-07`)

**Finding**: The `EnglishOthers` culture appears to be using the same date extraction patterns as `English` for ambiguous dates, which is incorrect.

### ✅ Unambiguous Dates (Day > 12)

Both cultures correctly handle dates where the day is greater than 12:

| Input       | Result       | Interpretation                |
|-------------|--------------|-------------------------------|
| 13/3/2017   | 2017-03-13   | Day=13, Month=3 (March 13)    |
| 25/12/2020  | 2020-12-25   | Day=25, Month=12 (December 25)|
| 31/1/2019   | 2019-01-31   | Day=31, Month=1 (January 31)  |

## Code Example

```python
from recognizers_text import Culture
from recognizers_date_time import recognize_datetime

# American format (MDY)
result_us = recognize_datetime("3/7/2017", Culture.English)
# Returns: 2017-03-07 (March 7, 2017)

# British/Australian format (DMY)
result_others = recognize_datetime("3/7/2017", Culture.EnglishOthers)
# Returns: 2017-03-07 (should be 2017-07-03 for July 3, 2017)
```

## Conclusion

1. ✅ **en-US is SMART and handles BOTH formats intelligently**:
   - **Ambiguous dates** (day ≤ 12, month ≤ 12): Uses **MDY format** (e.g., `3/7/2017` → March 7)
   - **Unambiguous dates** (day > 12): Automatically switches to **DMY format** (e.g., `25/12/2020` → December 25)

2. ⚠️ **en-* has a bug with ambiguous dates** - it doesn't properly apply DMY format when both interpretations are valid (day ≤ 12 and month ≤ 12)

3. ✅ **Unambiguous dates work correctly** in both cultures

## Key Insight

**YES, dates like `25/12/2020` work as DMY in en-US!**

The en-US recognizer is intelligent enough to recognize when a date can ONLY be interpreted as DMY (when day > 12) and automatically uses that format, even though en-US normally prefers MDY.

### Examples:
- `3/7/2017` in en-US → `2017-03-07` (March 7 - uses MDY because ambiguous)
- `25/12/2020` in en-US → `2020-12-25` (December 25 - uses DMY because day > 12)
- `31/1/2019` in en-US → `2019-01-31` (January 31 - uses DMY because day > 12)

## Recommendation

When using this library:
- For **US applications**: Use `Culture.English` - it's smart and handles both formats!
- For **UK/AU applications**: Use `Culture.EnglishOthers` but be aware of the ambiguous date bug
- **Best practice**: If you need consistent DMY interpretation for ambiguous dates, use `Culture.EnglishOthers` or use unambiguous formats (e.g., "25 December 2020" or ISO format YYYY-MM-DD)
