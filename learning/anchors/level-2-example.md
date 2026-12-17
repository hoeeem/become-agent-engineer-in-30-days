# Anchor: Level 2 work (for grader calibration)

Lock strength, level 2. The refund rule is in code, but there's a way round it:

```python
def issue_refund(order_id, amount):
    if not session.verified:            # checked here...
        raise PermissionError("verify first")
    ...

def adjust_balance(customer_id, amount):   # ...but this tool can also move money, and checks nothing
    ledger[customer_id] += amount
```

Evals, level 2: `cases.jsonl` has 8 cases, the runner prints how many looked right, there's no pass mark
and no hard fail, so a refund to the wrong customer would still "mostly pass".
