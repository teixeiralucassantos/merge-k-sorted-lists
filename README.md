# merge-k-sorted-lists

Merging k already-sorted lists into one sorted list, built entirely
from scratch, using a min-heap of size k: the smallest not-yet-used
element across all k lists is always at the top of the heap,
retrievable in O(log k), giving O(n log k) time overall for n total
elements - useful for combining several pre-sorted streams (log
files from different servers, search results from different
shards) into one unified sorted sequence.

## Decisions worth knowing

- **The heap stores `(value, counter, list_index, element_index)`
  tuples, with a strictly increasing counter as the tie-breaker.**
  Python's heap compares tuples element by element, so if two
  elements from different lists have equal values, it would fall
  through to comparing `list_index` next - which works for
  orderable indices, but the counter makes the tie-break explicit
  and avoids ever needing to compare the actual list contents
  themselves as a fallback.
- **An honest performance finding, not hidden**: on CPython, this
  heap-based merge can actually run *slower* in wall-clock time
  than naively flattening all the lists and calling the built-in
  `sorted()` - confirmed directly in the demo (500 lists of 200
  elements: ~0.067s for the heap merge vs. ~0.010s for flatten-and-
  sort). This isn't a bug: `sorted()` is a highly optimized
  C-implemented Timsort, while every heap push/pop here pays
  Python-level interpreter overhead per element. The heap
  approach's O(n log k) complexity is a genuine asymptotic
  improvement over O(n log n) sorting when k is much smaller than
  n, but in pure Python, constant-factor overhead can outweigh
  that advantage at practical sizes - this implementation is
  included for its instructive k-way-merge structure (and for
  cases like an external-memory or streaming merge where loading
  every list into memory to sort it directly isn't an option), not
  because it's always the fastest choice in CPython.
- **Each input list must already be individually sorted in
  ascending order** - this is the fundamental precondition of
  k-way merging and is not validated at runtime, consistent with
  how merge functions are conventionally specified (validating it
  would cost an extra full pass per list, defeating the point of
  relying on the lists already being sorted).

## Usage

```python
from merge_k_sorted_lists import merge_k_sorted_lists

merge_k_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]])
# [1, 1, 2, 3, 4, 4, 5, 6]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: merging sorted log
streams from several servers into one timeline, mixed empty/non-
empty lists, a direct performance comparison against naive flatten-
and-sort (with the honest result reported either way), and 300
random configurations of lists all matching flatten-and-sort
exactly.

- `test_many_random_sets_of_lists_match_flattening_and_sorting_directly`
  and the demo's larger-scale version are the strongest available
  correctness checks - the heap-based merge must always produce
  exactly the same multiset in exactly the same order as the
  simplest possible reference implementation.

## Known limitations

- Assumes every input list is already sorted in ascending order;
  passing an unsorted list will not raise an error but will
  silently produce an incorrectly ordered result, since the
  algorithm relies entirely on that precondition.
- As measured in the demo, this is not necessarily faster in
  practice than flattening and calling `sorted()` directly in
  CPython - its advantage is asymptotic (useful when k is small
  relative to n, or in streaming/external-memory contexts), not a
  guaranteed wall-clock win at every scale.
