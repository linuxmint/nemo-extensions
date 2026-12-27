#!/usr/bin/python3

from setuptools import setup

setup( packages=[],
    name         = "nemo-desktop-double-click",
    version      = "6.8.2",
    description  = "Run a command when the desktop background is double-clicked",
    author       = "Linux Mint",
    author_email = "root@linuxmint.com",
    url          = "https://github.com/linuxmint/nemo-extensions",
    license      = "GPL3",

    data_files   = [
        ('/usr/share/nemo-python/extensions', ['nemo-desktop-double-click.py']),
        ('/usr/bin',                          ['nemo-desktop-double-click-prefs']),
        ('/usr/share/glib-2.0/schemas',       ['org.nemo.extensions.nemo-desktop-double-click.gschema.xml'])
    ]
)
