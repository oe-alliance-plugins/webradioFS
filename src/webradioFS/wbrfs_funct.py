# PYTHON IMPORTS
from datetime import datetime, timedelta

try:
    from mutagen.easyid3 import EasyID3
    from mutagen.easymp4 import EasyMP4
    from mutagen.flac import FLAC
    from mutagen.id3 import ID3
    from mutagen.mp3 import MP3
    from mutagen.oggvorbis import OggVorbis

    mutagen = True
except ImportError:
    mutagen = None
    EasyID3 = EasyMP4 = FLAC = ID3 = MP3 = OggVorbis = None
from os import chmod, listdir, path, remove, stat
from os.path import exists
from skin import parseColor
from socket import setdefaulttimeout, timeout
from sqlite3 import dbapi2 as sqlite
from subprocess import run
from typing import Literal

try:
    from tarfile import open as open_tarfile
except ImportError:
    open_tarfile = None
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

# ENIGMA2 IMPORTS
from enigma import (
    eConsoleAppContainer,
    eWindowStyleManager,
    eWindowStyleSkinned,
    eListboxPythonConfigContent,
    eListboxPythonMultiContent,
    ePicLoad,
    ePoint,
    eSize,
    eTimer,
    eServiceReference,
    quitMainloop,
    RT_HALIGN_LEFT,
    RT_VALIGN_CENTER,
)
from Components.ActionMap import ActionMap
from Components.AVSwitch import AVSwitch
from Components.config import ConfigInteger, ConfigSelection, ConfigYesNo, NoSave
from Components.config import getConfigListEntry
from Components.ConfigList import ConfigListScreen
from Components.FileList import FileList
from Components.Label import Label
from Components.MenuList import MenuList
from Components.MultiContent import MultiContentEntryText
from Components.Pixmap import Pixmap
from Components.Sources.StaticText import StaticText
from Screens.ChoiceBox import ChoiceBox
from Screens.LocationBox import LocationBox
from Screens.MessageBox import MessageBox
from Screens.Screen import Screen
from Tools.Directories import copyfile, fileExists, pathExists, resolveFilename, SCOPE_PLUGINS

# PLUGIN IMPORTS
from . import _

set_file = "/etc/ConfFS/webradioFS_sets.db"
plugin_path = resolveFilename(SCOPE_PLUGINS, "Extensions/webradioFS")


class read_settings1:
    def reading(self, sets_liste=None):
        if not sets_liste:
            raise ValueError("No settings groups requested")
        else:
            if "prog" in sets_liste:
                self.sets_prog = {"version": 0, "wbrmeld": "", "hauptmenu": False, "DPKG": False, "exttmenu": True}
            if "grund" in sets_liste:
                self.sets_grund = {
                    "picsearch": "var1",
                    "favpath": "/etc/ConfFS/",
                    "exitfrage": False,
                    "stream_sort": 1,
                    "wbrbackuppath": "/media/hdd/",
                    "startstream1": 0,
                    "skin_ignore": False,
                    "zs": False,
                }
            if "opt" in sets_liste:
                self.sets_opt = {
                    "rec": False,
                    "views": False,
                    "expert": 0,
                    "scr": False,
                    "lcr": False,
                    "audiofiles": False,
                    "tasten": False,
                    "display": False,
                    "sispmctl": False,
                }
            if "rec" in sets_liste:
                self.sets_rec = {
                    "path": "/media/hdd/",
                    "split": True,
                    "new_dir": True,
                    "cover": True,
                    "anzeige": True,
                    "inclp_save": True,
                    "caching": 0,
                    "rec_caching_dir": "/media/hdd/",
                }
            if "audiofiles" in sets_liste:
                self.sets_audiofiles = {
                    "audiopath": "/media/hdd/",
                    "subdirs": True,
                    "autoplay": False,
                    "sort": True,
                    "save_random": True,
                    "audio_listpos": False,
                    "schleife": True,
                    "audio_listnums": "0,0,0,0",
                }
            if "exp" in sets_liste:
                self.sets_exp = {
                    "reconnect": 3,
                    "versions_info": "True",
                    "timeout": 10,
                    "conwait": 3,
                    "logopath": "/etc/ConfFS/streamlogos/",
                    "coversafepath": "/etc/ConfFS/cover/",
                    "FBts_liste": "0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24",
                    "al_vol_max": 50,
                    "ex_vol": 0,
                    "start_vol": 0,
                    "vol_auto_time": 8,
                    "picwords1": "",
                    "picwords2": "",
                    "picwords3": "",
                    "offtimer_time": 120,
                    "offtimer_art": 0,
                    "wbrfspvrpath": "/usr/share/enigma2/Picon/",
                    "min_bitrate": 0,
                    "debug": 0,
                    "stop_abschalt": False,
                }
            if "scr" in sets_liste:
                self.sets_scr = {
                    "screensaver_art": "wechsel",
                    "color": "005B00",
                    "bgcolor": "000000",
                    "bgcolor_random": 0,
                    "slideshow_bgcolor": "000000",
                    "Keyword": "Hund",
                    "slideshow_time": 10,
                    "slideshowpath": "/media/hdd/",
                    "slideshow_subdirs": True,
                    "slideshow_space": 0,
                    "timeout": 60,
                    "wbrvideorecurr": 30,
                    "wbrvideopath": "/media/hdd/",
                    "wbrvideofile": "/",
                    "textfix": False,
                    "colfromskin": True,
                }
            if "view" in sets_liste:
                self.sets_view = {
                    "logos": True,
                    "Listlogos": True,
                    "font_size": 22,
                    "only_foto": False,
                    "displayb": "0,1,2,30,250,4,Zeile2,,0,14,12,False",
                    "l4l": (
                        "True,1,True,3,True,0,30,20,1,True,0,0,20,1,True,0,60,20,1,"
                        "True,2,0,200,True,0,100,200,40,22,white"
                    ),
                }
            if "sispmctl" in sets_liste:
                self.sets_sispmctl = {
                    "start": "2,2,2,2",
                    "exit": "2,2,2,2",
                    "ssr1": "2,2,2,2",
                    "ssr2": "2,2,2,2",
                    "nvers1": "Switching Version 1",
                    "vers1": "2,2,2,2",
                    "nvers2": "Switching Version 2",
                    "vers2": "2,2,2,2",
                }
            all_sets = []
            connection = sqlite.connect(set_file)
            connection.text_factory = str
            cursor = connection.cursor()
            try:
                for setx in sets_liste:
                    if not setx:
                        continue
                    if f"sets_{setx:s}" not in vars(self):
                        raise ValueError(f"Unknown settings group: {setx}")
                    for key, var in vars(self)[f"sets_{setx:s}"].items():
                        cursor.execute(f'SELECT wert1 FROM settings WHERE nam1 = "{key}" AND group1 = "{setx}";')
                        row = cursor.fetchone()
                        if row is None:
                            uni = f"{setx!s}{key!s}"
                            cursor.execute(
                                "INSERT OR IGNORE INTO settings (group1,nam1,wert1,wert2) VALUES(?,?,?,?);",
                                (setx, key, str(var), uni),
                            )
                            connection.commit()
                        else:
                            if row[0] is not None and len(str(row[0])):
                                try:
                                    vars(self)[f"sets_{setx:s}"][key] = int(row[0])
                                except ValueError:
                                    if row[0].strip() in ("False", "false", "None", "none"):
                                        vars(self)[f"sets_{setx:s}"][key] = False
                                    elif row[0].strip() in ("True", "true"):
                                        vars(self)[f"sets_{setx:s}"][key] = True
                                    else:
                                        vars(self)[f"sets_{setx:s}"][key] = row[0].strip()
                    all_sets.append(vars(self)[f"sets_{setx:s}"])
            finally:
                cursor.close()
                connection.close()
            return all_sets


class read_einzeln:
    def reading(self, names=None):
        if not names:
            raise ValueError("No settings requested")
        else:
            return_liste = []
            connection = sqlite.connect(set_file)
            connection.text_factory = str
            cursor = connection.cursor()
            try:
                for einz in names:
                    cursor.execute(f'SELECT wert1 FROM settings WHERE group1 = "{einz[0]}" AND nam1 = "{einz[1]}";')
                    row = cursor.fetchone()
                    if row is None or row[0] is None or not len(str(row[0])):
                        return_liste.append(None)
                    else:
                        try:
                            return_liste.append(int(row[0]))
                        except ValueError:
                            if "expert" in einz:
                                if row[0].strip() in ("True", "true"):
                                    return_liste.append(1)
                                elif row[0].strip() in ("False", "false", "None", "none"):
                                    return_liste.append(0)
                                else:
                                    raise ValueError(f"Invalid expert setting: {row[0]!r}")
                            elif row[0].strip() in ("False", "false", "None", "none"):
                                return_liste.append(False)
                            elif row[0].strip() in ("True", "true"):
                                return_liste.append(True)
                            else:
                                return_liste.append(row[0].strip())
            finally:
                cursor.close()
                connection.close()
            return return_liste


# ////// planer


