import gettext
import sys

import gi
gi.require_version('Atk', '1.0')
gi.require_version('Gtk', '3.0')
from gi.repository import Atk, Gdk, Gio, GLib, GObject, Gtk, Nemo

gettext.bindtextdomain('nemo-extensions')
gettext.textdomain('nemo-extensions')
_ = gettext.gettext

BACKGROUND_CLASS_BY_DESKTOP_WINDOW = {
    'NemoDesktopWindow': Gtk.Layout,
    'NemoBlankDesktopWindow': Gtk.EventBox,
}


class DesktopDoubleClickExtension(GObject.GObject, Nemo.MenuProvider, Nemo.NameAndDescProvider):
    def __init__(self):
        super().__init__()
        self.icon_was_clicked = False
        if GLib.get_prgname() == 'nemo-desktop':
            self.settings = Gio.Settings(schema_id='org.nemo.extensions.nemo-desktop-double-click')
            GObject.add_emission_hook(Gtk.Widget, 'button-press-event', self.on_button_press)
            GObject.add_emission_hook(Gtk.Widget, 'button-release-event', self.on_button_release)

    def on_button_press(self, widget, event):
        if self.is_plain_double_click(event) and self.is_desktop_background(widget) and not self.icon_was_clicked:
            self.run_command()
        return True

    def on_button_release(self, widget, event):
        if self.is_desktop_background(widget):
            self.icon_was_clicked = self.has_selection(widget)
        return True

    def is_plain_double_click(self, event):
        return (event.type == Gdk.EventType._2BUTTON_PRESS
                and event.button.button == Gdk.BUTTON_PRIMARY
                and not event.button.state & Gtk.accelerator_get_default_mod_mask())

    def is_desktop_background(self, widget):
        background_class = BACKGROUND_CLASS_BY_DESKTOP_WINDOW.get(GObject.type_name(widget.get_toplevel()))
        return background_class is not None and isinstance(widget, background_class)

    def has_selection(self, widget):
        accessible = widget.get_accessible()
        return isinstance(accessible, Atk.Selection) and accessible.get_selection_count() > 0

    def run_command(self):
        command = self.settings.get_string('command')
        if not command:
            return
        try:
            GLib.spawn_command_line_async(command)
        except GLib.Error as error:
            print("nemo-desktop-double-click: could not run '%s': %s" % (command, error.message), file=sys.stderr)

    def get_name_and_desc(self):
        description = _("Run a command when the desktop background is double-clicked")
        return [f"nemo-desktop-double-click:::{description}:::nemo-desktop-double-click-prefs"]
