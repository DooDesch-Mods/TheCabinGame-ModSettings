"""
In-game check: the Mods card opens the Settings and Info windows without a crash on the installed game build.

    python mods/CabinModSettings/repository/tests/ingame_panel.py [--src ModSettings=<worktree>/repository]

The panel widgets are clones of the game's settings widgets. A game update that changes those widgets
makes the cooked clones crash on load, so this check loads them through the real menu card buttons.
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "Workspace/tools/cabin"))
from check import Run  # noqa: E402

CARD = "MenuCardModSettings_WBP_C"
SETTINGS = "BndEvt__MenuCardModSettings_WBP_Single_B_K2Node_ComponentBoundEvent_0_OnButtonPressedEvent__DelegateSignature"
INFO = "BndEvt__MenuCardModSettings_WBP_Host_B_K2Node_ComponentBoundEvent_2_OnButtonPressedEvent__DelegateSignature"
CANCEL = "BndEvt__CabinSettingsPanel_Cancel_B_K2Node_ComponentBoundEvent_12_OnButtonPressedEvent__DelegateSignature"


def crash_dumps(run):
    folder = run.g.slot.user / "Saved/Crashes"
    return sorted(p.name for p in folder.glob("*")) if folder.is_dir() else []


def press(run, function):
    return run.g.lua('local c=FindFirstOf("%s"); if not c or not c:IsValid() then return "no card" end; c["%s"](c); return "pressed"' % (CARD, function))


def panel_state(run):
    # Closed panels stay alive until garbage collection, so the open one is the panel in the viewport,
    # and its rows are the selector rows whose parent chain is live (closed rows lose their parent).
    return run.g.lua(
        'local open=false; for _,p in ipairs(FindAllOf("CabinSettingsPanel_C") or {}) do if p:IsValid() and p:IsInViewport() then open=true end end; '
        'local rows=0; for _,r in ipairs(FindAllOf("CabinSelectorRow_C") or {}) do '
        'if r:IsValid() and r:GetParent():IsValid() and r:GetParent():GetParent():IsValid() then rows=rows+1 end end; '
        'return {open=open, rows=rows}')


def window(run, label, function):
    mark = run.mark()
    run.check("%s: button pressed" % label, press(run, function) == "pressed")
    line = run.wait_line(mark, r"\[CabinModSettings\] info: settings panel attached", 15)
    run.check("%s: panel attached" % label, line is not None, (line or "no attach line")[-120:])
    state = panel_state(run)
    run.check("%s: panel in viewport" % label, state.get("open") is True, state)
    run.check("%s: game still answers" % label, run.g.lua("return 1") == 1)
    run.g.lua('for _,p in ipairs(FindAllOf("CabinSettingsPanel_C") or {}) do if p:IsValid() and p:IsInViewport() then p["%s"](p) end end; return 1' % CANCEL)
    run.check("%s: closed with Cancel" % label, panel_state(run).get("open") is not True)
    return state


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", action="append")
    parser.add_argument("--keep", action="store_true")
    args = parser.parse_args()
    run = Run.up(mods="all", go="menu", src=args.src)
    before = crash_dumps(run)
    run.begin("menu card")
    card = run.wait_line(0, r"\[CabinModSettings\] info: Mod Settings card attached", 60)
    run.check("Mods card attached", card is not None)
    state = window(run, "Settings", SETTINGS)
    run.check("Settings: one selector row per registered mod", state.get("rows", 0) >= 7, state)
    window(run, "Info", INFO)
    run.check("no new crash dump", crash_dumps(run) == before, [d for d in crash_dumps(run) if d not in before])
    run.check("no Lua errors", not run.g.errors(), run.g.errors()[:3])
    return run.finish(keep=args.keep)


if __name__ == "__main__":
    sys.exit(main())
