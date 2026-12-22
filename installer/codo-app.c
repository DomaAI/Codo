/* codo-app.exe: opens the Codo window on Windows like an app, without a console.
   codo.exe is a console program (the terminal agent needs one). Started from a shortcut it got a
   console window, and Windows Terminal ignores "Run: Minimized". This small GUI program starts
   "codo.exe okno" with CREATE_NO_WINDOW, so only the Codo window shows. */
#ifndef UNICODE
#define UNICODE
#endif
#include <windows.h>
#include <wchar.h>

static wchar_t exe[32768];
static wchar_t cmd[32800];

int WINAPI wWinMain(HINSTANCE inst, HINSTANCE prev, PWSTR args, int show) {
    (void)inst; (void)prev; (void)args; (void)show;
    DWORD n = GetModuleFileNameW(NULL, exe, 32768);
    if (n == 0 || n >= 32768) return 1;
    wchar_t *slash = wcsrchr(exe, L'\\');
    if (!slash) return 1;
    slash[1] = 0;
    if (wcslen(exe) + 12 >= 32768) return 1;
    wcscat(exe, L"codo.exe");
    _snwprintf(cmd, 32800, L"\"%ls\" okno", exe);
    cmd[32799] = 0;
    SetEnvironmentVariableW(L"CODO_OKNO", L"1");
    STARTUPINFOW si;
    PROCESS_INFORMATION pi;
    ZeroMemory(&si, sizeof si);
    si.cb = sizeof si;
    ZeroMemory(&pi, sizeof pi);
    if (!CreateProcessW(exe, cmd, NULL, NULL, FALSE, CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP,
                        NULL, NULL, &si, &pi)) {
        MessageBoxW(NULL, L"Codo could not start. Reinstall it from https://domaai.pl/codo",
                    L"Codo", MB_ICONERROR);
        return 1;
    }
    CloseHandle(pi.hThread);
    CloseHandle(pi.hProcess);
    return 0;
}
