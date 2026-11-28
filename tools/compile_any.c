#include <windows.h>
#include <commctrl.h>
#include <stdio.h>
#include <string.h>

static int has_sc_ext(const char *s) {
    size_t len = strlen(s);
    return len >= 3 && strcasecmp(s + len - 3, ".sc") == 0;
}

BOOL CALLBACK EnumWindowsProc(HWND hwnd, LPARAM lParam) {
    char cls[64] = {0};
    GetClassNameA(hwnd, cls, sizeof(cls));
    if (strcmp(cls, "#32770") == 0) {
        return TRUE;
    }
    char title[256] = {0};
    GetWindowTextA(hwnd, title, sizeof(title));
    if (strstr(title, "SCICompanion")) {
        HWND *pHwnd = (HWND*)lParam;
        *pHwnd = hwnd;
        return FALSE;
    }
    return TRUE;
}

HWND g_hwndList = NULL;
#define MAX_LIST_VIEWS 32
HWND g_hwndLists[MAX_LIST_VIEWS];
int g_hwndListCounts[MAX_LIST_VIEWS];
int g_listViewCount = 0;

BOOL CALLBACK EnumChildWindowsProc(HWND hwnd, LPARAM lParam) {
    (void)lParam;
    char className[256] = {0};
    GetClassNameA(hwnd, className, sizeof(className));
    if (strcmp(className, "SysListView32") == 0) {
        int count = (int)SendMessageA(hwnd, LVM_GETITEMCOUNT, 0, 0);
        // The resource explorer and script browser are both SysListView32
        // controls, and either one may be larger. Retain every candidate and
        // select the list that actually contains the requested source name.
        if (g_listViewCount < MAX_LIST_VIEWS) {
            g_hwndLists[g_listViewCount] = hwnd;
            g_hwndListCounts[g_listViewCount] = count;
            g_listViewCount++;
        }
    }
    return TRUE;
}

// Script editors are MDI children titled with the file name (or "<file> *" when dirty).
// Exact match is required for --is-open and --close; allowDirty is used only when
// verifying that double-clicking opened the requested script editor before compiling.
static HWND FindScriptWindow(HWND hwndMain, const char *target, int allowDirty) {
    HWND mdi = FindWindowExA(hwndMain, NULL, "MDIClient", NULL);
    if (!mdi) return NULL;
    size_t tlen = strlen(target);
    for (HWND child = GetWindow(mdi, GW_CHILD); child; child = GetWindow(child, GW_HWNDNEXT)) {
        char title[256] = {0};
        GetWindowTextA(child, title, sizeof(title));
        if (strcasecmp(title, target) == 0) return child;
        if (allowDirty && strncasecmp(title, target, tlen) == 0 &&
            (title[tlen] == '*' || (title[tlen] == ' ' && title[tlen + 1] == '*'))) {
            return child;
        }
    }
    return NULL;
}

