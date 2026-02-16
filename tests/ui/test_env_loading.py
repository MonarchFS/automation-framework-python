def test_env_loading(config):
    assert config.browser is not None
    assert config.ui_base_url.startswith("http")