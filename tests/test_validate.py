from validate import find_problems


def test_good_data_has_no_problems():
    vlans = [{"id": 10, "name": "USERS"}, {"id": 20, "name": "VOICE"}]
    assert find_problems(vlans) == []


def test_same_id_twice_is_found():
    vlans = [{"id": 20, "name": "VOICE"}, {"id": 20, "name": "SERVERS"}]
    assert find_problems(vlans) == ["VLAN 20 is in the list twice"]


def test_id_too_big_is_found():
    vlans = [{"id": 5000, "name": "USERS"}]
    assert find_problems(vlans) == ["VLAN 5000 is not between 1 and 4094"]
