from chuck_norris_mcp.martial_arts import get_chuck_arts, get_info, list_all


def test_list_all_returns_entries():
    arts = list_all()
    assert len(arts) >= 10
    names = [a.name for a in arts]
    assert "Tang Soo Do" in names
    assert "Brazilian Jiu-Jitsu" in names


def test_get_info_found():
    art = get_info("karate")
    assert art is not None
    assert art.name == "Karate"
    assert art.origin == "Japan (Okinawa)"


def test_get_info_not_found():
    assert get_info("underwater basket weaving") is None


def test_get_chuck_arts():
    chuck_arts = get_chuck_arts()
    assert len(chuck_arts) >= 6
    for art in chuck_arts:
        assert art.chuck_belt_rank is not None


def test_chuck_arts_include_chun_kuk_do():
    names = [a.name for a in get_chuck_arts()]
    assert "Chun Kuk Do" in names


def test_non_chuck_arts_excluded():
    chuck_names = {a.name for a in get_chuck_arts()}
    assert "Kung Fu" not in chuck_names
    assert "Muay Thai" not in chuck_names
