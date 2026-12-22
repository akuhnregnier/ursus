# Work log

- What: DEC-MAIL statement ("The task gets plain strings") against MAIL-01 (`generate_item_shared_email(..., expires_at)`, formatted in that function).
  Wanted: one statement of what the background task may receive.
  Got it from: own assumption (the point of DEC-MAIL is no session or ORM objects, so a datetime is fine).
  Did: passed `expires_at` as a datetime and reworded DEC-MAIL to "plain values, strings and the expiry datetime".
  Mattered: minor.
