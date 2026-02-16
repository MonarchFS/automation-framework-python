from utils.config_loader import Config
#this test is a smple test to check conifg  load
def test_load_config():
    config = Config(env="qa")
    assert config.browser == "chrome"
    assert config.ui_base_url is not None
