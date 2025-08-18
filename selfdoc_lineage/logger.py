import logging
from .config_loader import ConfigLoader

class DeveloperFilter(logging.Filter):
    """Inject developer name into log records."""
    def __init__(self, developer_name: str):
        super().__init__()
        self.developer_name = developer_name

    def filter(self, record):
        record.developer = self.developer_name
        return True


class LineageLogger:
    def __init__(self, config_path: str = "config.yaml"):
        # Load config
        self.config_loader = ConfigLoader(config_path)

        log_level = self.config_loader.get("logging", "level", "INFO")
        log_format = self.config_loader.get("logging", "format", "%(message)s")
        log_to_file = self.config_loader.get("logging", "log_to_file", False)
        file_name = self.config_loader.get("logging", "file_name", "lineage.log")
        developer_name = self.config_loader.get("developer", "name", "UnknownDev")

        # Create logger
        self.logger = logging.getLogger("LineageLogger")
        self.logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))

        formatter = logging.Formatter(log_format)

        # Console handler
        ch = logging.StreamHandler()
        ch.setFormatter(formatter)
        ch.addFilter(DeveloperFilter(developer_name))
        self.logger.addHandler(ch)

        # File handler (if enabled)
        if log_to_file:
            fh = logging.FileHandler(file_name)
            fh.setFormatter(formatter)
            fh.addFilter(DeveloperFilter(developer_name))
            self.logger.addHandler(fh)

    def log(self, message: str, level: str = "INFO"):
        log_method = getattr(self.logger, level.lower(), self.logger.info)
        log_method(message)
