# Work log, U4

- **CAL-02** (icalendar 7.3.3): wanted SUMMARY equal to the title, built with icalendar's escaping.
  Its escaping turns a literal backslash-N in a title into a line break, so the two constraints
  contradict for such titles. From: library source and a round-trip trial. Did: a small `vText`
  subclass for SUMMARY, recorded in CAL-02. Minor.
- **HOURS-01**: did not say whether "hours descending" compares rounded or exact values, how names
  are ordered (case), or whether year 0000 is malformed. From: own assumption. Did: rounded values,
  code point order, any four-digit year; recorded in HOURS-01. Minor.
