# Retired tools: legacy Win32 GUI and output-capture helpers

Written 2026-11-08 (session 66, D-051, D-052) and expanded 2026-11-27 (session 67, D-053). Nothing here is current.

## Why they existed

On 2026-10-07, the first day of the toolchain (`8d764df`), Redux had to drive SCI Companion under Wine with no
command-line compiler and no way to read compiler output from outside the window. Twenty-one small Win32 helpers were
prototyped to probe windows, click list items, decompile scripts, invoke Compile All, and capture output into `dumps/`
through a hooked drawing call or the clipboard.

`tools/compile_any.c` (invoked by `tools/compile.py`), `tools/list_scripts.c`, and `tools/list_windows.c` kept the
patterns that worked: locating SCI Companion's window, reading `SysListView32` rows through `VirtualAllocEx`, and
verifying single-script builds by checking rewritten `.SCR`/`.HEP` files followed by a boot test (D-028, D-029). By
2026-11-27 the other 21 helpers were unused, broken, or directly hazardous (posting `ID_COMPILEALL` against D-028,
triggering mass decompilation, injecting `hook.dll` against D-051, or passing local stack pointers across processes).

## Compiler-output capture helpers (D-051, D-052)

| Helper | What it did | Last source |
| --- | --- | --- |
| `hook_dll.c` (`hook.dll`) | Injected into SCI Companion, it patched `DrawTextA` to log every string the output pane drew to `dumps/compiler_captured.txt` | `git show ee05c34:tools/hook_dll.c` |
| `inject_and_scroll.c` | Injected `hook.dll`, pressed Compile, then scrolled the output list so every line was redrawn and logged | `git show ee05c34:tools/inject_and_scroll.c` |
| `copy_output.c` | Selected every line of the output list, sent `Ctrl+C`, and saved the clipboard to `dumps/compile_output.txt` | `git show 8e18e27:tools/copy_output.c` |
| `get_compile_log.c` | The same through `WM_COMMAND` `ID_EDIT_COPY` and `WM_COPY`, printing the first 2,000 characters as well | `git show 8e18e27:tools/get_compile_log.c` |
| `get_errors.c` | Clicked the list to focus it, selected each line with `LB_SETSEL`, then copied through `Ctrl+C` and printed the output | `git show 8e18e27:tools/get_errors.c` |

`compile_any.c` and `compile_by_name.c` also injected `hook.dll` and scrolled the output list after each compile
until D-051 removed that code; their earlier versions are at `ee05c34`.

## Legacy Win32 GUI prototype helpers (D-053)

| Helper | What it did / why retired | Last source |
| --- | --- | --- |
| `compile_all.c` | Posted `ID_COMPILEALL` (`32844`) and polled popups (D-028 hazard) | `git show 81be895:tools/compile_all.c` |
| `test_compile.c` | Posted `ID_COMPILEALL` (`32844`) and polled the progress dialog (D-028 hazard) | `git show 81be895:tools/test_compile.c` |
| `auto_decompile.c` | Opened Manage Decompilation (`33179`), clicked Assign Filenames and Decompile, and sent `IDYES` (source-overwrite hazard) | `git show 81be895:tools/auto_decompile.c` |
| `compile_target.c` | Predecessor compile driver; still injected hardcoded `hook.dll` (missed in D-051) and selected all ListView items on miss | `git show 81be895:tools/compile_target.c` |
| `compile_by_name.c` | Required a hardcoded 29-item `SysListView32`; superseded by `compile_any.c` | `git show 81be895:tools/compile_by_name.c` |
| `compile_script.c` | Hardcoded item-0 compiler passing local `&rc` to `LVM_GETITEMRECT` across processes | `git show 81be895:tools/compile_script.c` |
| `double_click_script.c` | Double-clicked item 0 passing local `&rc` to `LVM_GETITEMRECT` across processes | `git show 81be895:tools/double_click_script.c` |
| `find_listviews.c` | Dumped 10 ListView items passing local `&item` to `LVM_GETITEMA` across processes | `git show 81be895:tools/find_listviews.c` |
| `open_first_script.c` | Selected item 0 passing local `&lvi` to `LVM_SETITEMSTATE` across processes | `git show 81be895:tools/open_first_script.c` |
| `show_scripts.c` | Dumped 20 script rows passing local `&item` across processes; superseded by `list_scripts.c` | `git show 81be895:tools/show_scripts.c` |
| `dump_output_pane.c` | Dumped child `ListBox` rows via unchecked `LB_GETTEXT` | `git show 81be895:tools/dump_output_pane.c` |
| `test_lb.c` | Probed `ListBox` `LB_GETTEXTLEN`/`LB_GETTEXT` without buffer bounds check | `git show 81be895:tools/test_lb.c` |
| `test_click_item.c` | Double-clicked a ListView item by raw numeric index | `git show 81be895:tools/test_click_item.c` |
| `trigger_compile.c` | Sent `ID_COMPILE` to the active window without verification or D-048 uppercasing; superseded by `compile.py` | `git show 81be895:tools/trigger_compile.c` |
| `click_ok.c` | Sent `IDOK` to the first `#32770` dialog of any Wine process | `git show 81be895:tools/click_ok.c` |
| `click_yes.c` | Sent `IDYES` to any window titled `"SCICompanion"` | `git show 81be895:tools/click_yes.c` |

## If the need returns

To read compile errors automatically again (D-051's review trigger), start from `get_errors.c`, the most thorough of
the clipboard routes, and point it at a folder that exists. The listbox can probably also be read directly with
`LB_GETTEXT` through remote memory, as `compile_any.c` reads the script list, which avoids the clipboard altogether;
none of the retired helpers implemented that safely.
