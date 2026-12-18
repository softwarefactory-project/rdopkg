from rdopkg.conf import Config


def test_from_pyfile(tmp_path):
    conf_file = tmp_path / 'custom.py'
    conf_file.write_text("RDOINFO_REPO = '/path/to/rdoinfo'\nlower = 1\n")

    cfg = Config({'DISTRO': 'RDO'})
    assert cfg.from_pyfile(str(conf_file)) is True

    assert cfg['RDOINFO_REPO'] == '/path/to/rdoinfo'
    assert cfg['DISTRO'] == 'RDO'
    # only UPPERCASE names are loaded
    assert 'lower' not in cfg


def test_from_pyfile_missing_silent(tmp_path):
    cfg = Config()
    assert cfg.from_pyfile(str(tmp_path / 'missing.py'), silent=True) is False
