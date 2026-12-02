from pathlib import Path


def test_preview_has_scroll_area_and_elided_labels():
    source = (Path(__file__).resolve().parents[1] / 'jatayu_driver_assistant' / 'app.py').read_text()
    assert 'class ElidedLabel(QLabel)' in source
    assert 'QFontMetrics(self.font()).elidedText' in source
    assert 'self.preview_scroll = QScrollArea()' in source
    assert 'row.setMinimumHeight(68)' in source


def test_preview_does_not_hide_rows_during_refresh():
    source = (Path(__file__).resolve().parents[1] / 'jatayu_driver_assistant' / 'app.py').read_text()
    assert 'row.setVisible(' not in source


def test_overview_banner_and_statistics_cannot_be_forced_to_overlap():
    """A short window must scroll the Overview rather than compress its hero."""
    source = (Path(__file__).resolve().parents[1] / 'jatayu_driver_assistant' / 'app.py').read_text()
    assert "hero.setMinimumHeight(164)" in source
    assert "self.hero_title.setMinimumHeight(64)" in source
    assert "layout.setSizeConstraint(QLayout.SizeConstraint.SetMinimumSize)" in source
    assert "self.overview_scroll = QScrollArea()" in source
    assert "self.overview_scroll.setWidget(page)" in source
    assert "self.stack.addWidget(self.overview_scroll)" in source
