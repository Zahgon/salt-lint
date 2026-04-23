# -*- coding: utf-8 -*-
# Copyright (c) 2013-2018 Will Thames <will@thames.id.au>
# Copyright (c) 2018 Ansible by Red Hat
# Modified work Copyright (c) 2020 Warpnet B.V.


class BaseFormatter(object):

    def __init__(self, colored=False):
        self.colored = colored

    def process(self, problems):
        for problem in problems:
            print(self.format(problem))

    def format(self, problem):
        raise NotImplementedError()

    def get_colors(self, use=True):
        """
        Return the colors as a dict, pass False to return the colors as empty
        strings.
        """
        pass
