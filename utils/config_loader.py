import yaml
from pathlib import Path

class Config:
    """
    simple configuration loader.

    What:
    Loads environment specific yaml config.

    why:
    avoid hardcoding urls,browser,etc.
    allow running tests against dev/a/prod ithout code change.

    how:
    Config(env="qa") ---> loads config/qa.yaml
    """

    def __init__(self, env: str = "dev"): #if no env passed then default is dev overloading concept
        self.env = env
        self.config_data = self._load_config() #caller method for load config function

    def _load_config(self)->dict:
        config_path = Path(f"config/{self.env}.yaml") #this gets the config file path and construictor loads it

        if not config_path.exists():
            raise FileNotFoundError(f"Config file not found:{config_path}")

        with open(config_path, "r") as file:
            return yaml.safe_load(file) #Safer than yaml.load() (prevents arbitrary code execution)


    # ---- Properties for easy access ----
    #@property allows us to call a method like a variable.
    @property
    def browser(self):
        return self.config_data.get("browser")  #from the config data dictionary we use get than keyord browser to get the value

    @property
    def headless(self):
        return self.config_data.get("headless")

    @property
    def ui_base_url(self):
        return self.config_data.get("ui",{}).get("base_url")

    @property
    def api_base_url(self):
        return self.config_data.get("api",{}).get("base_url")


