import yaml
from pathlib import Path

class ConfigLoader:
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self):
        """Load YAML config safely, handle missing/empty files."""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        with open(self.config_path, "r") as f:
            # safe_load returns None if file is empty → guard with `or {}`
            data = yaml.safe_load(f) or {}

        # Optional: validate expected sections exist
        self._validate(data)
        return data

    def get(self, section: str, key: str, default=None):
        """Fetch config[section][key], or return default if missing."""
        return self.config.get(section, {}).get(key, default)

    def reload(self):
        """Reload config file from disk (useful if file changes)."""
        self.config = self._load_config()

    def _validate(self, config_dict):
        """Basic schema check for expected sections/keys."""
        expected = {
            "logging": ["level", "format", "log_to_file", "file_name"],
            "defaults": ["reason"],
        }

        for section, keys in expected.items():
            if section not in config_dict:
                raise KeyError(f"Missing section in config: {section}")
            for key in keys:
                if key not in config_dict[section]:
                    raise KeyError(f"Missing key in config: {section}.{key}")
