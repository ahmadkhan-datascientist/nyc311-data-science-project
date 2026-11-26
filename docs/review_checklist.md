# Code Review Checklist

Use this checklist for every Pull Request.

## 1. Code Readability
- [ ] Code is clear and easy to read
- [ ] Functions and variables have meaningful names
- [ ] No unnecessary commented-out code

## 2. Correctness
- [ ] Logic matches the requirement / issue
- [ ] Edge cases handled (empty data, null values)
- [ ] No hardcoded values that should be config

## 3. Tests
- [ ] New logic has tests
- [ ] `python -m pytest -q` passes locally
- [ ] Existing tests still pass

## 4. Data Quality
- [ ] Data types and schema are correct
- [ ] Missing / null values handled
- [ ] No data leakage in train/test split

## 5. Security
- [ ] No secrets, passwords, or API keys committed
- [ ] No SQL injection risk (use parameterized queries)
- [ ] Input validation where needed

## 6. Documentation
- [ ] README / docs updated if behavior changed
- [ ] PR description explains summary and testing