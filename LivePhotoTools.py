"""Live Photo Tools for Sublime Text: verify a still + movie pair."""
import sublime, sublime_plugin
try:
    from .pairing import check_pair
except ImportError:
    from pairing import check_pair
class CheckLivePhotoPairCommand(sublime_plugin.WindowCommand):
    def run(self):
        self.window.show_input_panel("Still image path (HEIC/JPG):", "", self._img, None, None)
    def _img(self, p):
        self.img = p.strip()
        self.window.show_input_panel("Movie path (MOV/MP4):", "", self._mov, None, None)
    def _mov(self, p):
        try:
            with open(self.img, "rb") as f: a = f.read()
            with open(p.strip(), "rb") as f: b = f.read()
        except OSError as e:
            sublime.error_message("Live Photo Tools: %s" % e); return
        r = check_pair(a, b)
        msg = "Paired: %s\nImage ID: %s\nMovie ID: %s" % (
            "YES" if r["paired"] else "NO", r["image_id"] or "not found", r["movie_id"] or "not found")
        sublime.set_clipboard(msg); sublime.message_dialog(msg + "\n\n(Copied to clipboard)")
