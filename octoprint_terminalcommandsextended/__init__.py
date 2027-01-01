# coding=utf-8
from __future__ import absolute_import

import octoprint.plugin
from octoprint.util.version import is_octoprint_compatible


class terminalcommandsextendedPlugin(octoprint.plugin.SettingsPlugin,
                                     octoprint.plugin.AssetPlugin,
                                     octoprint.plugin.TemplatePlugin):

    ##~~ SettingsPlugin mixin

    def get_settings_defaults(self):
        return {'commands': [], 'terminal_controls': [], 'move_filters': False}

    def get_settings_version(self):
        return 4

    def on_settings_migrate(self, target, current=None):
        if current is None or current < 1:
            # Loop through commands adding new fields
            commands_new = []
            self._logger.info(self._settings.get(['commands']))
            for command in self._settings.get(['commands']):
                command["confirmation"] = False
                command["input"] = []
                command["message"] = ""
                commands_new.append(command)
            self._settings.set(["commands"], commands_new)

        elif current == 1:
            commands_new = []
            for command in self._settings.get(['commands']):
                if not command.get("command", False):
                    command["command"] = ""
                commands_new.append(command)
            self._settings.set(["commands"], commands_new)

        elif current == 2:
            commands_new = []
            for command in self._settings.get(['commands']):
                if not command.get("enabled_while_printing", False):
                    command["enabled_while_printing"] = False
                commands_new.append(command)
            self._settings.set(["commands"], commands_new)

        elif current <= 3:
            commands_new = []
            for command in self._settings.get(['commands']):
                if not command.get("width", False):
                    command["width"] = 2
                if not command.get("offset", False):
                    command["offset"] = 0
                commands_new.append(command)
            self._settings.set(["commands"], commands_new)

    ##~~ AssetPlugin mixin

    def get_assets(self):
        css = ["css/fontawesome-iconpicker.css", "css/terminalcommandsextended.css", ]

        if not is_octoprint_compatible(">=1.5.0"):
            css += [
                "css/font-awesome.min.css",
                "css/font-awesome-v4-shims.min.css",
            ]

        return {'js': ["js/jquery-ui.min.js", "js/knockout-sortable.1.2.0.js", "js/fontawesome-iconpicker.js",
                       "js/ko.iconpicker.js", "js/terminalcommandsextended.js"],
                'css': css}

    ##~~ TemplatePlugin mixin

    def is_template_autoescaped(self):
        return True

    ##~~ Softwareupdate hook

    def get_update_information(self):
        return {'terminalcommandsextended': {'displayName': "Terminal Commands Extended",
                                             'displayVersion': self._plugin_version, 'type': "github_release",
                                             'user': "jneilliii", 'repo': "OctoPrint-TerminalCommandsExtended",
                                             'current': self._plugin_version, 'stable_branch': {'name': "Stable",
                                                                                                'branch': "master",
                                                                                                'commitish': [
                                                                                                    "master"]},
                                             'prerelease_branches': [
                                                 {'name': "Release Candidate", 'branch': "rc",
                                                  'commitish': ["rc", "master"]}
                                             ],
                                             'pip': "https://github.com/jneilliii/OctoPrint-TerminalCommandsExtended/archive/{target_version}.zip"}}


__plugin_name__ = "Terminal Commands Extended"
__plugin_pythoncompat__ = ">=2.7,<4"


def __plugin_load__():
    global __plugin_implementation__
    __plugin_implementation__ = terminalcommandsextendedPlugin()

    global __plugin_hooks__
    __plugin_hooks__ = {
        "octoprint.plugin.softwareupdate.check_config": __plugin_implementation__.get_update_information
    }
