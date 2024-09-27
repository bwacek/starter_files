#!/usr/bin/env python3
import logging
import os
import pathlib
import pprint

from dynaconf import Dynaconf

pp = pprint.PrettyPrinter()
logger = logging.getLogger()


class Configuration:
    def __init__(self, config_dir_str: str):
        self.config_dir_path = pathlib.Path(config_dir_str)

        # Retrieve and display settings
        settings_files = [
            self.config_dir_path / "settings.yaml",
            self.config_dir_path / ".secrets.yaml",
        ]
        self.settings = Dynaconf(
            settings_files=settings_files,
            environments=True,
            load_dotenv=True,
        )

    def get_settings(self) -> Dynaconf:
        return self.settings

    def print_env_vars(self) -> None:
        print("Environment Variables:")
        for name, value in os.environ.items():
            print(f"{name}: {value}")

    def log_env_vars(self) -> None:
        logger.debug("Environment Variables:")
        for name, value in os.environ.items():
            logger.debug(f"{name}: {value}")

    def print_settings(self) -> None:
        print("Settings from DynaConf:\n" + pp.pformat(self.settings.as_dict()))

    def log_settings(self) -> None:
        logger.debug("Settings from DynaConf:\n" + pp.pformat(self.settings.as_dict()))
