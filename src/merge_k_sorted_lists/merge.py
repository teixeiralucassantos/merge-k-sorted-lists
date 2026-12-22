"""Merging k sorted lists into one sorted list, built from scratch,
using a min-heap of size k rather than merging lists two at a time.
With a heap, the next smallest element across all k lists is always
at the top in O(log k), giving O(n log k) total time for n elements
across all lists combined - merging pairwise instead would cost
O(n log k) too in the best balanced case, but naive repeated
two-list merges (merge list 1 into the result, then list 2, and so
on) cost O(n * k) in the worst case."""

from __future__ import annotations

import heapq

__all__ = ["merge_k_sorted_lists"]


def merge_k_sorted_lists(lists: list[list]) -> list:
    """Merges `lists` (each already individually sorted in
    ascending order) into a single sorted list containing every
    element from all of them."""
    heap = []
    # A counter breaks ties when two elements from different lists
    # are equal, since tuples compare their second element next and
    # the actual values might not be orderable against each other
    # (or might be, but shouldn't need to be, for this to work).
    counter = 0
    for list_index, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], counter, list_index, 0))
            counter += 1

    result = []
    while heap:
        value, _, list_index, element_index = heapq.heappop(heap)
        result.append(value)

        next_index = element_index + 1
        if next_index < len(lists[list_index]):
            heapq.heappush(heap, (lists[list_index][next_index], counter, list_index, next_index))
            counter += 1

    return result
