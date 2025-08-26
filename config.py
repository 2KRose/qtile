# Copyright (c) 2010 Aldo Cortesi
# Copyright (c) 2010, 2014 dequis
# Copyright (c) 2012 Randall Ma
# Copyright (c) 2012-2014 Tycho Andersen
# Copyright (c) 2012 Craig Barnes
# Copyright (c) 2013 horsik
# Copyright (c) 2013 Tao Sauvage
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

from libqtile import bar, layout, qtile, widget
from libqtile.config import Click, Drag, Group, Key, Match, Screen
from libqtile.bar import Gap
from libqtile.lazy import lazy
from libqtile.utils import guess_terminal

mod = "mod4"
alt = "mod1"
gaps = 10
terminal = guess_terminal()

keys = [
    # A list of available commands that can be bound to keys can be found
    # at https://docs.qtile.org/en/latest/manual/config/lazy.html
    # Switch between windows
    Key([mod], "Left", lazy.layout.left(), desc="Move focus to left"),
    Key([mod], "Right", lazy.layout.right(), desc="Move focus to right"),
    Key([mod], "Down", lazy.layout.down(), desc="Move focus down"),
    Key([mod], "Up", lazy.layout.up(), desc="Move focus up"),
    Key([mod], "space", lazy.layout.next(), desc="Move window focus to other window"),
    # Move windows between left/right columns or move up/down in current stack.
    # Moving out of range in Columns layout will create new column.
    Key([mod, "shift"], "Left", lazy.layout.shuffle_left(), desc="Move window to the left"),
    Key([mod, "shift"], "Right", lazy.layout.shuffle_right(), desc="Move window to the right"),
    Key([mod, "shift"], "Down", lazy.layout.shuffle_down(), desc="Move window down"),
    Key([mod, "shift"], "Up", lazy.layout.shuffle_up(), desc="Move window up"),
    # Grow windows. If current window is on the edge of screen and direction
    # will be to screen edge - window would shrink.
    Key([mod, "control"], "Left", lazy.layout.grow_left(), desc="Grow window to the left"),
    Key([mod, "control"], "Right", lazy.layout.grow_right(), desc="Grow window to the right"),
    Key([mod, "control"], "Down", lazy.layout.grow_down(), desc="Grow window down"),
    Key([mod, "control"], "Up", lazy.layout.grow_up(), desc="Grow window up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"),
    # Toggle between split and unsplit sides of stack.
    # Split = all windows displayed
    # Unsplit = 1 window displayed, like Max layout, but still with
    # multiple stack panes
    Key(
        [mod, "shift"],
        "Return",
        lazy.layout.toggle_split(),
        desc="Toggle between split and unsplit sides of stack",
    ),
    Key([alt,"control"], "z", lazy.spawn("flameshot gui"), desc="print"),
    Key([alt,"control"], "p", lazy.spawn("spotify"), desc="musica"),
    Key([], "XF86AudioLowerVolume", lazy.spawn("/home/kk/.config/qtile/scripts/Volume --dec"), desc="Lower Volume by 5%"),
    Key([], "XF86AudioRaiseVolume", lazy.spawn("/home/kk/.config/qtile/scripts/Volume --inc"), desc="Raise Volume by 5%"),
    Key([], "XF86AudioMute", lazy.spawn("/home/kk/.config/qtile/scripts/Volume --toggle"), desc="Mute/Unmute Volume"),
    Key([], "XF86AudioPlay", lazy.spawn("playerctl play-pause -p spotify"), desc="Play/Pause player"),
    Key([], "XF86AudioNext", lazy.spawn("playerctl next -p spotify"), desc="Skip to next"),
    Key([], "XF86AudioPrev", lazy.spawn("playerctl previous -p spotify"), desc="Skip to previous"),
    Key([mod], "Return", lazy.spawn('alacritty'), desc="Launch terminal"),
    Key([mod], "q", lazy.spawn('pavucontrol'), desc="Explorer"),
    Key([mod], "p", lazy.spawn('/home/kk/.config/qtile/scripts/monitores.sh'), desc="Explorer"),
    Key([mod], "e", lazy.spawn('nemo'), desc="Explorer"),
    Key([mod], "w", lazy.spawn('/home/kk/.config/qtile/scripts/WallSelect'), desc="Wallpaper"),
    Key([mod], "b", lazy.spawn('/home/kk/.config/qtile/scripts/autohide'), desc="Polybar"),
    Key([mod], "c", lazy.spawn('/home/kk/.config/qtile/scripts/autohidec'), desc="Conky"),
    Key([alt], "Tab", lazy.spawn('/home/kk/.config/qtile/scripts/alttab'), desc="alttab"),
    Key([mod, "control"], "d", lazy.spawn('/home/kk/.config/bspwm/src/rofi-themes/style_1.rasi'), desc="Rofi"),
    Key([mod], "d", lazy.spawn('/home/kk/.config/rofi/launchers/type-4/launcher.sh'), desc="Rofi"),
    Key([mod, "control"], "1", lazy.spawn("/home/kk/.config/qtile/scripts/g1.sh", shell=True)),
    Key([mod, "control"], "2", lazy.spawn("/home/kk/.config/qtile/scripts/g2.sh", shell=True)),
    Key([mod, "control"], "3", lazy.spawn("/home/kk/.config/qtile/scripts/g3.sh", shell=True)),
    Key([mod, "control"], "4", lazy.spawn("/home/kk/.config/qtile/scripts/g4.sh", shell=True)),
    Key([mod, "control"], "5", lazy.spawn("/home/kk/.config/qtile/scripts/g5.sh", shell=True)),
    Key([mod, "control"], "6", lazy.spawn("/home/kk/.config/qtile/scripts/g6.sh", shell=True)),
    Key([mod, "control"], "7", lazy.spawn("/home/kk/.config/qtile/scripts/g7.sh", shell=True)),
    Key([mod, "control"], "8", lazy.spawn("/home/kk/.config/qtile/scripts/g8.sh", shell=True)),
    Key([mod, "control"], "9", lazy.spawn("/home/kk/.config/qtile/scripts/g9.sh", shell=True)),
    Key([mod, "control"], "0", lazy.spawn("/home/kk/.config/qtile/scripts/g0.sh", shell=True)),
    # Toggle between different layouts as defined below
    Key([mod], "Tab", lazy.next_layout(), desc="Toggle between layouts"),
    Key([alt], "F4", lazy.window.kill(), desc="Kill focused window"),
    Key(
        [mod],
        "f",
        lazy.window.toggle_fullscreen(),
        desc="Toggle fullscreen on the focused window",
    ),
    Key([mod], "t", lazy.window.toggle_floating(), desc="Toggle floating on the focused window"),
    Key([mod, "control"], "r", lazy.reload_config(), desc="Reload the config"),
    Key([mod, "control"], "q", lazy.shutdown(), desc="Shutdown Qtile"),
]

