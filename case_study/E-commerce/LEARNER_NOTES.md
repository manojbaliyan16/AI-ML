# Stage 0 notes (revision)

Story: Meera (manager) asks questions, you are the data engineer, Riya (customer 12431) is the example customer.

Stage 0 flow: load -> inspect -> parse dates -> Month/Year -> Customer_Type -> merge discount -> merge customers + tax -> Invoice Value -> validate.

## 1-2. Inspect and missing values (done)
- `info()` shows structure and dtypes, `shape` shows size, `isna().sum()` counts blanks per column.
- To see rows with blanks: `df[df.isna().any(axis=1)]`. `axis=1` means look across columns, one row at a time.
- Result: no missing values in any of the 5 tables.
- Do not fill blanks with 0 blindly. Ask what the blank means (no coupon -> 0 is fine, unknown Quantity -> not fine).
- `sales.duplicated().sum()` counts fully repeated rows. Result: 0. Repeated Transaction_ID is normal (one row per product).

## 3. Parse dates, Month, Year, Month_Name (done)
- `Transaction_Date` (sales) and `Date` (marketing) were text (`object`). Convert and SAVE the result:
  `sales["Transaction_Date"] = pd.to_datetime(sales["Transaction_Date"])`. Without the left side it is thrown away.
- `.dt` only works on real dates. Re-running the load cell turns dates back to text, so convert first after any reload.
- Columns: `Month = .dt.month`, `year = .dt.year`, `Month_Name = .dt.strftime("%b")`.
- Why short names: the discount table uses Jan, Feb ... so Month_Name must match it exactly.
- Month number sorts in calendar order, names sort alphabetically.
- `sales[["a","b","c"]] = sales` fails: the right side must have exactly as many columns as the left list.

## 4. Customer_Type (done)
- `first_date = groupby("CustomerID")["Transaction_Date"].transform("min")`.
  `transform` returns one value per original row (52924), plain `min()` returns one per customer (1468).
- New if row month AND year equal first_date's month and year, otherwise Existing:
  `np.where(same_month & same_year, "New", "Existing")`.
- A customer is New for their whole first month, so Riya's Jan 2 and Jan 3 rows are both New.
- Result: New 32033, Existing 20891, total 52924 (these are rows, not customers).

## 5. Merge sales with discount (in progress)
- Keys: Product_Category (same name both sides) and Month_Name (sales) vs Month (discount).
  `left_on` = key columns in the left table, `right_on` = matching columns in the right table, paired by position.
- `how="left"` keeps every sales row.
- `sales_d = sales.merge(discount, how="left", left_on=["Product_Category","Month_Name"], right_on=["Product_Category","Month"])`
- Both tables have `Month`, so pandas renames to `Month_x` (sales) and `Month_y` (discount).
- Check: row count stays 52924. Result shape (52924, 18).
- 400 rows have NaN in Month_y, Coupon_Code, Discount_pct together: these all come from the discount table, so an unmatched row is missing all three.
- Cause: categories Backpacks (89), Fun (160), Google (105), More Bags (46) do not exist in the discount table.
- Debug recipe for unexpected nulls after a merge:
  1. Filter the null rows. 2. `value_counts()` on category and month. 3. Compare sets: `set(a) - set(b)`.
- Fix: no coupon means 0% discount. `Discount_pct = Discount_pct.fillna(0) / 100` (also turns 10,20,30 into fractions).

## Still to do
- 6. Merge customers (on CustomerID) and tax (on Product_Category).
- 7. Invoice Value = ((Quantity * Avg_Price) * (1 - Discount_pct) * (1 + GST)) + Delivery_Charges.
  Open question: apply Discount_pct to all rows or only Coupon_Status == "Used"? Check the Scaler problem statement.
- 8. Validate: row count, nulls, hand-check one invoice.
