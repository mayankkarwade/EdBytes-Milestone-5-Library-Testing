# Testing Practice: Library Loan Helpers

## How to run the tests

Command used:

`py -3 -m unittest -v`

## Tests I added

1. `test_can_borrow_below_limit` – Checks borrowing below the maximum limit.
2. `test_cannot_borrow_at_limit` – Checks that borrowing is rejected at the maximum limit.
3. `test_negative_loans_raise_value_error` – Checks negative borrowing values.
4. `test_late_return` – Checks the number of days a book is returned late.
5. `test_on_time_return` – Checks a book returned on its due date.

## The bug I found

- Failed test: `test_cannot_borrow_at_limit`
- Expected result: False
- Actual result: True
- Incorrect condition: `current_loans <= MAX_LOANS`

### Why it was wrong

The condition allowed a member who already had three books to borrow another book.

### How I fixed it

I changed:

`current_loans <= MAX_LOANS`

to:

`current_loans < MAX_LOANS`

Now a member cannot borrow another book when already holding three books.

## Final result

- Total tests: 7
- Passed: 7
- Failed: 0
- Final status: OK

## What I learned

I learned how to write unit tests using Python unittest, test boundary conditions, identify bugs through failing tests, and fix code based on expected behaviour.