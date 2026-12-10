# Calculate the percentage of calls from each source within each call type.
# Input: a count table with call types as rows and sources as columns.
# Output: a table of row percentages, rounded to one decimal place.
call_source_shares <- function(counts) {
  round(100 * prop.table(counts, margin = 1), 1)
}