# Add key bindings to switch VTs in Wayland.
# We can't check qtile.core.name in default config as it is loaded before qtile is started
# We therefore defer the check until the key binding is run by using .when(func=...)
for vt in range(1, 8):
    keys.append(
        Key(
            ["control", "mod1"],
            f"f{vt}",
            lazy.core.change_vt(vt).when(func=lambda: qtile.core.name == "wayland"),
            desc=f"Switch to VT{vt}",
        )
    )


groups = [Group(i) for i in "12345678910"]

for i in groups:
    keys.extend(
        [
            # mod + group number = switch to group
            Key(
                [mod],
                i.name,
                lazy.group[i.name].toscreen(),
                desc="Switch to group {}".format(i.name),
            ),
            # mod + shift + group number = switch to & move focused window to group
            Key(
                [mod, "shift"],
                i.name,
                lazy.window.togroup(i.name, switch_group=False),
                desc="Switch to & move focused window to group {}".format(i.name),
            ),
            # Or, use below if you prefer not to switch to that group.
            # # mod + shift + group number = move focused window to group
            # Key([mod, "shift"], i.name, lazy.window.togroup(i.name),
            #     desc="move focused window to group {}".format(i.name)),
        ]
    )

layouts = [
    #layout.MonadTall(),
    layout.Columns(border_focus=["#F5FFFA"],  border_normal=["#363636"], border_width=3, margin=gaps),
    layout.Max(),
    # Try more layouts by unleashing below layouts.
    #layout.Stack(num_stacks=4),
    # layout.Bsp(),
    # layout.Matrix(),
    # layout.MonadWide(),
    # layout.RatioTile(),
    #layout.Tile(),
    #layout.TreeTab(),
    # layout.VerticalTile(),
    #layout.Zoomy(),
]

widget_defaults = dict(
    font="sans",
    fontsize=12,
    padding=3,
)
extension_defaults = widget_defaults.copy()

screens = [
    Screen(top=None)
]


# Drag floating layouts.



mouse = [
    Drag([mod], "Button1", lazy.window.set_position_floating(), start=lazy.window.get_position()),
    Drag([mod], 'Button3', lazy.window.set_size_floating(), start=lazy.window.get_size()),
    #Drag([mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()),
    #Click([], "Button3", lazy.function('jgmenu --csv-file=/home/kk/.config/jgmenu/menu.csv --at-pointer')),
    #Click([], "Button3", lazy.spawn('xqp 0 $(xdo id -N Qtile -n root) && jgmenu --csv-file=/home/kk/.config/jgmenu/menu.csv --at-pointer')),

]

dgroups_key_binder = None
dgroups_app_rules = []  # type: list
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False
floating_layout = layout.Floating(
    float_rules=[
        # Run the utility of `xprop` to see the wm class and name of an X client.
        *layout.Floating.default_float_rules,
        Match(wm_class="pavucontrol"),  # gitk
        Match(wm_class="arandr"),  # gitk

    ]
)
auto_fullscreen = True
focus_on_window_activation = "smart"
reconfigure_screens = True

# If things like steam games want to auto-minimize themselves when losing
# focus, should we respect this or not?
auto_minimize = True

# When using the Wayland backend, this can be used to configure input devices.
wl_input_rules = None

# xcursor theme (string or None) and size (integer) for Wayland backend
wl_xcursor_theme = None
wl_xcursor_size = 24

# XXX: Gasp! We're lying here. In fact, nobody really uses or cares about this
# string besides java UI toolkits; you can see several discussions on the
# mailing lists, GitHub issues, and other WM documentation that suggest setting
# this string if your java app doesn't work correctly. We may as well just lie
# and say that we're a working one by default.
#
# We choose LG3D to maximize irony: it is a 3D non-reparenting WM written in
# java that happens to be on java's whitelist.
wmname = "LG3D"

from libqtile import hook
import os
import subprocess

@hook.subscribe.startup
def autostart():
    home = os.path.expanduser('~')
    subprocess.call([home + '/.config/qtile/autostart.sh'])
