# Amazon Sales class catch-up: progress (2026-11-28)

## Done
- Lesson 1: load data, shape, missing values, duplicates (Session_8_class.ipynb)
- Lesson 2: price cleaning (str.replace, astype, to_numeric errors="coerce"), str.contains, isna
- Lesson 3: merge (inner, left, right, outer), indicator=True, left_on/right_on, duplicate keys, validate="many_to_one"
- GroupBy lesson G1 (GroupBy_from_scratch.ipynb): split-apply-combine, piles, sum, mean, size vs count, sort_values, idxmax, numeric_only, groupby on real products data. Only the Q8 comment is missing: 1455 + 10 missing category = 1465.
- Quizzes solved: gender-wise income, most selling product, salesman/customer count, taxi rides (pd.cut + dt.hour + groupby observed=False)

## In progress
- Lesson G2 (same notebook, bottom): two keys, reset_index vs as_index=False, agg list, named aggregation. Q1-Q8 to solve.
- Fix first: the cell order in GroupBy_from_scratch.ipynb got scrambled after a reload, and the "See the piles" cells are missing.

## Next, in order
1. Finish G2 (Q1-Q8)
2. Group filter, lazy execution
3. Lesson4_onwards.ipynb: str.split (Q1-Q7), apply, axis=1, vectorization
4. 26th Nov topics: missing values, melt, pivot_table, pd.cut, string methods, datetime, to_csv (docs/26thNov_class/)

## Loose ends in Session_8_class.ipynb
- Add-on A/E comments, drill Q2/Q4, Lesson 3 Q5/Q6/Q7

## How to check you understand a topic
After each lesson, explain these in one sentence each, without looking:
- groupby: which column makes the piles, and when does it calculate?
- size vs count
- Series vs DataFrame output, and what reset_index does
- agg list vs named aggregation
- merge: what does each join type keep, and what is NaN placement?
