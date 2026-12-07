# Notes

* City aliases failed when input casing differed from the alias keys.
* Experience ranges used the last number, which excluded eligible freshers.
* Duplicate posts slipped through when company, title, or city casing differed.
* I normalized the duplicate key and used the smallest number in experience ranges.
* I added case-insensitive search and a GET /jobs endpoint sorted newest first.
* I discarded extra copies of each matching post, keeping the latest in search results.
* The three original tests pass unchanged.

