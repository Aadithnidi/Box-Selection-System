# TEST_OUTPUT.md

# Test Execution Output

Command executed:

```bash
python manage.py test
```

Terminal Output:

```text
Found 9 test(s).
Creating test database for alias 'default'...
System check identified no issues (0 silenced).
.........
----------------------------------------------------------------------
Ran 9 tests in 0.135s

OK

Destroying test database for alias 'default'...
```

## Summary

| Metric | Result |
|---------|--------|
| Total Tests | 9 |
| Passed | 9 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |

## Test Coverage

The test suite validates the following functionality:

### Service Tests

- Product fits inside a box
- Product does not fit inside a box
- Cheapest valid box is selected
- Larger box is selected when required
- Order exceeding maximum weight is rejected
- Oversized product is rejected

### API Tests

- Successful recommendation request
- Empty order validation
- Invalid product validation

All tests completed successfully.

![alt text](image.png)