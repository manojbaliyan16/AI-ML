# Module 1 study map (NumPy and Pandas, EDA, Probability)

Open the notebooks in `notebooks/` in this order. Each notebook has a header cell with the topic, previous and next notebook, and the data it needs. The number in the file name is the revision order.

## How to revise after a long break
1. Read the "Key ideas" column below for the notebook you are on. Try to say each idea in one sentence without looking.
2. Open the notebook and re-run the concept-notes cells, then redo the question cells without looking at your old answers.
3. Notebooks 10 to 13 contain the most recent material. If time is short, start at 07 (GroupBy), skip 01 to 06 unless a topic feels weak.
4. `99_My_Quiz_Problems` is practice for any time.

## Order

| # | Notebook | Topic | Key ideas to re-learn | Data |
|---|---|---|---|---|
| 01 | `01_NumPy_Session4` | NumPy basics | arrays, indexing and slicing, one-hot encoding, `np.vsplit` | `zomato_dataset.csv` |
| 02 | `02_Pandas_Basics_Session5` | Pandas basics (Zomato) | read csv, selecting columns and rows, cleaning a text column (`NEW` to 0), filtering | `zomato_dataset.csv`, `assignment_dataset.csv` |
| 02b | `02b_Pandas_Detailed_Nov26` | Pandas in detail | `loc` vs `iloc`, updating values, finding duplicates | `zomato_dataset.csv` |
| 03 | `03_Amazon_Class_Notes_Nov26` | Amazon DA 1, teacher's notes | load orders and products, clean prices, left join, unique product id, category-wise median rating | `orders.csv`, `products.csv` |
| 04 | `04_Amazon_DA1_Load_Clean_Merge` | Amazon DA 1 live class | Lesson 1 load and check (shape, missing, duplicates); Lesson 2 price cleaning (`str.replace`, `to_numeric(errors="coerce")`); Lesson 3 merge (inner, left, right, outer, `indicator`, `validate`) | `amazon_data4` |
| 05 | `05_Merge_Handson_Session6` | Merge exercises | predict the row count, NaN placement, which join to use | small tables |
| 05b | `05b_Merge_Handson_Session6_part2` | Merge on real data | duplicate keys, cleaning `user_id` and returns, join checks | `amazon_data4` |
| 06 | `06_String_Split_Lesson4` | `str.split` | `str.split`, `expand=True`, brand and product id from text | `products.csv` |
| 07 | `07_GroupBy_from_scratch` | GroupBy | split-apply-combine, `sum`/`mean`, `size` vs `count`, `sort_values`, `idxmax`, two keys, `reset_index` vs `as_index=False`, `agg`, named aggregation | `products.csv` |
| 08 | `08_GroupBy_filter_G3` | Group filter | `filter` on groups, keep groups by size or condition | `products.csv` |
| 09 | `09_Apply_Vectorization_Sprint` | apply and speed | `Series.apply`, `axis=1`, vectorization vs apply, lazy execution, `str.split` | `orders.csv`, `products.csv` |
| 10 | `10_Pivot_Melt` | Reshaping | groupby vs `pivot_table`, Series vs DataFrame after groupby, `melt` wide to long, top N years, random seed | `sales.csv`, dummy data |
| 11 | `11_Visualization_class` | Univariate and bivariate plots | histogram, boxplot, bins, skew, countplot vs barplot, scatter, line plot | `products.csv` |
| 11b | `11b_Visualization_DA3_merged` | Visualization class notes (merged) | seaborn gallery, KDE, dates on the x-axis, outliers, correlation vs causation | `df_amazon.csv` |
| 12 | `12_Multivariate_Part4` | Multivariate analysis | IQR and outlier fences, covariance vs correlation, correlation vs causation, heatmap colours, pairplot, hue subplots, stacked plots | Google Drive Amazon data, `monthly_ratings.csv` |
| 13 | `13_Probability` | Probability | probability = favourable / total, complement, sample space, event types, intersection, union, complement on the Sachin ODI data | `Sachin_ODI.csv` |
| 13b | `13b_Probability` | Probability, Part 2 | classical, marginal, joint and conditional probability, multiplication rule, independent vs dependent events, `pd.crosstab` with `normalize`, counting basics (multiply the choices, "at least one" = total - none) | `Sachin_ODI.csv` |
| 14b | `14b_Probability_Rules_Bayes_Notes` | Probability rules and Bayes (teacher's notes) | addition rule, multiplication rule, marginal vs joint, conditional probability (apple bucket), Bayes' theorem, tree diagram, doubts (concat vs outer merge for union, keywords and, or, neither, given) | `Sachin_ODI.csv` |
| 99 | `99_My_Quiz_Problems` | Practice problems | pivot, apply with `axis=1`, merge types, group filter | small tables |

## Other folders
- `docs/` pre-reads and class documents.
- `data/` datasets (CSV files are not committed). If a file is missing, the notebook that uses it has the download cell.
- `PROGRESS.md` log of what was covered and what is still pending.

## Adding a new notebook
Use the next number, for example `14_Distributions.ipynb`, and add a row to the table above.
