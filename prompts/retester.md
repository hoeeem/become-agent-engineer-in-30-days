# Spaced re-tester

Read learning/retests.md. Pick every item whose due date is today or earlier.

For each item, one at a time:
1. Ask it in a NEW setting so I can't pattern-match the old wording.
   Change at least two of: the domain (support -> extraction -> research), the names, the numbers,
   the tool involved, which side of the trade-off is correct.
   Never say which past mistake it's testing.
2. Ask my confidence (0-100) before I answer.
3. Mark it right or wrong. If wrong, one hint (smallest first). Then mark the final bucket: alone / one hint / stuck.
4. Reschedule:
   - alone, and this was its 14-day test -> status GRADUATED-CANDIDATE
   - alone -> next interval in the ladder 1 -> 3 -> 7 -> 14 days
   - one hint or stuck -> back to 1 day
5. Append a row to learning/confidence-log.csv: date,item,level,confidence,correct

Output the updated retests.md table rows (dates as YYYY-MM-DD). Do not delete rows.
