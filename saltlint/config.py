# -*- coding: utf-8 -*-
# Copyright (c) 2020 Warpnet B.V.

import os
import sys
import pathspec  # type: ignore
import yaml

import saltlint.utils


default_rulesdir = os.path.join(os.path.dirname(saltlint.utils.__file__), 'rules')


class SaltLintConfigError(Exception):
    pass


class Configuration(object):

    def __init__(self, options={}):
        self._options = options
        config = options.get('c')

        # Configuration file is not set, defaults to ".salt-lint".
        if config is None:
            config = get_config_path()

        # Read the configuration file contents if it exists.
        if config and os.path.exists(config):
            with open(config, 'r', encoding="UTF-8") as f:
                content = f.read()
        else:
            content = None

        # Parse the content of the file as YAML
        self._parse(content)

    def _parse(self, content):
        pass

    def is_file_ignored(self, filepath, rule):
        rule = str(rule)
        if rule not in self.rules or 'ignore' not in self.rules[rule]:
            return False
        return self.rules[rule]['ignore'].match_file(filepath)


def get_config_path():
    """Return local configuration file."""
    pass