class read_plan:
    def reading(self, anfrage=None):
        if not anfrage:
            raise ValueError("No planner query requested")
        else:
            return_liste = []
            connection = sqlite.connect(set_file)
            connection.text_factory = str
            cursor = connection.cursor()
            cursor.execute('SELECT nam1,wert1,id FROM settings WHERE group1 = "plan" ;')
            for row in cursor:
                ut = row[0].split(":")
                ut1 = (int(ut[0]), int(ut[1]))
                sets = row[1].split(";")
                active = False
                if len(sets) > 1 and sets[1].strip() in ("True", "true"):
                    active = True
                art, repeat = "select", ""
                if len(sets) > 2 and sets[2].strip() != "None":
                    art = sets[2]
                    repeat = "daily"
                if len(sets) > 3 and sets[3].strip() != "None":
                    repeat = sets[3]
                datum = None
                if len(sets) > 4 and sets[4].strip() != "None":
                    datum = float(sets[4])
                weekdays = None
                if len(sets) > 5 and sets[5].strip() != "None":
                    weekdays1 = sets[5].split(",")
                    weekdays = []
                    for day in weekdays1:
                        d = False
                        if day == "True":
                            d = True
                        weekdays.append(d)
                term1 = {
                    "active": active,
                    "streamid": int(sets[0]),
                    "setid": row[2],
                    "time": ut1,
                    "art": art,
                    "repeat": repeat,
                    "datum": datum,
                    "weekdays": weekdays,
                }
                for i in range(6, 10):
                    arg = None
                    if len(sets) > i and str(sets[i]) != "None":
                        arg = sets[i]
                    strarg = f"arg{i!s}"
                    term1.update({strarg: arg})
                return_liste.append((None, row[0], active, term1))
            cursor.close()
            connection.close()
            return return_liste

    def deling(self, pl_id=None):
        if pl_id:
            connection = sqlite.connect(set_file)
            connection.text_factory = str
            cursor = connection.cursor()
            cursor.execute("DELETE FROM settings WHERE id = ?", (pl_id,))
            cursor.close()
            connection.commit()

    def writing(self, pl_id=None, nam=None, wert=None):
        if pl_id and nam and wert:
            connection = sqlite.connect(set_file)
            connection.text_factory = str
            cursor = connection.cursor()
            if str(pl_id) != "neu":
                wert2 = f"{nam!s}{pl_id!s}"
                cursor.execute(
                    "UPDATE OR IGNORE settings SET nam1=?,wert1=?,wert2=? WHERE id=?", (nam, wert, wert2, pl_id)
                )
            else:
                cursor.execute("SELECT max(id) from settings")
                max1 = cursor.fetchone()
                wert2 = f"{nam!s}{max1[0] + 1!s}"
                cursor.execute(
                    "INSERT OR IGNORE INTO settings (group1,nam1,wert1,wert2) Values (?,?,?,?)",
                    ("plan", nam, wert, wert2),
                )
            cursor.close()
            connection.commit()


# ////////// planer ende


fp = read_einzeln().reading((("grund", "favpath"), ("prog", "DPKG")))
if fp:
    DPKG = fp[1]
    if fp[0] and path.exists(fp[0]):
        myfav_path = fp[0]
    else:
        myfav_path = "/etc/ConfFS/"
    myfav_file = path.join(myfav_path, "webradioFS_favs.db")


class StreamPlayer:
    def __init__(self, session, args=0):
        self.is_playing = False
        self.session = session

    def __onStop(self):
        self.stop()

    def play(self, url, name=None):
        if self.is_playing:
            self.stop()
        try:
            serv = f"4097:0:0:0:0:0:0:0:0:0:{quote(url)}"
            esref = eServiceReference(serv)
            if name:  # Show the station name instead of the URL (e.g. in OpenWebif).
                esref.setName(name)
            self.session.nav.playService(esref)
            self.is_playing = True
        except Exception as e:
            with open("/tmp/webradioFS_debug.log", "a") as f:
                f.write(f"{e!s}\n")

    def stop(self, text=""):
        if self.is_playing:
            try:
                self.is_playing = False
                self.session.nav.stopService()
                self.exit()
            except TypeError:
                self.exit()

    def exit(self):
        self.stop()


class Streamlist:
    def streams(self, stream=None, typ=None, timeout1=10, etest=None):
        from .webradioFS import fontlist

        streamliste = []
        setdefaulttimeout(timeout1)
        typ_check = "mp3"
        status = 200  # noqa F841
        reason = ""  # noqa F841
        htyp = ""  # noqa F841
        t_url = None  # noqa F841
        conn = None  # noqa F841
        typ7 = None
        typ1 = typ
        if stream:
            read_timer = eTimer()
            try:
                # if 1==1:
                linex = None
                stream1 = stream
                request = Request(stream)
                request.add_header("User-Agent", "Mozilla/5.0 (X11; U; Linux i686; it-IT; rv:1.9.0.2")
                path = urlopen(request, None, 5)
                if fontlist[4]:
                    read_timer_conn = read_timer.timeout.connect(path.close)  # noqa F841
                else:
                    read_timer.callback.append(path.close)
                p1 = path.info().get("content-type")  # noqa F841
                p2 = path.geturl()
                if p2:
                    stream = p2
                # f7=open("/tmp/001","a")
                # p1.json()
                # out = path.info().json()
                out = dict(path.info())  # noqa F841
                # f7.write(str(out)+"\n")
                # f7.write(str(path.info())+"\n")
                # f7.close()
                i1 = {k.lower(): v for k, v in path.info().items()}
                if "content-type" in i1 and etest is None:
                    typ7 = i1["content-type"]
                    if "text" in typ7:
                        stream = stream1
                    elif typ7 == "audio/x-scpls":
                        typ_check = "pls"
                        typ = "pls"
                    elif typ7 == "audio/mpeg":
                        typ_check = "mp3"
                        typ = "mp3"
                    elif typ7 == "audio/x-ms-wma":
                        typ_check = "wma"  # noqa F841
                        typ = "wma"
                read_timer.startLongTimer(timeout1)
                linex2 = path.read(1000).decode("utf-8", "ignore")
                # f7.write(str(linex2)+"\n")
                # f7.write(str(typ)+"\n")
                if etest:
                    with open("/tmp/webradioFS_debug.log", "a") as f:
                        f.write(f"streamtest ==> {stream!s}\n")
                        f.write(f"{i1!s}\n")
                if len(linex2):
                    linex = linex2.splitlines()  # ('\n')
                    # linex=None
                if linex and (typ == "pls" or typ == "m3u" or stream.endswith("pls") or stream.endswith("m3u")):
                    for x in linex:
                        str2 = None
                        if len(x.strip()) > 1 and len(x.strip()) < 200:
                            if x.strip().startswith("http"):
                                str2 = x.strip()
                            else:
                                try:
                                    zeile = x.split("=")
                                    if len(zeile) > 1 and len(x.strip()) < 200:
                                        if zeile[1].strip().startswith("http"):
                                            str2 = zeile[1].strip()
                                except Exception:
                                    pass
                            if str2:
                                if ".antenne.de/" in str2:
                                    str2 = str2.replace("http:", "https:")
                                streamliste.append(str2)
                if not len(streamliste):
                    streamliste = [stream, stream]
                if len(streamliste) == 1:
                    streamliste = [streamliste[0], streamliste[0]]
                return (streamliste, typ1, stream)
            except HTTPError as err:
                return (None, f"st_l_a, {err!s}")
            except URLError as err:
                error = "Error: "
                if hasattr(err, "code"):
                    error = f"{error:s}{err!s}"
                if hasattr(err, "reason"):
                    error = f"{error:s}{err.reason!s}"
                return (None, f"st_l_b, {error:s}")
            except timeout:
                return (None, "st_l_c, timeout")
            except Exception as e:
                return (None, f"st_l_d, {e!s}")
            # f7.write(str(streamliste)+"\n")
            return (None, "unknown error")


