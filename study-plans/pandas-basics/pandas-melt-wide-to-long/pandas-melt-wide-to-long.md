# Melt Wide to Long

A class spreadsheet has one row per student and a separate column for each term’s mark. To draw a chart with term on the horizontal axis, it helps to have a Term field and a single Mark field. Turning column headings into observations is called **melting**.

## What stays fixed and what moves

Suppose Emi scored 7 in spring and 9 in autumn. Raj scored 8 in spring and 6 in autumn. Student identifies whose mark we are looking at. Spring and Autumn each describe a measurement.

If autumn is requested first, the long table begins with both autumn measurements.

| Student | Term | Mark |
| --- | --- | --- |
| Emi | Autumn | 9 |
| Raj | Autumn | 6 |
| Emi | Spring | 7 |
| Raj | Spring | 8 |

The term comes from a former heading. The mark comes from the cell beneath it. The student name is repeated so that every mark can still be traced to its original row.

## Counting the new rows

Each chosen measurement contributes a complete block of source rows. Two students and two selected terms produce four rows. Adding another identifier, such as class, would make each row wider without increasing the number of marks.

The requested measurement order controls the blocks. Within a block, the original students stay in their original sequence. This also works for a single measurement, which produces just one block.

## Common mistakes to avoid

- **Finishing one student at a time** interleaves the terms instead of keeping each term together.
- **Treating identifiers as measurements** turns names or classes into marks.
- **Using every available column** introduces measurements outside the request.