from engine.timeline import Clip, Timeline


def test_roundtrip(tmp_path):
    tl = Timeline(clips=[Clip("a.mp4", 0, 4), Clip("b.mp4", 10, 14, speed=2.0, zoom=1.15)])
    p = tmp_path / "timeline.json"
    tl.to_json(p)
    loaded = Timeline.from_json(p)
    assert loaded == tl
    assert loaded.duration == 6.0
