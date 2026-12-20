# Concatenate DataFrames

A library exports one table of loans each morning. To see a week of activity, the librarian wants the records from each day to follow the previous day’s records. **Vertical concatenation** extends the table with more observations.

## Column names establish the alignment

Monday’s file has fields Book and Days. It contains Atlas for 5 days and Dune for 8. Tuesday’s file lists Days first and Book second, with the values 3 and Maps.

| Book | Days |
| --- | --- |
| Atlas | 5 |
| Dune | 8 |
| Maps | 3 |

The last loan still has Maps under Book. Reading Tuesday’s values by position alone would put 3 under Book and Maps under Days. A table can have the right dimensions and still contain that mistake.

## Row order comes from the sources

The two Monday rows precede the one Tuesday row. A loan that appears in both files contributes a row each time. Deciding whether those records refer to the same real event would require a separate rule.

With a shared set of fields, row counts add while the width stays fixed. Here the combined shape is three rows by two columns. If a future file introduced another field, pandas could align the union of names and leave gaps where a field was absent.

## Row labels can repeat

Daily exports often start numbering rows at zero. Combining the files can therefore produce repeated row labels. Assigning fresh consecutive labels changes how rows are addressed while preserving their order and contents.

## Common mistakes to avoid

- **Lining up raw lists by position** mixes fields when a file changes column order.
- **Placing tables side by side** adds fields instead of appending observations.
- **Discarding repeated records** changes both the data and the reported height.