class wbrfs_message(Screen):
    def __init__(self, session):
        from .webradioFS import fontlist

        self.Faktor = 1
        if fontlist[6] > 1600:
            self.Faktor = 1.5
        self.fonts = fontlist
        self.font_size = 22
        self.max_size = (int(70 * self.fonts[6] / 100), self.fonts[7])
        with open(f"{fontlist[5]:s}wbrfs_meld.xml") as tmpskin:
            self.skin = tmpskin.read()
        Screen.__init__(self, session)
        if fontlist[9]:
            self.skinName = "wbrfs_message_e"
        else:
            self.skinName = "wbrfs_message"
        self.shown = False
        self["text"] = Label()
        self["titel"] = Label()
        self["time"] = Label()
        self["bgr"] = Label()
        self.mListe = MenuList([], enableWrapAround=True, content=eListboxPythonMultiContent)
        self["list"] = self.mListe

    def start(
        self, text="unknown", titel="webradioFS", aktion=None, default=False, type1="INFO", timeout=0, sd=3, fonts1=None
    ):
        self.instance.setZPosition(4)
        self["text"].instance.resize(eSize(*self.max_size))
        self["titel"].setText(f" {titel:s}")
        self["time"].setText(" 00 ")
        if timeout > 0:
            self["time"].setText(str(timeout))
        titelSize = self["titel"].getSize()
        titelSize = eSize(*titelSize)
        timeSize = self["time"].getSize()
        timeSize = eSize(*timeSize)
        self["time"].setText("")
        self["titel"].instance.resize(eSize(titelSize.width() + 150, 50))
        self.back_color = parseColor("#000000")
        if type1 == "INFO":
            self.back_color = parseColor("#006400")
        elif type1 == "ERROR":
            self.back_color = parseColor("#8B0000")
        elif type1 == "??":
            self.back_color = parseColor("#8B6508")
        text = f"{text:s}\n."
        self["text"].setText(text)
        textSize = self["text"].getSize()
        textSize = (textSize[0] + 70 + int(20 * self.Faktor), textSize[1] + int(20 * self.Faktor))
        textSize2 = eSize(*textSize)
        self["text"].setText(text[:-1])
        self.aktion = aktion
        self.default = default
        breit = textSize2.width() + int(20 * self.Faktor)
        high = textSize2.height() + 80
        if breit < (titelSize.width() + int(100 * self.Faktor) + timeSize.width()):
            breit = titelSize.width() + int(120 * self.Faktor) + timeSize.width() + int(20 * self.Faktor)
        self.liste = [(_("No"), None, False, type1)]
        if type1 == "??":
            self.liste = [(_("Yes"), aktion, True, type1), (_("No"), aktion, False, type1)]
        elif aktion:
            self.liste = [(_("Yes"), aktion, True, type1)]
        num = 0
        i_res = []
        for x in self.liste:
            m_res = [x]
            if x and len(x):
                txt = f"    {x[0]!s}"
                m_res.append(
                    MultiContentEntryText(
                        pos=(0, 0),
                        size=(breit, self.fonts[2] + 10),
                        font=0,
                        text="",
                        color=0xFFFFFF,
                        backcolor=0x8B6508,
                        color_sel=0x000000,
                        backcolor_sel=0x000000,
                    )
                )
                if txt:
                    m_res.append(
                        MultiContentEntryText(
                            pos=(10, 5),
                            size=(breit - 60, self.fonts[2]),
                            font=0,
                            text=txt,
                            color=0xFFFFFF,
                            backcolor=0x8B6508,
                            color_sel=0x000000,
                            backcolor_sel=0xFFFFFF,
                            flags=RT_HALIGN_LEFT | RT_VALIGN_CENTER,
                        )
                    )  # ,color=0x000000,backcolor=0x00008B,color_sel=0xf47d19,backcolor_sel = 0x000000
                i_res.append(m_res)
        if len(i_res):
            self.mListe.setList(i_res)
        if type1 == "??":
            self["list"].instance.setBackgroundColor(parseColor("#000000"))
            self["list"].instance.setItemHeight(int(self.font_size * self.Faktor) + 5)
            self["list"].resize(eSize(breit - 40, (self.fonts[2] + 10) * len(self.liste)))
            self.mListe.l.setItemHeight(self.fonts[2] + 10)
            if not self.fonts[4]:
                self.mListe.l.setFont(0, self.fonts[3])
            if default is not True:
                num = 1
            vo = high + 20
            self["list"].instance.move(ePoint(20, vo))
            self["list"].show()
            high = vo + 10 + int(80 * self.Faktor)
        else:
            self["list"].hide()
        self["text"].instance.resize(textSize2)
        self.instance.resize(eSize(*(breit, high)))
        self.instance.move(ePoint((self.fonts[6] - breit) / 2, (self.fonts[7] - high) / 2))
        self.instance.setTitle(titel)
        self["time"].instance.move(ePoint(breit - timeSize.width() - int(40 * self.Faktor), 10))
        self["bgr"].instance.resize(eSize(breit, high))
        self["bgr"].instance.setBackgroundColor(self.back_color)
        self["list"].moveToIndex(num)
        self.show()

    def set_c_count(self, c_time=None):
        if c_time:
            try:
                self["time"].setText(c_time)
            except Exception:
                pass

    def stop(self):
        self.hide()
        try:
            return self["list"].getCurrent()[0]
        except Exception:
            return None

    def move(self, index=None):
        try:
            if index:
                if index == "vor":
                    index = self["list"].instance.getCurrentIndex() + 1
                    if index > len(self.liste) - 1:
                        index = 0
                elif index == "back":
                    index = self["list"].instance.getCurrentIndex() - 1
                    if index < 0:
                        index = len(self.liste) - 1
                self["list"].instance.moveSelectionTo(index)
        except Exception:
            pass


class write_settings:
    def __init__(self, li3=None):
        if li3:
            connection = sqlite.connect(set_file)
            connection.text_factory = str
            cursor = connection.cursor()
            for x in li3:
                if len(x):
                    name, sets = x
                    if name and sets:
                        for key, var in sets.items():
                            cursor.execute(f'SELECT id FROM settings WHERE nam1 = "{key}" AND group1 = "{name}";')
                            row = cursor.fetchone()
                            if row is None:
                                wert2 = f"{name:s}{key:s}"
                                cursor.execute(
                                    "INSERT INTO settings (group1,nam1,wert1,wert2) VALUES(?,?,?,?);",
                                    (name, key, str(var), wert2),
                                )
                            else:
                                cursor.execute("UPDATE settings SET wert1 = ? WHERE id = ?;", (str(var), row[0]))
                            connection.commit()
            cursor.close()
            connection.close()


class BackupLocationBox(LocationBox):
    def __init__(self, session, text, filename, dir=None, minFree=None):
        inhibitDirs = ["/bin", "/boot", "/dev", "/lib", "/proc", "/sbin", "/sys", "/usr", "/var"]
        LocationBox.__init__(
            self,
            session,
            text=text,
            filename=filename,
            currDir=dir,
            bookmarks=None,
            inhibitDirs=inhibitDirs,
            minFree=minFree,
        )
        self.skinName = "LocationBox"


class filemenu:
    def __init__(self, session):
        self.session = session
        self.settigspath = None
        self.num = None
        self.file = None
        self.msg = None

    def start(self, num=None):
        from .webradioFS import right_site

        right_site.hide()
        if num:
            self.num = num
        if self.num == 1:
            self.cBackup
        elif self.num and 3 < self.num < 6:
            self.restore()
        elif self.num and 1 < self.num < 4:
            self.backup()

    def backup(self):
        self.session.openWithCallback(self.callBackup, BackupLocationBox, _("Please select the backup path..."), "")

    def callBackup(self, path_b):
        if self.num and path_b is not None:
            if pathExists(path_b):
                if self.num == 2:
                    self.settigspath = path.join(path_b, "wbrFS_Favs.tar.gz")
                elif self.num == 3:
                    self.settigspath = path.join(path_b, "ConfFS_backup.tar.gz")
                if self.settigspath and path.isfile(self.settigspath):
                    self.session.openWithCallback(
                        self.callOverwriteBackup,
                        MessageBox,
                        _("Overwrite existing Backup?"),
                        type=MessageBox.TYPE_YESNO,
                    )
                else:
                    self.callOverwriteBackup(True)
            else:
                self.err(_("Backup failed"))
        else:
            self.err(_("Backup failed"))

    def callOverwriteBackup(self, res):
        if res:
            self.cBackup()

    def cBackup(self, num=None):
        if num:
            self.num = num
        if self.num == 1:
            self.settigspath = "/etc/wbrFS_oldfav.tar.gz"
        if self.num and self.settigspath:
            mpath = "/etc/ConfFS/"
            if pathExists(mpath) is True:
                files = []
                if self.num == 2:
                    files.append(myfav_file)
                    files.append(set_file)
                else:
                    for file1 in listdir(mpath):
                        files.append(f"/etc/ConfFS/{file1:s}")
                comp = self.getCompressionMode(self.settigspath)
                tar_mode = self.getTarWriteMode(self.settigspath)
                if open_tarfile is not None:
                    try:
                        with open_tarfile(self.settigspath, tar_mode) as f:
                            for sourcefile in files:
                                if path.exists(sourcefile):
                                    f.add(sourcefile)
                        self.session.open(
                            MessageBox, _("Backup from settings successfully"), type=MessageBox.TYPE_INFO, timeout=15
                        )
                    except Exception as e:
                        self.session.open(
                            MessageBox, f"{_('Backup-Error:'):s}{e!s}", type=MessageBox.TYPE_ERROR, timeout=15
                        )
                else:
                    try:
                        run(
                            ["tar", f"cv{comp}f", self.settigspath] + files,
                            check=True,
                            capture_output=True,
                            text=True,
                        )
                        self.session.open(
                            MessageBox, _("Settings were restored successfully"), type=MessageBox.TYPE_INFO, timeout=15
                        )
                    except Exception as e:
                        self.session.open(
                            MessageBox, f"{_('Backup-Error:'):s}{e!s}", type=MessageBox.TYPE_ERROR, timeout=15
                        )

    def getCompressionMode(self, tarname):
        isGz = tarname.endswith((".tar.gz", ".tgz"))
        isBz2 = tarname.endswith((".tar.bz2", ".tbz2"))
        return "z" if isGz else "j" if isBz2 else ""

    def getTarWriteMode(self, tarname) -> Literal["w|gz", "w|bz2", "w"]:
        if tarname.endswith((".tar.gz", ".tgz")):
            return "w|gz"
        if tarname.endswith((".tar.bz2", ".tbz2")):
            return "w|bz2"
        return "w"

    def restore(self):
        self.tarfile = "wbrFS_Favs.tar.gz"
        if self.num == 5:
            self.tarfile = "ConfFS_backup.tar.gz"
        self.session.openWithCallback(self.callRestore, BackupLocationBox, _("Please select the restore path..."), "")

    def callRestore(self, path1):
        if self.tarfile and path1:
            self.settigspath = path.join(path1, self.tarfile)
            if self.tarfile == "ConfFS_backup.tar.gz" and not fileExists(self.settigspath):
                self.settigspath = path.join(path1, "ConfFS.tar.gz")
            if path.isfile(self.settigspath):
                self.session.openWithCallback(
                    self.callOverwriteSettings, MessageBox, _("Overwrite existing Files?"), type=MessageBox.TYPE_YESNO
                )
            else:
                self.err(_("File %s nonexistent."))
        else:
            self.err(_("restore failed"))

    def callOverwriteSettings(self, res=None):
        if res:
            archive_path = getattr(self, "settigspath", None)
            if not isinstance(archive_path, str):
                self.err(_("restore failed"))
                return
            comp = self.getCompressionMode(archive_path)
            if open_tarfile is not None:
                try:
                    with open_tarfile(archive_path, "r:*") as tarball:
                        for file_ in tarball:
                            if not file_.name.startswith("/"):
                                file_.name = f"/{file_.name:s}"
                            if not path.isdir:
                                remove(file_.name)
                            tarball.extract(file_)
                            try:
                                chmod(file_.name, file_.mode)
                            except OSError:
                                pass
                    self.session.open(
                        MessageBox,
                        f"{_('Settings were restored successfully'):s}\n{_('Please restart webradioFS'):s}",
                        type=MessageBox.TYPE_INFO,
                        timeout=15,
                    )
                except Exception as e:
                    self.session.open(
                        MessageBox, f"{_('Restore-Error:'):s}{e!s}", type=MessageBox.TYPE_ERROR, timeout=15
                    )
            else:
                try:
                    run(["tar", f"xv{comp}f", archive_path, "-C", "/"], check=True, capture_output=True, text=True)
                    self.session.open(
                        MessageBox,
                        f"{_('Settings were restored successfully'):s}\n{_('Please restart webradioFS'):s}",
                        type=MessageBox.TYPE_INFO,
                        timeout=15,
                    )
                except Exception as e:
                    self.session.open(
                        MessageBox, f"{_('Restore-Error:'):s}{e!s}", type=MessageBox.TYPE_ERROR, timeout=15
                    )
        self.session.openWithCallback(self.r_site, MessageBox, res, type=MessageBox.TYPE_ERROR, timeout=20)

    def err(self, message):
        self.session.openWithCallback(self.r_site, MessageBox, message, type=MessageBox.TYPE_ERROR, timeout=20)

    def r_site(self, res=None):
        from .webradioFS import right_site

        right_site.show()


