# added by pyi-doctor: a multiprocessing child must not start a second copy of the app.
# As in Python's own spawn children, the app script runs as __mp_main__ (its functions are defined,
# the `if __name__ == "__main__":` part is skipped); when the script's top level has run, the child's
# work runs and the process exits.
import sys
if len(sys.argv) >= 2 and sys.argv[1] == "--multiprocessing-fork":
    import os
    import multiprocessing
    import multiprocessing.process
    import multiprocessing.spawn

    multiprocessing.process.ORIGINAL_DIR = None
    _pyi_doctor_script = 'main.py'
    _pyi_doctor_is_forking = multiprocessing.spawn.is_forking
    # freeze_support() called by the app while its script is still running (top level, before its
    # functions exist) does nothing; the child's work runs once the whole top level has run
    multiprocessing.spawn.is_forking = lambda argv: False

    def _pyi_doctor_profile(frame, event, arg):
        if (event != "return" or frame.f_back is not None or frame.f_code.co_name != "<module>"
                or os.path.basename(frame.f_code.co_filename) != _pyi_doctor_script):
            return
        sys.setprofile(None)
        multiprocessing.spawn.is_forking = _pyi_doctor_is_forking
        multiprocessing.freeze_support()  # runs the child's work and exits

    __name__ = "__mp_main__"
    __file__ = os.path.normpath(os.path.join(getattr(sys, "_MEIPASS", os.path.dirname(sys.executable)),
                                             _pyi_doctor_script))
    sys.setprofile(_pyi_doctor_profile)
elif "-c" in sys.argv[1:]:
    # multiprocessing helper processes (resource tracker, fork server): run only their code
    _pyi_doctor_i = sys.argv.index("-c")
    if _pyi_doctor_i + 1 < len(sys.argv) and sys.argv[_pyi_doctor_i + 1].startswith((
            "from multiprocessing.resource_tracker import main",
            "from multiprocessing.forkserver import main",
            "import sys; from multiprocessing.forkserver import main")):
        exec(sys.argv[_pyi_doctor_i + 1])
        sys.exit()
