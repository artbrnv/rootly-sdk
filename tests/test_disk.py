from rootly_sdk.disk import count_free_space, get_roots, list_root_free_space


def test_get_roots_returns_list_of_strings() -> None:
    roots = get_roots()
    assert isinstance(roots, list)
    assert all(isinstance(root, str) for root in roots)


def test_list_root_free_space_value_types() -> None:
    free_space = list_root_free_space()
    assert isinstance(free_space, dict)
    assert all(isinstance(key, str) for key in free_space)
    assert all(isinstance(value, int) for value in free_space.values())
    assert all(value >= 0 for value in free_space.values())


def test_count_matches_sum_of_roots() -> None:
    free_space = list_root_free_space()
    assert count_free_space() == sum(free_space.values())