class load_rf:
    def __init__(self, session):
        self.session = session
        self.arm = None
        self.ok = 1
        with open("/proc/cpuinfo") as cpuinfo:
            rd = cpuinfo.readlines()
        for line in rd:
            if line.startswith("model name") and "ARM" in line:
                self.arm = True

    def run(self):
        self.install = None
        from .webradioFS import fontlist

        self.container = eConsoleAppContainer()
        if fontlist[4]:
            self.dataAvail_conn = self.container.dataAvail.connect(self.read_data)
        else:
            self.container.dataAvail.append(self.read_data)
        self.container.execute("opkg install {}".format("streamripper"))

    def read_data(self, retval):
        if not fileExists("/usr/bin/streamripper"):
            if retval:
                with open("/var/webradioFS_debug.log", "a") as f:
                    f.write(f">> install record module\nfile not exist, system-message:\n{retval!s}\n")
            self.run2()
        else:
            if self.arm and path.getsize("/usr/bin/streamripper") > 100000:
                with open("/var/webradioFS_debug.log", "a") as f:
                    f.write(">> install record module\nfailed Version for ARM-Box\n")
                self.run2()
            else:
                self.f()

    def run2(self):
        if self.arm:
            self.s("/strf/strr_arm", "/usr/bin/streamripper")
        else:
            self.s("/strf/strr", "/usr/bin/streamripper")
        self.s("/strf/slv1", "/usr/lib/libvorbis.so.0.4.3")
        self.s("/strf/slv2", "/usr/lib/libvorbisenc.so.2.0.6")
        self.f()

    def s(self, url, file1):
        pass

    def f(self):
        from .webradioFS import right_site

        self.r_s = right_site
        self.r_s.hide()
        if fileExists("/usr/bin/streamripper") and stat("/usr/bin/streamripper").st_size:
            self.session.openWithCallback(
                self.f2,
                MessageBox,
                f"{_('Installation finished.'):s} {_('Restart must be performed'):s}",
                MessageBox.TYPE_YESNO,
                timeout=10,
            )
        else:
            message = _("Installation failed.")
            detail = _(", error-text in\n/var/webradioFS_debug.log")
            self.session.openWithCallback(
                self.f3, MessageBox, f"{message:s} {detail:s}", type=MessageBox.TYPE_INFO, timeout=15
            )

    def f2(self, result):
        self.r_s.show()
        if result:
            quitMainloop(3)

    def f3(self, result=None):
        self.r_s.show()


class wbrfs_filelist(Screen):
    skin = """
		<screen name="wbrfs_filelist" position="center,center" size="560,270" title="webradioFS-select screensaver video" >
			<ePixmap position="0,230" size="140,40" pixmap="skin_default/buttons/red.png" transparent="1" alphatest="on" />
			<ePixmap position="140,230" size="140,40" pixmap="skin_default/buttons/green.png" transparent="1" alphatest="on" />
			<widget name="key_red" position="0,230" zPosition="1" size="140,40"
				valign="center" halign="center" font="Regular;21" transparent="1"
				foregroundColor="white" shadowColor="black" shadowOffset="-1,-1" />
			<widget name="key_green" position="140,230" zPosition="1" size="140,40"
				valign="center" halign="center" font="Regular;21" transparent="1"
				foregroundColor="white" shadowColor="black" shadowOffset="-1,-1" />
			<widget name="filelist" position="5,5" zPosition="2" size="550,230" scrollbarMode="showOnDemand" />
		</screen>"""

    def __init__(self, session):
        Screen.__init__(self, session)
        self["actions"] = ActionMap(
            ["OkCancelActions", "ColorActions", "DirectionActions"],
            {"cancel": self.KeyExit, "red": self.KeyExit, "green": self.KeyOk, "ok": self.KeyOk},
            -1,
        )
        self["key_red"] = Label(_("Close"))
        self["key_green"] = Label(_("set selcted"))
        self.filelist = FileList("/", matchingPattern="(?i)^.*\\.(ts|mpg|mp4|avi|flv|mpeg|iso|mkv|vob|mov|mp2)")
        self["filelist"] = self.filelist

    def KeyOk(self):
        if self.filelist.canDescent():
            self.filelist.descent()
        else:
            self.close(f"{self.filelist.getCurrentDirectory():s}{self.filelist.getFilename():s}")

    def KeyExit(self):
        self.close(None)


