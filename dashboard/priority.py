"""The order "new problems" are offered in: most useful for data engineer interviews first.

Why this order (edit freely - the queue just takes the first unsolved problem in this list):
  tier 1  what DE work and DE screens are made of: dedupe / count / group, anti-joins, window functions, top-K, interval merging, DAG order
  tier 2  the rest of SQL / PySpark, then the patterns that show up as short Python questions (sliding window, stacks, binary search, graphs, trees)
  tier 3  worth knowing, rarely asked for DE roles: linked lists, DP, matrix puzzles, backtracking, bit tricks
Problems not listed here (new ones you add) come after everything, in file order. Hard problems live in the "Feeling like a challenge?" pool, not here.
SQL keys are 02_sql::Qn, PySpark keys are <file>::<name>, DSA keys are <file>::<function>.
DSA problems are ordered by 01_dsa/de_relevance.json instead of their place in these lists.
"""
import problems

TIER_1 = [
    "02_sql::Q3",                                          # duplicate emails: GROUP BY ... HAVING, the first question of half of all DE screens
    "02_hashmaps_sets.py::contains_duplicate", "02_hashmaps_sets.py::two_sum",
    "02_sql::Q7", "02_sql::Q6",                            # anti-joins: rows with no match
    "02_aggregations_joins.py::revenue_by_region",
    "02_hashmaps_sets.py::valid_anagram", "02_hashmaps_sets.py::group_anagrams",
    "02_sql::Q1", "02_sql::Q8",                            # Nth-highest value, running total
    "01_dataframe_basics.py::filter_not_eu",               # the NULL trap in filters
    "01_arrays_strings.py::merge_intervals", "09_heaps.py::top_k_frequent",
    "02_sql::Q5", "02_sql::Q2",
    "02_aggregations_joins.py::customers_without_orders",
    "02_hashmaps_sets.py::ransom_note", "02_hashmaps_sets.py::majority_element",
    "02_sql::Q9", "02_aggregations_joins.py::orders_with_customer",
    "01_arrays_strings.py::merge_sorted_array",            # merging sorted streams
    "02_sql::Q10", "03_windows.py::top_n_per_group", "07_sliding_window.py::longest_substring_no_repeat", "09_heaps.py::kth_largest",
    "03_windows.py::running_total", "02_sql::Q4", "03_windows.py::latest_per_key",
    "04_stacks_queues.py::valid_parentheses", "03_two_pointers.py::two_sum_ii",
    "02_sql::Q14", "02_aggregations_joins.py::pivot_status_counts", "02_sql::Q16", "03_windows.py::pct_of_total",
    "11_graphs.py::course_schedule",                       # topological sort = pipeline / DAG dependencies
    "02_sql::Q12", "03_windows.py::delta_from_previous",
    "01_arrays_strings.py::max_profit", "02_hashmaps_sets.py::jewels_and_stones",
]

