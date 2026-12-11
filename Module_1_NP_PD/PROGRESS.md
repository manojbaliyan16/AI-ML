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

## Update 2026-12-03: pivot_table quiz problem (10_Pivot_Melt.ipynb)
- Solved total sales per region two ways: groupby (`groupby(['Region'])[['Sales']].sum().fillna(0)`) and `pd.pivot_table(index, values, aggfunc, fill_value=0)`. Pivot solution cell may still be empty; learner to compare with `.equals`.
- Learned: single bracket gives Series, double bracket or reset_index or as_index=False gives DataFrame; `sort_index()` sorts rows, `sort_index(axis=1)` sorts columns (groupby and pivot_table already sort the index); pivot_table args and groupby vs pivot_table. Revision notes are in the notebook (IMPORTANT NOTE and Revision summary cells).
- Still pending: 11_Visualization_class.ipynb V1 Q3-Q6 (Q1, Q2 done), then V2, V3; everything in "Next, in order" above.
- 2026-12-03 later: learner wrote the pivot_table solution (`pd.pivot_table(sales_data, index="Region", values="Sales", aggfunc="sum", fill_value=0)`), correct. Groupby cell in the notebook was empty when saved.

## Update 2026-12-07: quiz problems 9-14 and revision notes
- 99_My_Quiz_Problems.ipynb: Problems 9 to 14 added (boxplot by group, P(intermediate) with mutually exclusive cohorts, plot-type matching, pairplot plus correlation heatmap, two-ball simulation, revenue bar plot).
- Learned: sample space, the simulation recipe (experiment, rules, event, counter, estimate), reading a pairplot (row = y, column = x, diagonal = KDE), correlation vs pairplot, figure-level vs axes-level seaborn (plt.figure() before a heatmap), `:.2f` vs round, labels must be readable text ("Date", not `date`).
- Pending: resubmit Problem 14 with the fixed labels, write own solutions in the Problem 13 and 14 cells, then 11_Visualization_class.ipynb V1 Q3-Q6, V2, V3.

## Update 2026-12-08: probability rules, 13b cleanup, 14b teacher's notes
- 13b_Probability.ipynb reordered: header, class notes (Sachin data), Lesson 2 with Q1-Q8 (still empty), then a Quiz problems section (balls question, Maths/Physics quiz with step-by-step solution, at least one vs exactly one note). A∩B picture now sits above the addition-rule cell. Runs top to bottom without errors.
- 14b_Probability_Rules_Bayes_Notes.ipynb added from the teacher's Colab notes: addition and multiplication rules, marginal vs joint, conditional probability, Bayes, tree diagram, doubts. Row added to STUDY_MAP.md.
- Learned: union is not "common" (common = intersection); at least one = union, exactly one = union minus both, neither = 1 - union.
- Pending: explanations the learner asked for in 13b (why AND to OR gives the union, multiplication rule with independent vs dependent example, P(A and B) = P(A) x P(B given A) example, the 20.27% note); solve the quiz question from the lost screenshot (10:23:17 AM, paste the text); Q1-Q8 in 13b; then the older pending items above.
- Screenshots in macOS TemporaryItems cannot be read. Paste images into chat or save them to Desktop.

## Update 2026-12-09: probability practice, 13 reorder, 13b explanations and Bayes problems
- 13_Probability.ipynb reordered: Part 1 class notes (syllabus, use cases, coin simulation, dataset, terminology, events), Part 2 practice (Lesson 1, Q1-Q8). Q1-Q8 answers checked: Q3 comment, Q6 sum check and Q7 sum/most likely/comment still to write.
- 13b_Probability.ipynb: added explanations for AND vs OR (union), multiplication rule (independent vs dependent, tree diagrams, P(A and B) = P(A) x P(B given A)), the independent-or-dependent test with 5 examples, the 20.27% note with a code check, a counting basics lesson (slots, multiply, at least one = total - none), and quiz solutions: T-shirt returns, telecom manager (total probability + Bayes), rare disease 99% with a detailed explanation, SQL and Excel.
- Learned: pick count vs damaged count (2/5 means 2 damaged parcels among 5 in the box, not 2 picks); second pick denominator drops by one per pick already taken; conditional probability shrinks the sample space; Bayes = one route / all routes; machine Bayes function (loop over keys for the bottom number).
- Pending: 13b Lesson 2 Q1-Q8 (empty), practice cell for the rare disease variant (P(D)=0.1), finish 13 Q3/Q6/Q7 comments, then older items above. Function prob_machine_c_given_defective was solved in chat, not saved in a notebook.
- Pushed to main up to commit 9abb8ba. This PROGRESS.md update is not committed.
