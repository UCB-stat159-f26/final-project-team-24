source("functions/call_source_shares.R")

counts <- rbind(c(1, 3), c(4, 0))
expected <- rbind(c(25, 75), c(100, 0))

stopifnot(isTRUE(all.equal(call_source_shares(counts), expected)))
cat("Test passed\n")
