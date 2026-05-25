"""
A wrapper for settings module.

By `SettingsWrapper` and `ProjectSettings` two classes,
making the `settings.py` module abstracted to an object,
so that to make settings module achieve lazy loading.
"""
from fastspider import settings as fastspider_settings


class SettingsWrapper:
    def __init__(self, settings_module):
        settings_names = dir(settings_module)
        for name in settings_names:
            if name.isupper():
                setattr(self, name, getattr(settings_module, name))


class ProjectSettings:
    def __init__(self):
        self._wrapper = None

    def __getattr__(self, item):
        if (wrapper := self._wrapper) is None:
            self._setup()
            wrapper = self._wrapper
        if not hasattr(wrapper, item):
            raise AttributeError('The attribute of %s is not found in your project settings, '
                                 'did you forgot to set this attribute?' % item)
        return getattr(wrapper, item)

    def _setup(self):
        self._wrapper = SettingsWrapper(fastspider_settings)


settings = ProjectSettings()
