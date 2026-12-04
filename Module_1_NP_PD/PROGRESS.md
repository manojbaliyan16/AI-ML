# Amazon Sales class catch-up: progress (2026-11-28)

## Done
- Lesson 1: load data, shape, missing values, duplicates (04_Amazon_DA1_Load_Clean_Merge.ipynb)
- Lesson 2: price cleaning (str.replace, astype, to_numeric errors="coerce"), str.contains, isna
- Lesson 3: merge (inner, left, right, outer), indicator=True, left_on/right_on, duplicate keys, validate="many_to_one"
- GroupBy lesson G1 (07_GroupBy_from_scratch.ipynb): split-apply-combine, piles, sum, mean, size vs count, sort_values, idxmax, numeric_only, groupby on real products data. Only the Q8 comment is missing: 1455 + 10 missing category = 1465.
- Quizzes solved: gender-wise income, most selling product, salesman/customer count, taxi rides (pd.cut + dt.hour + groupby observed=False)

## In progress
- Lesson G2 (same notebook, bottom): two keys, reset_index vs as_index=False, agg list, named aggregation. Q1-Q8 to solve.
- Fix first: the cell order in 07_GroupBy_from_scratch.ipynb got scrambled after a reload, and the "See the piles" cells are missing.

## Next, in order
1. Finish G2 (Q1-Q8)
2. Group filter, lazy execution
3. 06_String_Split_Lesson4.ipynb: str.split (Q1-Q7), apply, axis=1, vectorization
4. 26th Nov topics: missing values, melt, pivot_table, pd.cut, string methods, datetime, to_csv (docs/26thNov_class/)

## Loose ends in 04_Amazon_DA1_Load_Clean_Merge.ipynb
- Add-on A/E comments, drill Q2/Q4, Lesson 3 Q5/Q6/Q7

## How to check you understand a topic
After each lesson, explain these in one sentence each, without looking:
- groupby: which column makes the piles, and when does it calculate?
- size vs count
- Series vs DataFrame output, and what reset_index does
- agg list vs named aggregation
- merge: what does each join type keep, and what is NaN placement?

## Update 2026-12-01: Visualization class (11_Visualization_class.ipynb, 11b_Visualization_DA3_merged.ipynb)
- Agenda: visualization, univariate, bivariate. Learner has read V1 examples and asked many concept questions; Q1-Q6 in 11_Visualization_class.ipynb are still empty.
- Understood in chat: histogram vs boxplot, bins, seed, normal vs exponential, KDE and density, outliers (3 std and IQR rules), correlation vs causation, barplot (mean per group) vs countplot, why a 0/1 column needs a barplot and not a boxplot, seaborn vs matplotlib vs plotly.
- Titanic question (age + sex on survival): answer was options 2 and 3. Method: target and column types, then what each plot can show, then check numbers with groupby on ['sex','survived'].
- Cereal protein bar graph (np.unique or sorted(set) + counts, plt.bar color 'g'): the judge shows an error about `bars`; learner was testing the `bars = plt.bar(...)` and plain-Python versions.
- Still to do: V1 Q1-Q6, V2 categorical, V3 bivariate (scatter, hue), pd.cut and dt.hour reteach, month_year line plot (cells fixed in the merged notebook).

## Update 2026-12-03: pivot_table quiz problem (10_Pivot_Melt_Part2.ipynb)
- Solved total sales per region two ways: groupby (`groupby(['Region'])[['Sales']].sum().fillna(0)`) and `pd.pivot_table(index, values, aggfunc, fill_value=0)`. Pivot solution cell may still be empty; learner to compare with `.equals`.
- Learned: single bracket gives Series, double bracket or reset_index or as_index=False gives DataFrame; `sort_index()` sorts rows, `sort_index(axis=1)` sorts columns (groupby and pivot_table already sort the index); pivot_table args and groupby vs pivot_table. Revision notes are in the notebook (IMPORTANT NOTE and Revision summary cells).
- Still pending: 11_Visualization_class.ipynb V1 Q3-Q6 (Q1, Q2 done), then V2, V3; everything in "Next, in order" above.
- 2026-12-03 later: learner wrote the pivot_table solution (`pd.pivot_table(sales_data, index="Region", values="Sales", aggfunc="sum", fill_value=0)`), correct. Groupby cell in the notebook was empty when saved.
