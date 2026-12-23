from lich_nhieu_ben import merge_all


def test_merge_all_khong_ben():
    assert merge_all([]) == []


def test_merge_all_mot_ben_tao_list_moi():
    only = ["08:00", "20:00"]
    board = merge_all([only])
    assert board == ["08:00", "20:00"]
    assert board is not only
    board.append("21:00")
    assert only == ["08:00", "20:00"]


def test_merge_all_hai_ben():
    a = ["05:30", "09:15"]
    b = ["06:00", "13:00"]
    assert merge_all([a, b]) == ["05:30", "06:00", "09:15", "13:00"]


def test_merge_all_co_ben_rong_o_giua():
    a = ["05:30", "09:15"]
    b = ["07:00", "10:30"]
    assert merge_all([a, [], b]) == ["05:30", "07:00", "09:15", "10:30"]


def test_merge_all_ba_ben_khong_sua_lich_goc():
    mien_dong = ["05:30", "09:15", "22:00"]
    mien_tay = ["06:00", "13:00"]
    an_suong = ["07:00", "10:30", "23:00"]
    res = merge_all([mien_dong, mien_tay, an_suong])
    assert res == [
        "05:30",
        "06:00",
        "07:00",
        "09:15",
        "10:30",
        "13:00",
        "22:00",
        "23:00",
    ]
    assert mien_dong == ["05:30", "09:15", "22:00"]
    assert mien_tay == ["06:00", "13:00"]
    assert an_suong == ["07:00", "10:30", "23:00"]


def test_merge_all_tat_ca_ben_rong():
    assert merge_all([[], [], []]) == []