class webradioFSdisplay13(Screen):
    def __init__(self, session, parent):
        from .webradioFS import fontlist

        skincontent = ""
        self.scroll_line = "Zeile2"
        self.zeit = None
        self.art = 0
        self.zeils = 1
        self.scroll_text = ""
        self.dp_text = ""
        self.picon = None
        self.picload = None
        reads = read_einzeln().reading((("view", "l4l"), ("view", "displayb"))) or []
        display_value = reads[1] if len(reads) > 1 and reads[1] is not None else "0,1,2,30,250,4,Zeile2,,0,14,12,False"
        sets = str(display_value).split(",")
        self.pic_set = []
        self.pic_what = 1
        if len(sets) < 29:
            if len(sets) % 6 > 0:
                sets = [0, 1, 1, 30, 250, 4, "Zeile2", "", 0, 14, 12, False]
        else:
            if len(sets) > 29:
                self.pic_what = int(sets[29])
            for x in sets[24:29]:
                self.pic_set.append(x)
        sets0 = []
        try:
            for x in sets[0:6]:
                sets0.append(int(x))
        except Exception:
            sets = [0, 1, 1, 30, 250, 4, "Zeile2", "", 0, 14, 12, False]
            sets0 = [0, 1, 1, 30, 250, 4]
        vo = 0
        while len(sets) < 24:
            vo = vo + 14
            sets.extend(("Zeile2", "", str(vo), "14", "12", "False"))
        sets_z = (sets[6:12], sets[12:18], sets[18:24])
        self.art = sets0[0]
        self.zeils = sets0[1]
        self.scroll_line_nr = sets0[2]
        self.scroll = sets0[3]
        self.picload = ePicLoad()
        if fontlist[4]:
            self.picload_conn = self.picload.PictureData.connect(self.paintIconPixmapCB)
        else:
            self.picload.PictureData.get().append(self.paintIconPixmapCB)
        z_list = ["Zeile1", "Zeile2", "Zeile3"]  # noqa F841
        if self.art == 0:
            self.label_list = []
            self.label_pos = []
            num = 1
            alt = ""
            for x in sets_z:
                if alt != x[0].strip():
                    alt = x[0].strip()
                    if len(x) and len(alt) and num < self.zeils + 1:
                        sl = x[0][-1:]  # noqa F841
                        if num == self.scroll_line_nr:
                            self.scroll_line = x[0]
                        if len(x[0].strip()) and (x[0].startswith("Zeile") or x[0].startswith("time")):
                            self.label_list.append((x[0].strip(), x[1].strip(), int(x[2].strip())))
                            self.label_pos.append(int(x[2].strip()))
                            wrap = 0
                            try:
                                if x[5] == "True":
                                    wrap = 1
                            except Exception:
                                pass
                            if wrap:
                                skincontent += (
                                    f'<widget source="{x[0]:s}" position="{sets0[5]!s},{x[2]!s}" '
                                    f'size="{sets0[4]!s},{x[3]!s}" render="Label" '
                                    f'font="Regular;{x[4]!s}" />'
                                )
                            else:
                                skincontent += (
                                    f'<widget source="{x[0]:s}" position="{sets0[5]!s},{x[2]!s}" '
                                    f'size="{sets0[4]!s},{x[3]!s}" render="Label" '
                                    f'font="Regular;{x[4]!s}" noWrap="1" />'
                                )
                            num += 1
            if self.pic_set and self.pic_set[0] == "True":
                skincontent += (
                    f'<widget name="picon" position="{self.pic_set[1]!s},{self.pic_set[2]!s}" '
                    f'size="{self.pic_set[3]!s},{self.pic_set[4]!s}" alphatest="blend" />'
                )
            self.skin = (
                f'<screen name="webradioFSdisplay13" position="0,0" size="{sets0[4]!s},800">{skincontent:s}</screen>'
            )
            self.zeils = len(self.label_list)
            self.label_pos.sort()
        else:
            self.label_pos = None
            if self.art == 3 and path.exists("/etc/ConfFS/wbrFS_display.xml"):
                skin_path = "/etc/ConfFS/wbrFS_display.xml"
            elif self.art == 4:
                skin_path = f"{plugin_path:s}/skin/wbrFS_display2.xml"
            else:
                skin_path = f"{plugin_path:s}/skin/wbrFS_display.xml"
            with open(skin_path) as tmpskin:
                self.skin = tmpskin.read()
            self.label2_list = [0, 1, 2]
            if self.art == 3:
                i = 0
                for x in sets_z:
                    if x[0].strip() == "":
                        self.label2_list[i] = 3
                    else:
                        self.label2_list[i] = int(x[0].strip().replace("Zeile", "")) - 1
                    i += 1
            self.scroll_line = f"Zeile{self.scroll_line_nr!s}"
        Screen.__init__(self, session, parent=parent)
        if self.art == 0:
            self.skinName = f"webradioFSdisplay_e{datetime.now().strftime('%Y%m%d'):s}"
        elif self.art == 3:
            self.skinName = f"webradioFSdisplay_b{datetime.now().strftime('%Y%m%d'):s}"
        else:
            self.skinName = "webradioFSdisplay13"
        self["picon"] = Pixmap()
        self["Zeile2"] = StaticText("webradioFS")
        self["Zeile1"] = StaticText("")
        self["Zeile3"] = StaticText("")
        self["Zeile0"] = StaticText("")
        self["time"] = StaticText("")
        self.pos = 0
        self.left = 0
        self.display_text = "webradioFS"
        self.opicon = None
        self.onShow.append(self.addWatcher)
        self.onHide.append(self.removeWatcher)
        self.display_text = "webradioFS"
        self.scrollTimer = None
        self.althash = None
        self.scrollTimer = eTimer()
        self.zeitTimer = eTimer()
        self.picon_show = False  # only after the skin test is it known whether a picon is present
        self.paras = None
        if fontlist[4]:
            self.scrollTimer_conn = self.scrollTimer.timeout.connect(self.scroll_Timeout)
            self.zeitTimer_conn = self.zeitTimer.timeout.connect(self.zeit_Timeout)
        else:
            self.scrollTimer.timeout.get().append(self.scroll_Timeout)
            self.zeitTimer.timeout.get().append(self.zeit_Timeout)

    def applySkin(self):
        self.picon_show = self["picon"].skinAttributes is not None
        self.paras = None
        self.picon = None
        self.althash = None
        if not self.picon_show:
            for index, (name, value) in enumerate(self.skinAttributes):
                if name == "ignoreWidgets":
                    if "picon" not in (item.strip() for item in value.split(",")):
                        self.skinAttributes[index] = (name, f"{value},picon")
                    break
            else:
                self.skinAttributes.append(("ignoreWidgets", "picon"))
        return Screen.applySkin(self)

    def deleteGUIScreen(self):
        self.picon_show = False
        Screen.deleteGUIScreen(self)
        self["picon"].skinAttributes = None

    def addWatcher(self):
        self.parent.onChangedEntry.append(self.selectionChanged)
        self.parent.selectionChanged()

    def removeWatcher(self):
        self.parent.onChangedEntry.remove(self.selectionChanged)

    def paintIconPixmapCB(self, picInfo=None):
        if self.picon_show and self.picload and self["picon"].instance is not None:
            ptr = self.picload.getData()
            if ptr is not None:
                self["picon"].instance.setPixmap(ptr)
                self["picon"].show()

    def updateIcon(self, file1=None):
        if self.picon_show and self.picload and self["picon"].instance is not None and fileExists(file1):
            if self.paras is None:
                self.paras = self["picon"].instance.size()
                sc = AVSwitch().getFramebufferScale()
                self.picload.setPara(
                    (
                        self["picon"].instance.size().width(),
                        self["picon"].instance.size().height(),
                        sc[0],
                        sc[1],
                        False,
                        1,
                        "#00000000",
                    )
                )
            self.picload.startDecode(file1)

    def selectionChanged(self, Zeile1="", Zeile2="webradioFS", Zeile3="", display_art="normal", picon=None):
        if self.art != 2:
            self.pos = 0
            if Zeile1 == _("webradioFS-Menu"):
                display_art = "liste"
            if self.picon_show:
                if display_art != "liste":
                    self["picon"].show()
                    if self.pic_what == 1:
                        if self.picload and self.picon != picon:
                            self.picon = picon
                            if picon:
                                if path.isfile(str(picon)):
                                    self.updateIcon(picon)
                            else:
                                self["picon"].hide()
                else:
                    self["picon"].hide()
            if self.scrollTimer and self.scrollTimer.isActive():
                self.scrollTimer.stop()
            if Zeile1 is not None:
                if int(self.art) == 0:
                    if display_art != "liste":
                        for x in self.label_list:
                            text2 = ""
                            if len(x[0]):
                                if x[0] == "time":
                                    self.zeit = (x[0], "", 0)
                                    if len(x[1]) and x[1] != "time":
                                        self.zeit = (x[0], vars()[x[1]], 0)
                                    text1 = "*x*"
                                else:
                                    text1 = vars()[x[0]]
                                if len(x[1]):
                                    if x[1] == "time":
                                        self.zeit = (x[0], text1, 1)
                                        text2 = "{}{}".format("   ", "*x*")
                                    else:
                                        text2 = "{}{}".format("   ", vars()[x[1]])
                                if self.scroll_line == x[0]:
                                    now = datetime.now().strftime("%H:%M")
                                    if not len(self.dp_text):
                                        self[x[0]].setText(
                                            f"{text1.replace('*x*', now):s}{text2.replace('*x*', now):s}"
                                        )
                                    self.scroll_text = f"{text1}{text2}"
                                else:
                                    now = datetime.now().strftime("%H:%M")
                                    self[x[0]].setText(f"{text1.replace('*x*', now):s}{text2.replace('*x*', now):s}")
                    else:
                        if self.zeils == 1 or self.zeils == 2:
                            self[self.label_list[0][0]].setText(Zeile2)
                            if self.zeils == 2:
                                self[self.label_list[1][0]].setText(Zeile3)
                        else:
                            if self.label_pos:
                                text_liste = (Zeile1, Zeile2, Zeile3)
                                for y in self.label_list:
                                    ind = self.label_pos.index(y[2])
                                    self[y[0]].setText(text_liste[ind])
                            else:
                                self[self.label_list[0][0]].setText(Zeile1)
                                self[self.label_list[1][0]].setText(Zeile2)
                                self[self.label_list[2][0]].setText(Zeile3)
                else:
                    sc_l = (Zeile1, Zeile2, Zeile3, "")
                    if display_art != "liste":
                        self["Zeile1"].setText(sc_l[self.label2_list[0]])
                        self["Zeile2"].setText(sc_l[self.label2_list[1]])
                        self["Zeile3"].setText(sc_l[self.label2_list[2]])
                    else:
                        self["Zeile3"].text = Zeile3
                        self["Zeile1"].text = Zeile1
                        self["Zeile2"].text = Zeile2
                    self.scroll_text = sc_l[self.label2_list[self.scroll_line_nr - 1]]
                try:
                    self.display_text = self.scroll_text
                    self.dp_text = self.scroll_text
                except Exception:
                    pass
                if self.zeitTimer and not self.zeitTimer.isActive():
                    self.zeit_Timeout()
                if display_art != "liste":
                    self[self.scroll_line].text = self.scroll_text
                    if self.scroll > 0:
                        if display_art != "liste":
                            if self.scroll_line_nr > 0 and len(self.dp_text):
                                self.scroll_size = 400
                                if self.scrollTimer and not self.scrollTimer.isActive():
                                    self.scroll_Timeout()
                    else:
                        self[self.scroll_line].text = self.scroll_text
                else:
                    self.zeit = None

    def zeit_Timeout(self):
        if self.zeit:
            time1 = datetime.now().strftime("%H:%M")
            t1 = ""
            if self.zeit[2] == 0:
                if len(self.zeit[1]):
                    t1 = "{}{}".format("   ", self.zeit[1])
                self[self.zeit[0]].setText(f"{time1:s}{t1:s}")
            else:
                if len(self.zeit[1]):
                    t1 = "{}{}".format(self.zeit[1], "   ")
                self[self.zeit[0]].setText(f"{t1:s}{time1:s}")
        if self.picload and self.picon_show and self.pic_what == 2:
            if fileExists("/tmp/.wbrfs_pic"):
                if self.opicon:
                    self.updateIcon("/tmp/.wbrfs_pic")
                    self.opicon = None
                else:
                    pichash = run(
                        ["md5sum", "/tmp/.wbrfs_pic"],
                        check=True,
                        capture_output=True,
                        text=True,
                    ).stdout
                    if pichash != self.althash:
                        self.althash = pichash
                        self.updateIcon("/tmp/.wbrfs_pic")
        if self.zeitTimer:
            self.zeitTimer.startLongTimer(1)

    def scroll_Timeout(self):
        self.left = self.left + 1
        if self.left > self.scroll_size or self.left < 1:
            self.left = self.scroll_size
        self[self.scroll_line].text = self.dp_text
        if self.scroll > 0:
            anz = 1
            if len(self.dp_text) and ord(self.dp_text[0]) > 127:
                anz = 2
            self.dp_text = self.dp_text[anz : len(self.dp_text)]
            if len(self.dp_text) < 20:
                self.dp_text = "{}{}{}".format(self.dp_text, "     ", self.display_text)
            if "*x*" in self.dp_text:
                self.dp_text = self.dp_text.replace("*x*", datetime.now().strftime("%H:%M"))
            if self.scrollTimer:
                self.scrollTimer.start(int(self.scroll) * 30)


