# PYTHON IMPORTS
from gettext import bindtextdomain, dgettext, gettext

# ENIGMA2 IMPORTS
from Components.Language import language
from Tools.Directories import resolveFilename, SCOPE_PLUGINS

PluginLanguageDomain = "webradioFS"
PluginLanguagePath = "Extensions/webradioFS/locale"


def localeInit():
    bindtextdomain(PluginLanguageDomain, resolveFilename(SCOPE_PLUGINS, PluginLanguagePath))


def _(txt):
    if dgettext(PluginLanguageDomain, txt):
        return dgettext(PluginLanguageDomain, txt)
    else:
        print(f"[{PluginLanguageDomain}] fallback to default translation for {txt}")
        return gettext(txt)


localeInit()
language.addCallback(localeInit)

__version__ = "26.12"
