# Merge DataFrames

An order table records what people bought. A customer table records where they live. A **join** connects those facts using a shared field, called the key. Two rows can belong together even when they occupy different positions in their tables.

## The join type decides which records survive

Suppose the left table contains orders for customers 8 and 3. The right table contains addresses for customers 3 and 6. Only customer 3 appears on both sides.

- **Inner** keeps the match for 3.
- **Left** keeps both orders. Customer 8 has a missing address.
- **Right** keeps both addresses. Customer 6 has no order details.
- **Outer** includes all three customers, with gaps wherever one side has no record.

A missing quantity has a different meaning from a recorded quantity of zero. Here the missing cells are represented by numeric NaN, which pandas recognizes as missing data.

## Repeated keys produce pairs

Suppose customer 3 has two orders and three saved addresses. Each order matches all three addresses, so a join on customer alone produces six rows for that customer. The key identifies a person, yet it cannot tell us which address was used for a particular order. That would require a more specific relationship.

For a hash join with fixed-width records, expected work grows with the sizes of both inputs plus the number of output rows. A thousand records on each side sharing one key produce a million pairs. The result can take much more space than the inputs combined.

## Where a field came from

Both tables might contain a field named Date. The order date and the date an address was added are separate facts. Pandas normally distinguishes overlapping non-key names with the suffixes _x for the left and _y for the right. The shared key itself appears once.

## Common mistakes to avoid

- **Pairing rows by position** can give a customer someone else’s order.
- **Keeping one row per key** loses legitimate combinations when a key repeats.
- **Filling unmatched cells with zero** turns missing facts into recorded measurements.
- **Renaming the shared key twice** creates an extra field in the result.