class webradioFSsetDisplay(Screen, ConfigListScreen):
    def __init__(self, session, fonts=None):
        from .webradioFS import fontlist

        with open(f"{fontlist[5]:s}wbrFS_setup.xml") as tmpskin:
            self.skin = tmpskin.read()
        self.fonts = fontlist
        self.m_sets = {
            "art": 0,
            "zeilen": 1,
            "scroll_line": 2,
            "scroll_speed": 3,
            "len": 250,
            "hp": 4,
            "l1t": "Zeile2",
            "l1t2": "",
            "l1p": 0,
            "l1h": 14,
            "l1f": 12,
            "l1z": False,
            "l2t": "Zeile2",
            "l2t2": "",
            "l2p": 0,
            "l2h": 14,
            "l2f": 12,
            "l2z": False,
            "l3t": "Zeile2",
            "l3t2": "",
            "l3p": 0,
            "l3h": 14,
            "l3f": 12,
            "l3z": False,
            "pic_on": False,
            "pic_pos_l": 0,
            "pic_pos_h": 0,
            "pic_size_b": 0,
            "pic_size_h": 0,
            "what": 1,
        }
        reads = read_einzeln().reading((("view", "displayb"),)) or []
        display_value = reads[0] if reads and reads[0] is not None else "0,1,2,30,250,4,Zeile2,,0,14,12,False"
        sets = str(display_value).split(",")
        i = 0
        keys = (
            "art",
            "zeilen",
            "scroll_line",
            "scroll_speed",
            "len",
            "hp",
            "l1t",
            "l1t2",
            "l1p",
            "l1h",
            "l1f",
            "l1z",
            "l2t",
            "l2t2",
            "l2p",
            "l2h",
            "l2f",
            "l2z",
            "l3t",
            "l3t2",
            "l3p",
            "l3h",
            "l3f",
            "l3z",
            "pic_on",
            "pic_pos_l",
            "pic_pos_h",
            "pic_size_b",
            "pic_size_h",
            "what",
        )
        for x in sets:
            if x == "True":
                self.m_sets[keys[i]] = True
            elif x == "False":
                self.m_sets[keys[i]] = False
            else:
                self.m_sets[keys[i]] = x
            i += 1
        self.art = NoSave(
            ConfigSelection(
                default=int(self.m_sets["art"]),
                choices=[
                    (0, _("by settings")),
                    (1, _("by xml-file")),
                    (3, "/etc/ConfFS/wbrFS_display.xml"),
                    (4, _("single-line")),
                    (2, _("deactivated")),
                ],
            )
        )
        self.zeilen = NoSave(ConfigInteger(int(self.m_sets["zeilen"]), (1, 3)))
        self.scroll_line = NoSave(ConfigInteger(int(self.m_sets["scroll_line"]), (0, 3)))
        self.scroll_speed = NoSave(ConfigInteger(int(self.m_sets["scroll_speed"]), (0, 99)))
        self.len1 = NoSave(ConfigInteger(int(self.m_sets["len"]), (0, 999)))
        self.hp = NoSave(ConfigInteger(int(self.m_sets["hp"]), (0, 99)))
        self.pic_on = NoSave(ConfigYesNo(default=self.m_sets["pic_on"]))
        self.pic_what = NoSave(
            ConfigSelection(default=int(self.m_sets["what"]), choices=[(1, _("Show logo")), (2, _("Show pictures"))])
        )
        self.pic_pos_l = NoSave(ConfigInteger(int(self.m_sets["pic_pos_l"]), (0, 999)))
        self.pic_pos_o = NoSave(ConfigInteger(int(self.m_sets["pic_pos_h"]), (0, 999)))
        self.pic_size_b = NoSave(ConfigInteger(int(self.m_sets["pic_size_b"]), (0, 999)))
        self.pic_size_h = NoSave(ConfigInteger(int(self.m_sets["pic_size_h"]), (0, 999)))
        self.txt_choices2 = [
            ("Zeile1", _("Station-Name")),
            ("Zeile2", _("information transmitted")),
            ("Zeile3", _("Favorite name")),
            ("", ""),
        ]
        self.txt_choices1 = [
            ("Zeile1", _("Station-Name")),
            ("Zeile2", _("information transmitted")),
            ("Zeile3", _("Favorite name")),
            ("time", _("time")),
            ("", ""),
        ]
        self.choices_test = ("Zeile1", "Zeile2", "Zeile3")
        r11 = self.m_sets["l1t"]
        r12 = self.m_sets["l2t"]
        r13 = self.m_sets["l3t"]
        if int(self.m_sets["art"]) > 2:
            self.txt_choices = self.txt_choices2
            if r11 not in self.choices_test:
                r11 = ""
            if r12 not in self.choices_test:
                r12 = ""
            if r13 not in self.choices_test:
                r13 = ""
        else:
            self.txt_choices = self.txt_choices1
        self.l1t = NoSave(ConfigSelection(default=r11, choices=self.txt_choices))
        self.l1t2 = NoSave(ConfigSelection(default=self.m_sets["l1t2"], choices=self.txt_choices1))
        self.l1p = NoSave(ConfigInteger(int(self.m_sets["l1p"]), (0, 999)))
        self.l1h = NoSave(ConfigInteger(int(self.m_sets["l1h"]), (0, 999)))
        self.l1f = NoSave(ConfigInteger(int(self.m_sets["l1f"]), (0, 99)))
        self.l1z = NoSave(ConfigYesNo(default=self.m_sets["l1z"]))
        self.l2t = NoSave(ConfigSelection(default=r12, choices=self.txt_choices))
        self.l2t2 = NoSave(ConfigSelection(default=self.m_sets["l2t2"], choices=self.txt_choices1))
        self.l2p = NoSave(ConfigInteger(int(self.m_sets["l2p"]), (0, 999)))
        self.l2h = NoSave(ConfigInteger(int(self.m_sets["l2h"]), (0, 999)))
        self.l2f = NoSave(ConfigInteger(int(self.m_sets["l2f"]), (0, 99)))
        if str(self.m_sets["l2z"]) != "True" and str(self.m_sets["l2z"]) != "False":
            self.m_sets["l2z"] = False
        self.l2z = NoSave(ConfigYesNo(default=self.m_sets["l2z"]))
        self.l3t = NoSave(ConfigSelection(default=r13, choices=self.txt_choices))
        self.l3t2 = NoSave(ConfigSelection(default=self.m_sets["l3t2"], choices=self.txt_choices1))
        self.l3p = NoSave(ConfigInteger(int(self.m_sets["l3p"]), (0, 999)))
        self.l3h = NoSave(ConfigInteger(int(self.m_sets["l3h"]), (0, 999)))
        self.l3f = NoSave(ConfigInteger(int(self.m_sets["l3f"]), (0, 99)))
        self.l3z = NoSave(ConfigYesNo(default=self.m_sets["l3z"]))
        Screen.__init__(self, session)
        if fontlist[9]:
            self.skinName = "WebradioFSSetup_13_e"
        else:
            self.skin = self.skin.replace('backgroundColor="#000000"', "")
            self.skin = self.skin.replace('foregroundColor="#ffffff"', "")
            self.skinName = "WebradioFSSetup_13"
        self.onChangedEntry = []
        self["key_red"] = Label(_("Cancel"))
        self["key_green"] = Label(_("Save"))
        self["balken"] = Label("")
        self["key_yellow"] = Label("")
        self["key_blue"] = Label(_("Standards"))
        self["rec_txt"] = Label(_("Display Settings"))
        self["playtext"] = StaticText("")
        self["green_pic"] = Pixmap()
        self["actions"] = ActionMap(
            ["OkCancelActions", "ColorActions"],
            {
                "ok": self.saveConfig,
                "cancel": self.exit,
                "red": self.exit,
                "blue": self.standards,
                "green": self.saveConfig,
            },
            -1,
        )
        ConfigListScreen.__init__(self, [], on_change=self.reloadList)
        self.onLayoutFinish.append(self.layoutFinished)

    def layoutFinished(self):
        self.onLayoutFinish.remove(self.layoutFinished)
        if self.fonts[8] or self.fonts[9]:
            try:
                if not self.fonts[4]:
                    self["config"].instance.setFont(self.fonts[3])
                    self["config"].instance.setItemHeight(self.fonts[2])
                else:
                    parseFont = getattr(__import__("skin"), "parseFont")
                    stylemgr = eWindowStyleManager.getInstance()
                    skinned = eWindowStyleSkinned()
                    eListboxPythonConfigContent.setDescriptionFont(parseFont(self.fonts[3], ((1, 1), (1, 1))))
                    eListboxPythonConfigContent.setValueFont(parseFont(self.fonts[3], ((1, 1), (1, 1))))
                    eListboxPythonConfigContent.setItemHeight(self.fonts[2])
                    stylemgr.setStyle(0, skinned)
            except Exception:
                pass
        self.refresh()

    def refresh(self):
        if self.art.value == 3:
            if self.l1t.value not in self.choices_test:
                self.l1t.value = ""
            if self.l2t.value not in self.choices_test:
                self.l2t.value = ""
            if self.l3t.value not in self.choices_test:
                self.l3t.value = ""
            self.l1t = NoSave(ConfigSelection(default=self.l1t.value, choices=self.txt_choices2))
            self.l2t = NoSave(ConfigSelection(default=self.l2t.value, choices=self.txt_choices2))
            self.l3t = NoSave(ConfigSelection(default=self.l3t.value, choices=self.txt_choices2))
        else:
            self.l1t = NoSave(ConfigSelection(default=self.l1t.value, choices=self.txt_choices1))
            self.l2t = NoSave(ConfigSelection(default=self.l2t.value, choices=self.txt_choices1))
            self.l3t = NoSave(ConfigSelection(default=self.l3t.value, choices=self.txt_choices1))
        self.instance.setZPosition(2)
        timDisplConfigList = []
        timDisplConfigList.extend((getConfigListEntry(_("Type of setting:"), self.art),))
        timDisplConfigList.extend((getConfigListEntry(f"-- {_('No effect on displays white LCD4Linux!'):s} --"),))
        if self.art.value == 2:
            timDisplConfigList.extend((getConfigListEntry(_("Nothing is displayed in VFD(text) displays")),))
        else:
            if self.art.value == 0:
                timDisplConfigList.extend((getConfigListEntry(f"-- {_('Skin and xml file have no effect!'):s} --"),))
                timDisplConfigList.extend((getConfigListEntry(_("Number of lines:"), self.zeilen),))
            if self.art.value != 4:
                timDisplConfigList.extend((getConfigListEntry(f"{_('Scroll-line:'):s}(0-3)", self.scroll_line),))
            timDisplConfigList.extend((getConfigListEntry(f"{_('Scroll-Speed:'):s} (0-99)", self.scroll_speed),))
            if self.art.value == 3:
                timDisplConfigList.extend(
                    (
                        getConfigListEntry(f"{_('Line'):s} 1: "),
                        getConfigListEntry(_("Text"), self.l1t),
                        getConfigListEntry(f"{_('Line'):s} 2: "),
                        getConfigListEntry(_("Text"), self.l2t),
                        getConfigListEntry(f"{_('Line'):s} 3: "),
                        getConfigListEntry(_("Text"), self.l3t),
                    )
                )
            if self.art.value == 0:
                timDisplConfigList.extend(
                    (
                        getConfigListEntry(f"{_('Display-Len:'):s} (0-999)", self.len1),
                        getConfigListEntry(f"{_('Distance from the left:'):s}(0-99)", self.hp),
                        getConfigListEntry(_("Show logos/pics"), self.pic_on),
                        getConfigListEntry(""),
                    )
                )
                if self.pic_on.value is not False:
                    timDisplConfigList.extend(
                        (
                            getConfigListEntry(_("Logo/Picture Settings")),
                            getConfigListEntry(_("What show"), self.pic_what),
                            getConfigListEntry(_("Logo/Picture Pos. left"), self.pic_pos_l),
                            getConfigListEntry(_("Logo/Picture Pos. top"), self.pic_pos_o),
                            getConfigListEntry(_("Logo/Picture widht"), self.pic_size_b),
                            getConfigListEntry(_("Logo/Picture high"), self.pic_size_h),
                            getConfigListEntry(""),
                        )
                    )
                timDisplConfigList.extend(
                    (
                        getConfigListEntry(f"{_('Line'):s} 1: "),
                        getConfigListEntry(_("Text"), self.l1t),
                        getConfigListEntry(_("add more text"), self.l1t2),
                        getConfigListEntry(f"{_('Distance from the top'):s}(0-999)", self.l1p),
                        getConfigListEntry(f"{_('height'):s}(0-999)", self.l1h),
                        getConfigListEntry(f"{_('Font-Size'):s}(0-99)", self.l1f),
                        getConfigListEntry(_("line breaks"), self.l1z),
                    )
                )
                if self.zeilen.value > 1:
                    timDisplConfigList.extend(
                        (
                            getConfigListEntry(""),
                            getConfigListEntry(f"{_('Line'):s} 2: "),
                            getConfigListEntry(_("Text"), self.l2t),
                            getConfigListEntry(_("add more text"), self.l2t2),
                            getConfigListEntry(f"{_('Distance from the top'):s}(0-999)", self.l2p),
                            getConfigListEntry(f"{_('height'):s}(0-999)", self.l2h),
                            getConfigListEntry(f"{_('Font-Size'):s}(0-99)", self.l2f),
                            getConfigListEntry(_("line breaks"), self.l2z),
                        )
                    )
                if self.zeilen.value > 2:
                    timDisplConfigList.extend(
                        (
                            getConfigListEntry(""),
                            getConfigListEntry(f"{_('Line'):s} 3: "),
                            getConfigListEntry(_("Text"), self.l3t),
                            getConfigListEntry(_("add more text"), self.l3t2),
                            getConfigListEntry(f"{_('Distance from the top'):s}(0-999)", self.l3p),
                            getConfigListEntry(f"{_('height'):s}(0-999)", self.l3h),
                            getConfigListEntry(f"{_('Font-Size'):s}(0-99)", self.l3f),
                            getConfigListEntry(_("line breaks"), self.l3z),
                        )
                    )
            else:
                if self.art.value != 4:
                    timDisplConfigList.extend((getConfigListEntry(_("What show"), self.pic_what),))
                timDisplConfigList.extend((getConfigListEntry(_("make all other settings in the xml-file!")),))
        self["config"].setList(timDisplConfigList)

    def standards(self):
        standards_list = [(_("VFD-Display"), 1), (_("Grafik-Display"), 2), (_("Grafik-Display 480x320"), 3)]
        self.session.openWithCallback(self.sel_standards, ChoiceBox, _("Select Standards"), standards_list)

    def sel_standards(self, answer=None):
        if answer:
            self.save_list = None
            if answer[1] == 1:
                self.save_list = "0,1,2,30,250,4,Zeile2,,0,14,12,False"
            elif answer[1] == 2:
                self.save_list = (
                    "0,3,3,30,999,4,time,,0,44,42,False,Zeile1,,100,44,42,False,"
                    "Zeile2,,180,44,42,False,True,200,0,80,80,2"
                )
            elif answer[1] == 3:
                self.save_list = (
                    "0,3,3,30,480,10,time,,5,50,48,False,Zeile1,,60,50,44,False,"
                    "Zeile2,,110,50,42,False,True,20,180,440,120,2"
                )
            if self.save_list:
                self.session.openWithCallback(
                    self.sav_standards, MessageBox, _("Save Standard-Settings?"), type=MessageBox.TYPE_YESNO
                )

    def sav_standards(self, answer=None):
        if answer:
            self.saving(self.save_list)

    def reloadList(self):
        self.refresh()

    def saveConfig(self):
        set_list = (
            self.art,
            self.zeilen,
            self.scroll_line,
            self.scroll_speed,
            self.len1,
            self.hp,
            self.l1t,
            self.l1t2,
            self.l1p,
            self.l1h,
            self.l1f,
            self.l1z,
            self.l2t,
            self.l2t2,
            self.l2p,
            self.l2h,
            self.l2f,
            self.l2z,
            self.l3t,
            self.l3t2,
            self.l3p,
            self.l3h,
            self.l3f,
            self.l3z,
            self.pic_on,
            self.pic_pos_l,
            self.pic_pos_o,
            self.pic_size_b,
            self.pic_size_h,
            self.pic_what,
        )
        save_list = ""
        err = 0
        if self.art.value == 0:
            if len(self.l1t.value) + len(self.l2t.value) + len(self.l3t.value) < 1:
                err = 1
            elif self.zeilen.value == 3 and (
                len(self.l3t.value) < 1 or len(self.l2t.value) < 1 or len(self.l1t.value) < 1
            ):
                err = 1
            elif self.zeilen.value == 2 and (len(self.l2t.value) < 1 or len(self.l1t.value) < 1):
                err = 1
            elif len(self.l1t.value) == 1:
                err = 1
        if err == 1:
            self.session.open(MessageBox, _("Line without text can not be saved"), type=MessageBox.TYPE_ERROR)
        else:
            for x in set_list:
                if len(save_list):
                    save_list = f"{save_list:s},"
                save_list = f"{save_list:s}{x.value!s}"
        if len(save_list):
            self.saving(save_list)

    def saving(self, save_list):
        if self.art.value == 3:
            if not path.exists("/etc/ConfFS/wbrFS_display.xml"):
                ret = copyfile(f"{plugin_path:s}/skin/wbrFS_display.xml", "/etc/ConfFS/wbrFS_display.xml")  # noqa F841
        if len(save_list):
            connection = sqlite.connect(set_file)
            connection.text_factory = str
            cursor = connection.cursor()
            cursor.execute('SELECT id FROM settings WHERE nam1 = "{}" AND group1 = "{}";'.format("displayb", "view"))
            row = cursor.fetchone()
            if row is None:
                cursor.execute(
                    "INSERT INTO settings (group1,nam1,wert1) VALUES(?,?,?);", ("view", "displayb", save_list)
                )
            else:
                cursor.execute("UPDATE settings SET wert1 = ? WHERE id = ?;", (save_list, row[0]))
            connection.commit()
            cursor.close()
            connection.close()
            self.session.open(
                MessageBox, _("Close and restart webradioFS for activate settings"), type=MessageBox.TYPE_INFO
            )
            self.close()

    def exit(self):
        self.close()


