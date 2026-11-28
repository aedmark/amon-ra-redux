#include <windows.h>
#include <commctrl.h>
#include <stdio.h>
#include <string.h>

typedef struct {
    HANDLE hProc;
    void *remoteMem;
    char *remoteText;
} ListContext;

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

BOOL CALLBACK EnumChildWindowsProc(HWND hwnd, LPARAM lParam) {
    ListContext *ctx = (ListContext*)lParam;
    char className[256] = {0};
    GetClassNameA(hwnd, className, sizeof(className));
    if (strcmp(className, "SysListView32") == 0) {
        int count = (int)SendMessageA(hwnd, LVM_GETITEMCOUNT, 0, 0);
        printf("SysListView32 0x%p, count: %d\n", hwnd, count);
        static const char zeroByte = 0;
        for (int i = 0; i < count; i++) {
            LVITEMA item = {0};
            item.mask = LVIF_TEXT;
            item.iItem = i;
            item.pszText = ctx->remoteText;
            item.cchTextMax = 256;
            if (!WriteProcessMemory(ctx->hProc, ctx->remoteMem, &item, sizeof(LVITEMA), NULL) ||
                !WriteProcessMemory(ctx->hProc, ctx->remoteText, &zeroByte, 1, NULL)) {
                continue;
            }
            if (!SendMessageA(hwnd, LVM_GETITEMA, 0, (LPARAM)ctx->remoteMem)) {
                continue;
            }
            char buf[256] = {0};
            if (!ReadProcessMemory(ctx->hProc, ctx->remoteText, buf, sizeof(buf) - 1, NULL)) {
                continue;
            }
            printf("  [%d] %s\n", i, buf);
        }
    }
    return TRUE;
}

int main(int argc, char **argv) {
    (void)argc;
    (void)argv;
    HWND hwndMain = NULL;
    EnumWindows(EnumWindowsProc, (LPARAM)&hwndMain);
    if (!hwndMain) {
        printf("Main window not found.\n");
        return 1;
    }

    SendMessageA(hwndMain, WM_COMMAND, 33062, 0);
    Sleep(500);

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

    ListContext ctx = { hProc, remoteMem, (char*)remoteMem + sizeof(LVITEMA) };
    EnumChildWindows(hwndMain, EnumChildWindowsProc, (LPARAM)&ctx);

    VirtualFreeEx(hProc, remoteMem, 0, MEM_RELEASE);
    CloseHandle(hProc);
    return 0;
}