int main(int argc, char **argv) {
    // --is-open <script>: exit 0 if its unmodified editor window is open, 2 if not.
    // --close <script>: close its unmodified editor window, if open.
    const char *mode = NULL;
    if (argc >= 2 && (strcmp(argv[1], "--is-open") == 0 || strcmp(argv[1], "--close") == 0)) {
        if (argc != 3) {
            printf("Usage: %s [--is-open|--close] <script_name> (e.g. rm500 or rm500.sc)\n", argv[0]);
            return 1;
        }
        mode = argv[1];
        argv++;
        argc--;
    }
    if (argc < 2) {
        printf("Usage: %s [--is-open|--close] <script_name> (e.g. rm500 or rm500.sc)\n", argv[0]);
        return 1;
    }

    char target[256] = {0};
    strncpy(target, argv[1], sizeof(target) - 5);
    target[sizeof(target) - 5] = 0;
    if (!has_sc_ext(target)) {
        strcat(target, ".sc");
    }

    char targetNoExt[256] = {0};
    strncpy(targetNoExt, target, sizeof(targetNoExt) - 1);
    targetNoExt[sizeof(targetNoExt) - 1] = 0;
    if (has_sc_ext(targetNoExt)) {
        targetNoExt[strlen(targetNoExt) - 3] = 0;
    }

    HWND hwndMain = NULL;
    EnumWindows(EnumWindowsProc, (LPARAM)&hwndMain);
    if (!hwndMain) {
        printf("Main window not found.\n");
        return 1;
    }

    if (mode) {
        HWND child = FindScriptWindow(hwndMain, target, 0);
        if (strcmp(mode, "--is-open") == 0) return child ? 0 : 2;
        if (child) {
            SendMessageA(child, WM_CLOSE, 0, 0);
            printf("Closed '%s'.\n", target);
        }
        return 0;
    }

    // Switch to scripts tab
    SendMessageA(hwndMain, WM_COMMAND, 33062, 0);
    Sleep(300);

    EnumChildWindows(hwndMain, EnumChildWindowsProc, 0);
    if (g_listViewCount == 0) {
        printf("No SysListView32 controls found.\n");
        return 1;
    }

    DWORD pid = 0;
    GetWindowThreadProcessId(hwndMain, &pid);
    if (!pid) {
        printf("Could not resolve SCICompanion process ID.\n");
        return 1;
    }
    HANDLE hProc = OpenProcess(PROCESS_VM_OPERATION | PROCESS_VM_READ | PROCESS_VM_WRITE, FALSE, pid);
    if (!hProc) {
        printf("OpenProcess failed.\n");
        return 1;
    }

    void *remoteMem = VirtualAllocEx(hProc, NULL, sizeof(LVITEMA) + 256, MEM_COMMIT, PAGE_READWRITE);
    if (!remoteMem) {
        printf("VirtualAllocEx failed.\n");
        CloseHandle(hProc);
        return 1;
    }
    char *remoteText = (char*)remoteMem + sizeof(LVITEMA);
    static const char zeroBuf[256] = {0};

    int targetIndex = -1;
    for (int listIndex = 0; listIndex < g_listViewCount && targetIndex == -1; listIndex++) {
        HWND candidate = g_hwndLists[listIndex];
        int count = g_hwndListCounts[listIndex];
        for (int i = 0; i < count; i++) {
            LVITEMA item = {0};
            item.mask = LVIF_TEXT;
            item.iItem = i;
            item.pszText = remoteText;
            item.cchTextMax = 256;

            if (!WriteProcessMemory(hProc, remoteMem, &item, sizeof(LVITEMA), NULL) ||
                !WriteProcessMemory(hProc, remoteText, zeroBuf, 1, NULL)) {
                continue;
            }
            if (!SendMessageA(candidate, LVM_GETITEMA, 0, (LPARAM)remoteMem)) {
                continue;
            }

            char buf[256] = {0};
            if (!ReadProcessMemory(hProc, remoteText, buf, sizeof(buf) - 1, NULL)) {
                continue;
            }

            if (strcasecmp(buf, target) == 0 || strcasecmp(buf, targetNoExt) == 0) {
                g_hwndList = candidate;
                printf("Found target '%s' at index %d ('%s') in list %d (%d rows)\n",
                       target, i, buf, listIndex, count);
                targetIndex = i;
                break;
            }
        }
    }

    if (targetIndex == -1) {
        printf("Target '%s' not found in %d list views.\n", target, g_listViewCount);
        VirtualFreeEx(hProc, remoteMem, 0, MEM_RELEASE);
        CloseHandle(hProc);
        return 1;
    }

    // Ensure item visible
    SendMessageA(g_hwndList, LVM_ENSUREVISIBLE, targetIndex, FALSE);
    Sleep(200);

    // Get item rect
    RECT rc = { LVIR_BOUNDS, 0, 0, 0 };
    BOOL gotRect = WriteProcessMemory(hProc, remoteMem, &rc, sizeof(RECT), NULL) &&
                   SendMessageA(g_hwndList, LVM_GETITEMRECT, targetIndex, (LPARAM)remoteMem) &&
                   ReadProcessMemory(hProc, remoteMem, &rc, sizeof(RECT), NULL);

    VirtualFreeEx(hProc, remoteMem, 0, MEM_RELEASE);

    if (!gotRect) {
        printf("LVM_GETITEMRECT failed for item %d.\n", targetIndex);
        CloseHandle(hProc);
        return 1;
    }

    int x = rc.left + 15;
    int y = rc.top + 8;
    LPARAM lp = MAKELPARAM(x, y);

    printf("Double clicking item %d at (%d, %d)...\n", targetIndex, x, y);
    SendMessageA(g_hwndList, WM_LBUTTONDOWN, MK_LBUTTON, lp);
    SendMessageA(g_hwndList, WM_LBUTTONUP, 0, lp);
    SendMessageA(g_hwndList, WM_LBUTTONDBLCLK, MK_LBUTTON, lp);
    SendMessageA(g_hwndList, WM_LBUTTONUP, 0, lp);

    HWND scriptWin = NULL;
    for (int wait = 0; wait < 25; wait++) {
        Sleep(100);
        scriptWin = FindScriptWindow(hwndMain, target, 1);
        if (scriptWin) break;
    }
    if (!scriptWin) {
        printf("Script editor window for '%s' did not open.\n", target);
        CloseHandle(hProc);
        return 1;
    }

    char title[256] = {0};
    GetWindowTextA(hwndMain, title, sizeof(title));
    printf("Window title after opening: '%s'\n", title);

    // Post ID_COMPILE (32838) asynchronously so modal popups do not block popup handling below.
    printf("Posting ID_COMPILE (32838)...\n");
    if (!PostMessageA(hwndMain, WM_COMMAND, 32838, 0)) {
        printf("PostMessageA(ID_COMPILE) failed.\n");
        CloseHandle(hProc);
        return 1;
    }
    Sleep(2000);

    // Check for popup dialog and dismiss if present
    HWND hwndPopup = GetLastActivePopup(hwndMain);
    if (hwndPopup && hwndPopup != hwndMain) {
        char popupTitle[256] = {0};
        GetWindowTextA(hwndPopup, popupTitle, sizeof(popupTitle));
        printf("Popup detected: 0x%p ('%s'). Dismissing...\n", hwndPopup, popupTitle);
        HWND btn = GetDlgItem(hwndPopup, IDOK);
        if (!btn) btn = GetDlgItem(hwndPopup, IDYES);
        if (btn) {
            SendMessageA(hwndPopup, WM_COMMAND, MAKEWPARAM(GetDlgCtrlID(btn), BN_CLICKED), (LPARAM)btn);
        } else {
            SendMessageA(hwndPopup, WM_COMMAND, IDOK, 0);
        }
        Sleep(500);
    }

    CloseHandle(hProc);
    printf("Compilation triggered for '%s'.\n", target);
    return 0;
}