class tag_read:
    def read_tags(self, au_path=None, mcover=None):
        mtags = None
        if au_path:
            maudio = None
            mtitle = "n/a"
            mgenre = "n/a"
            martist = "n/a"
            malbum = "n/a"
            mdate = "n/a"
            mlength = 0
            mpathname = au_path
            if mutagen:
                if mpathname.lower().endswith(".mp3"):
                    if not mcover and ID3 is not None:
                        try:
                            maudio = ID3(mpathname)
                            apicframes = maudio.getall("APIC")
                            if len(apicframes) >= 1:
                                mcover = apicframes[0].data
                        except Exception:
                            maudio = None
                    if MP3 is not None and EasyID3 is not None:
                        try:
                            maudio = MP3(mpathname, ID3=EasyID3)
                        except Exception:
                            maudio = None
                elif mpathname.lower().endswith(".flac") and FLAC is not None:
                    try:
                        maudio = FLAC(mpathname)
                    except Exception:
                        maudio = None
                elif (mpathname.lower().endswith(".m4a") or mpathname.lower().endswith(".mp4")) and EasyMP4 is not None:
                    try:
                        maudio = EasyMP4(mpathname)
                    except Exception:
                        maudio = None
                elif mpathname.lower().endswith(".ogg") and OggVorbis is not None:
                    try:
                        maudio = OggVorbis(mpathname)
                    except Exception:
                        maudio = None
                mfilename = path.splitext(path.basename(mpathname))[0]
                if maudio:
                    mtitle = self.getEncodedString(maudio.get("title", [mfilename])[0])
                    malbum = self.getEncodedString(maudio.get("album", ["n/a"])[0])
                    mgenre = self.getEncodedString(maudio.get("genre", ["n/a"])[0])
                    martist = self.getEncodedString(maudio.get("artist", ["n/a"])[0])
                    mdate = self.getEncodedString(maudio.get("date", ["n/a"])[0])
                    try:
                        mlen = int(maudio.info.length)
                        mlength = str(timedelta(seconds=mlen))
                        if mlen < 3600:
                            mlength = mlength[-5:]
                    except Exception:
                        mlength = 0
                mtags = (mcover, mtitle, martist, malbum, mgenre, mdate, mlength)
        return mtags

    def getEncodedString(self, value):
        if isinstance(value, bytes):
            try:
                return value.decode("utf-8")
            except UnicodeDecodeError:
                return value.decode("cp1252", "replace")
        return str(value)


