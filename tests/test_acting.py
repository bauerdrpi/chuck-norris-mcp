from chuck_norris_mcp.acting import get_career_info, get_filmography


def test_get_filmography_all():
    entries = get_filmography()
    assert len(entries) >= 20
    titles = [e.title for e in entries]
    assert "Missing in Action" in titles
    assert "Walker, Texas Ranger" in titles


def test_get_filmography_filter_by_decade():
    entries_80s = get_filmography(decade=1980)
    assert len(entries_80s) > 0
    for e in entries_80s:
        assert 1980 <= e.year < 1990


def test_get_filmography_filter_by_type_movie():
    movies = get_filmography(type_filter="movie")
    assert len(movies) > 0
    for m in movies:
        assert m.type == "movie"


def test_get_filmography_filter_by_type_tv():
    tv = get_filmography(type_filter="tv")
    assert len(tv) > 0
    for t in tv:
        assert t.type == "tv"


def test_get_filmography_combined_filter():
    entries = get_filmography(decade=1990, type_filter="tv")
    assert len(entries) > 0
    for e in entries:
        assert 1990 <= e.year < 2000
        assert e.type == "tv"


def test_get_career_info():
    info = get_career_info()
    assert info["name"] == "Carlos Ray 'Chuck' Norris"
    assert "bio" in info
    assert len(info["career_highlights"]) > 0
    assert len(info["awards"]) > 0
    assert len(info["famous_roles"]) > 0
