import random

from merge_k_sorted_lists import merge_k_sorted_lists


class TestMergeKSortedLists:
    def test_a_known_example_with_three_lists(self):
        assert merge_k_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]

    def test_an_empty_list_of_lists_merges_to_an_empty_list(self):
        assert merge_k_sorted_lists([]) == []

    def test_a_single_empty_list_merges_to_an_empty_list(self):
        assert merge_k_sorted_lists([[]]) == []

    def test_some_lists_empty_and_some_not_are_handled_correctly(self):
        assert merge_k_sorted_lists([[1], [], [2]]) == [1, 2]

    def test_a_single_list_merges_to_itself(self):
        assert merge_k_sorted_lists([[3, 7, 9]]) == [3, 7, 9]

    def test_duplicate_values_across_lists_are_all_preserved(self):
        assert merge_k_sorted_lists([[1, 1], [1, 1]]) == [1, 1, 1, 1]

    def test_the_result_is_always_in_sorted_order(self):
        result = merge_k_sorted_lists([[5, 10, 20], [1, 15], [3, 7, 30]])
        assert result == sorted(result)


class TestRandomStressAgainstFlattenAndSort:
    def test_many_random_sets_of_lists_match_flattening_and_sorting_directly(self):
        """The core correctness property: merging k already-sorted
        lists must produce exactly the same multiset of elements,
        in exactly the same sorted order, as simply flattening all
        the lists together and sorting the result directly - the
        only way to be confident the heap-based merge never drops,
        duplicates, or misorders an element."""
        rng = random.Random(1)
        for _ in range(300):
            k = rng.randint(0, 8)
            lists = [
                sorted(rng.randint(0, 30) for _ in range(rng.randint(0, 10)))
                for _ in range(k)
            ]
            expected = sorted(x for lst in lists for x in lst)
            assert merge_k_sorted_lists(lists) == expected