class fav_import:
    def imp2(self, t=None, version=None, php_num=None, num=None):
        startsets = read_settings1().reading(("prog", ""))  # [0]
        sets_prog = startsets[0]  # noqa F841
        z = None
        from sqlite3 import dbapi2 as sqlite

        db_exists = False
        if path.exists(myfav_file) and path.getsize(myfav_file) > 5300:
            db_exists = True
        else:
            connection = sqlite.connect(myfav_file)
            connection.text_factory = str
            cursor = connection.cursor()
            if not db_exists:
                cursor.execute(
                    "CREATE TABLE IF NOT EXISTS streams "
                    "(stream_id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, "
                    "descrip TEXT, url TEXT, typ TEXT, genre2 TEXT, defekt INTEGER, bitrate INTEGER, "
                    "genre TEXT, volume INTEGER, uploader TEXT, rec INTEGER, zuv TEXT, picon INTEGER, "
                    "group1 INTEGER, sscr TEXT);"
                )
                cursor.execute(
                    "CREATE TABLE IF NOT EXISTS groups "
                    "(group_id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, group1 TEXT NOT NULL UNIQUE);"
                )
                cursor.execute('INSERT OR IGNORE INTO groups (group1) VALUES("Standard");')
                connection.commit()
            cursor.close()
            connection.close()
            return z


class fav_import3:
    def imp2(self, dats=None):
        z = None
        x = ""
        from sqlite3 import dbapi2 as sqlite

        db_exists = False
        connection = sqlite.connect(myfav_file)
        connection.text_factory = str
        cursor = connection.cursor()
        if path.exists(myfav_file) and path.getsize(myfav_file) > 5300:
            db_exists = True
        if not db_exists:
            cursor.execute(
                "CREATE TABLE IF NOT EXISTS streams "
                "(stream_id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, "
                "descrip TEXT, url TEXT, typ TEXT, genre2 TEXT, defekt INTEGER, bitrate INTEGER, "
                "genre TEXT, volume INTEGER, uploader TEXT, rec INTEGER, zuv TEXT, picon INTEGER, "
                "group1 INTEGER, sscr TEXT);"
            )
            cursor.execute(
                "CREATE TABLE IF NOT EXISTS groups "
                "(group_id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, group1 TEXT NOT NULL UNIQUE);"
            )
            cursor.execute('INSERT OR IGNORE INTO groups (group1) VALUES("Standard");')
            connection.commit()
        liste = []
        if dats:
            liste = dats
            if liste[0].startswith("error"):
                with open("/tmp/webradioFS_debug.log", "a") as f2:
                    f2.write(f"exception (01):\n{liste[0]:s}\n")
                liste = None
        elif exists("/tmp/webradioFS.imp"):
            with open("/tmp/webradioFS.imp") as import_file:
                liste = import_file.readlines()
        n = "import"
        if liste and len(liste):
            if liste[0].startswith("#group:"):
                grn = liste[0].split(":")
                n = grn[1].strip()
            gnum = None
            try:
                cursor.execute(f'INSERT INTO groups (group1) VALUES("{n}");')
                connection.commit()
            except Exception:
                pass
            cursor.execute("select * from groups;")
            for row in cursor:
                if str(row[1]) == n:
                    gnum = row[0]
            if gnum is not None and str(gnum) != "None":
                cursor.execute("DELETE FROM streams WHERE group1 = ?", (int(gnum),))
            try:
                for x in liste:
                    if not x.startswith("#"):
                        name1 = None
                        genre = ""
                        genre2 = ""
                        url1 = None
                        typ1 = None
                        descrip1 = " "
                        bitr = 0
                        new = x.replace("{", "").split("}")
                        if gnum and len(new) > 2:
                            if new[0] and new[1] and new[2]:
                                if len(str(new[0])):
                                    name1 = str(new[0]).strip().replace("\n", ",")
                                if len(str(new[1])):
                                    url1 = str(new[1]).strip()
                                if len(str(new[2])):
                                    typ1 = str(new[2]).strip().replace("\n", ",")
                                if len(new) > 3:
                                    if len(str(new[3])):
                                        descrip1 = str(new[3]).strip().replace("\n", ",")
                                    try:
                                        bitr = int(new[4])
                                    except Exception:
                                        pass
                                    if len(new) > 5 and str(new[5]).strip() != "-":
                                        genre = str(new[5]).strip().replace("\n", ",")
                                        if len(new) > 6 and str(new[6]).strip() != "-":
                                            genre2 = str(new[6]).strip().replace("\n", ",")
                        if (name1 and len(name1)) and (url1 and len(url1)) and (typ1 and len(typ1)):
                            cursor.execute(
                                "INSERT INTO streams "
                                "(name, descrip, url, typ, genre2, defekt,bitrate,genre,volume,"
                                "uploader,rec,zuv,picon,group1,sscr) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?);",
                                (name1, descrip1, url1, typ1, genre2, 0, bitr, genre, 0, "", 0, 0, 0, gnum, "default"),
                            )
                            z = 1
            except Exception as e:
                with open("/tmp/webradioFS_debug.log", "a") as f2:
                    f2.write(f"exception (01):\n{e!s}\n{x!s}\n")
        connection.commit()
        cursor.close()
        connection.close()
        if exists("/tmp/webradioFS.imp"):
            remove("/tmp/webradioFS.imp")
        return z