TIER_2 = [
    # PySpark and SQL that is left
    "01_dataframe_basics.py::select_and_rename", "01_dataframe_basics.py::tier_customers", "01_dataframe_basics.py::clean_emails",
    "01_dataframe_basics.py::days_to_ship", "01_dataframe_basics.py::null_report", "02_aggregations_joins.py::customers_with_big_orders",
    "02_aggregations_joins.py::employees_with_manager", "02_aggregations_joins.py::join_with_broadcast", "03_windows.py::moving_avg3",
    "04_complex_types.py::explode_tags", "04_complex_types.py::tag_summary", "04_complex_types.py::struct_flatten", "02_sql::Q19",
    "05_performance_and_plans.py::partition_by_key", "05_performance_and_plans.py::lookup_by_id", "05_performance_and_plans.py::fewer_partitions",
    "05_performance_and_plans.py::approx_distinct_users", "05_performance_and_plans.py::label_length",
    # short Python patterns
    "07_sliding_window.py::min_size_subarray_sum", "07_sliding_window.py::max_average_subarray", "07_sliding_window.py::max_consecutive_ones_iii",
    "07_sliding_window.py::longest_repeating_replacement", "07_sliding_window.py::permutation_in_string",
    "09_heaps.py::last_stone_weight", "09_heaps.py::k_closest_points",
    "04_stacks_queues.py::daily_temperatures", "04_stacks_queues.py::min_stack", "04_stacks_queues.py::eval_rpn", "04_stacks_queues.py::baseball_game",
    "01_arrays_strings.py::summary_ranges", "01_arrays_strings.py::remove_duplicates", "01_arrays_strings.py::remove_duplicates_ii",
    "01_arrays_strings.py::remove_element", "01_arrays_strings.py::product_except_self", "01_arrays_strings.py::sort_colors",
    "01_arrays_strings.py::h_index", "01_arrays_strings.py::find_closest_number", "01_arrays_strings.py::longest_common_prefix",
    "01_arrays_strings.py::merge_alternately", "01_arrays_strings.py::is_subsequence", "01_arrays_strings.py::roman_to_int",
    "02_hashmaps_sets.py::max_balloons", "02_hashmaps_sets.py::valid_sudoku",
    "03_two_pointers.py::valid_palindrome", "03_two_pointers.py::sorted_squares", "03_two_pointers.py::reverse_string",
    "03_two_pointers.py::three_sum", "03_two_pointers.py::container_most_water", "03_two_pointers.py::three_sum_closest", "03_two_pointers.py::four_sum",
    "06_binary_search.py::binary_search", "06_binary_search.py::search_insert_position", "06_binary_search.py::first_bad_version",
    "06_binary_search.py::find_min_rotated", "06_binary_search.py::search_rotated", "06_binary_search.py::koko_bananas",
    "06_binary_search.py::search_2d_matrix", "06_binary_search.py::valid_perfect_square",
    "11_graphs.py::course_schedule_ii", "11_graphs.py::number_of_islands", "11_graphs.py::max_area_of_island", "11_graphs.py::rotting_oranges",
    "11_graphs.py::path_exists", "11_graphs.py::network_delay_time", "11_graphs.py::clone_graph", "11_graphs.py::pacific_atlantic",
    "11_graphs.py::min_cost_connect_points",
    # trees: nested data is a tree
    "08_trees.py::level_order", "08_trees.py::max_depth", "08_trees.py::average_of_levels", "08_trees.py::trie", "08_trees.py::invert_tree",
    "08_trees.py::same_tree", "08_trees.py::balanced_tree", "08_trees.py::diameter", "08_trees.py::symmetric_tree", "08_trees.py::path_sum",
    "08_trees.py::subtree_of_another", "08_trees.py::validate_bst", "08_trees.py::kth_smallest_bst", "08_trees.py::min_abs_diff_bst", "08_trees.py::lca_bst",
]

TIER_3 = [
    "01_arrays_strings.py::max_profit_ii", "01_arrays_strings.py::spiral_order", "01_arrays_strings.py::zigzag_convert", "01_arrays_strings.py::rotate_image",
    "12_dynamic_programming.py::climbing_stairs", "12_dynamic_programming.py::house_robber", "12_dynamic_programming.py::max_subarray",
    "12_dynamic_programming.py::coin_change", "12_dynamic_programming.py::fibonacci", "12_dynamic_programming.py::min_cost_climbing",
    "12_dynamic_programming.py::unique_paths", "12_dynamic_programming.py::jump_game", "12_dynamic_programming.py::longest_increasing_subsequence",
    "12_dynamic_programming.py::longest_common_subsequence",
    "05_linked_lists.py::reverse_list", "05_linked_lists.py::merge_two_lists", "05_linked_lists.py::linked_list_cycle", "05_linked_lists.py::middle_of_list",
    "05_linked_lists.py::remove_dupes_sorted_list", "05_linked_lists.py::remove_nth_from_end", "05_linked_lists.py::insert_gcd",
    "05_linked_lists.py::copy_random_list",
    "14_matrix.py::transpose", "14_matrix.py::set_zeroes", "14_matrix.py::diagonal_sum", "14_matrix.py::flip_and_invert", "14_matrix.py::toeplitz",
    "14_matrix.py::search_matrix_ii", "14_matrix.py::spiral_matrix_ii", "14_matrix.py::diagonal_traverse", "14_matrix.py::game_of_life",
    "14_matrix.py::kth_smallest_matrix",
    "10_backtracking.py::subsets", "10_backtracking.py::permutations", "10_backtracking.py::combinations", "10_backtracking.py::combination_sum",
    "10_backtracking.py::letter_combinations", "10_backtracking.py::generate_parentheses", "10_backtracking.py::word_search", "10_backtracking.py::jump_game_ii",
    "13_bit_manipulation.py::single_number", "13_bit_manipulation.py::number_of_1_bits", "13_bit_manipulation.py::add_binary", "13_bit_manipulation.py::base_7",
]

ORDER = {key: i for i, key in enumerate(TIER_1 + TIER_2 + TIER_3)}


def rank(key):
    """DSA: its data-engineering rank (01_dsa/de_relevance.json). Everything else: its position in the list above; problems that are not in it
    sort after all of them (sorted() is stable, so they keep file order)."""
    file, _, name = key.partition("::")
    if file[:2].isdigit() and file.endswith(".py"):
        ranked = problems.de_relevance().get(name)
        if ranked:
            return ranked[0] - 1
    return ORDER.get(key, len(ORDER))
