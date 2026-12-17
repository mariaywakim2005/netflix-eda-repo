# Bug Report

**Title:** Missing country values are not filled

**Steps to reproduce:**
1. Create a DataFrame where one row has no country.
2. Call `fill_missing_country`.

**Expected result:** Missing values become "Unknown".

**Actual result:** Missing values stay empty.

**Evidence:** `before.txt` (failing tests) and `after.txt` (passing tests).

**Impact:** Charts grouped by country would silently drop these titles.