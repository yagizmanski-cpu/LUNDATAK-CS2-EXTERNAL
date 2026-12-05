# language: Python 3.11+, file: lundatak_orange_v5_clean.py, target: Windows 10/11, x64
import colorsys
import ctypes
import ctypes.wintypes as wt
import hashlib
import json
import math
import os
import random
import re
import struct
import sys
import threading
import time
import tkinter as tk
from tkinter import colorchooser, messagebox, simpledialog
from typing import Dict, List, Optional, Tuple

user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
shell32 = ctypes.WinDLL("shell32", use_last_error=True)

try:
    user32.SetProcessDPIAware()
except Exception:
    pass

PROCESS_VM_READ = 0x0010
PROCESS_VM_WRITE = 0x0020
PROCESS_VM_OPERATION = 0x0008
PROCESS_QUERY_INFORMATION = 0x0400

TH32CS_SNAPPROCESS = 0x00000002
TH32CS_SNAPMODULE = 0x00000008
TH32CS_SNAPMODULE32 = 0x00000010

VK_INSERT = 0x2D
VK_SPACE = 0x20
INPUT_MOUSE = 0
INPUT_KEYBOARD = 1
MOUSEEVENTF_MOVE = 0x0001
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
KEYEVENTF_KEYUP = 0x0002

KEY_NAMES: Dict[int, str] = {
    0x01: "LMB",
    0x02: "RMB",
    0x04: "MMB",
    0x05: "MOUSE4",
    0x06: "MOUSE5",
    0x09: "TAB",
    0x10: "SHIFT",
    0x11: "CTRL",
    0x12: "ALT",
    0x14: "CAPS",
    0x20: "SPACE",
    0x45: "E",
    0x46: "F",
    0x51: "Q",
    0x56: "V",
    0x58: "X",
    0x5A: "Z",
    0xA0: "LSHIFT",
    0xA1: "RSHIFT",
    0xA2: "LCTRL",
    0xA3: "RCTRL",
    0xA4: "LALT",
    0xA5: "RALT",
}

GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x00080000
WS_EX_TRANSPARENT = 0x00000020
WS_EX_TOPMOST = 0x00000008
WS_EX_TOOLWINDOW = 0x00000080

WDA_NONE = 0x00000000
WDA_EXCLUDEFROMCAPTURE = 0x00000011

LWA_COLORKEY = 0x00000001
HWND_TOPMOST = -1
SWP_NOMOVE = 0x0002
SWP_NOSIZE = 0x0001
SWP_NOACTIVATE = 0x0010
SWP_FRAMECHANGED = 0x0020

TRANSPARENT_KEY = "#020304"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "lundatak_orange_cfg.json")
ACCOUNTS_FILE = os.path.join(BASE_DIR, "lundatak_accounts.json")

DEFAULT_LOCAL_CTRL_OFFS: List[int] = [0x2535598, 0x2536300]
DEFAULT_ENTITY_LIST_OFFS: List[int] = [0x27145B0, 0x27130E8]
DEFAULT_VIEW_MATRIX_OFFS: List[int] = [0x25643D0, 0x25639A0]
DEFAULT_LOCAL_PAWN_OFFS: List[int] = [0x255EAB8, 0x255E658]

OFF_HIGHEST_ENTITY_INDEX = 0x2120
CTRL_DESIRED_FOV = 0x794

ENT_CHUNK_ARRAY = 0x10
ENT_IDENTITY_STRIDE = 0x70
ENT_IDENTITY_ENTITY = 0x0
ENT_IDENTITY_HANDLE = 0x10
ENT_IDENTITY_DESIGNER_NAME = 0x20

CTRL_PAWN_IS_ALIVE = 0x934
CTRL_PLAYER_PAWN = 0x92C
CTRL_PLAYER_NAME = 0x6FC

ENT_HEALTH = 0x34C
ENT_TEAM_NUM = 0x3E7
ENT_GAME_SCENE_NODE = 0x330
ENT_FLAGS = 0x3EC

SCENE_ABS_ORIGIN = 0xC8
SCENE_DORMANT = 0x103

I18N: Dict[str, Dict[str, str]] = {
    "TR": {
        "Visual": "Görsel",
        "Aimbot": "Aimbot",
        "Misc": "Diğer",
        "ESP Box": "ESP Kutu",
        "3D Box": "3D Kutu",
        "Box Glow": "Kutu Parlama",
        "Skeleton ESP": "İskelet ESP",
        "Skeleton Glow": "İskelet Parlama",
        "Menu Glow": "Menü Parlama",
        "Distance Line": "Mesafe Çizgisi",
        "Health Bar": "Can Barı",
        "Player Name": "Oyuncu İsmi",
        "Distance": "Mesafe Yazısı",
        "Team Check": "Takım Kontrol",
        "FOV Changer": "FOV Değiştir",
        "Aimbot Enable": "Aimbot Açık",
        "Triggerbot": "Triggerbot",
        "Bunnyhop": "Bunnyhop",
        "Aim Target": "Aim Bölgesi",
        "Aim FOV": "Aim FOV",
        "Smooth": "Yumuşatma",
        "FPS Limiter": "FPS Sınırı",
        "OBS Bypass": "OBS Gizle",
        "Discord Bypass": "Discord Gizle",
        "Box Color": "Kutu Rengi",
        "Box Glow Col": "Kutu Glow",
        "Skel Color": "İskelet Rengi",
        "Skel Glow Col": "İskelet Glow",
        "Line Color": "Çizgi Rengi",
        "Aim Bind": "Aim Tuşu",
        "Trig Bind": "Trig Tuşu",
        "Press Key...": "Tuşa Bas...",
        "Reset Normal": "Normale Döndür",
        "Save Config": "Config Kaydet",
        "Load Config": "Config Yükle",
    },
    "EN": {
        "Visual": "Visual",
        "Aimbot": "Aimbot",
        "Misc": "Misc",
        "ESP Box": "ESP Box",
        "3D Box": "3D Box",
        "Box Glow": "Box Glow",
        "Skeleton ESP": "Skeleton ESP",
        "Skeleton Glow": "Skeleton Glow",
        "Menu Glow": "Menu Glow",
        "Distance Line": "Distance Line",
        "Health Bar": "Health Bar",
        "Player Name": "Player Name",
        "Distance": "Distance Text",
        "Team Check": "Team Check",
        "FOV Changer": "FOV Changer",
        "Aimbot Enable": "Aimbot Enable",
        "Triggerbot": "Triggerbot",
        "Bunnyhop": "Bunnyhop",
        "Aim Target": "Aim Target",
        "Aim FOV": "Aim FOV",
        "Smooth": "Smooth",
        "FPS Limiter": "FPS Limiter",
        "OBS Bypass": "OBS Bypass",
        "Discord Bypass": "Discord Bypass",
        "Box Color": "Box Color",
        "Box Glow Col": "Box Glow",
        "Skel Color": "Skel Color",
        "Skel Glow Col": "Skel Glow",
        "Line Color": "Line Color",
        "Aim Bind": "Aim Key",
        "Trig Bind": "Trig Key",
        "Press Key...": "Press Key...",
        "Reset Normal": "Reset Normal",
        "Save Config": "Save Config",
        "Load Config": "Load Config",
    },
}


class PROCESSENTRY32W(ctypes.Structure):
    _fields_ = [
        ("dwSize", wt.DWORD),
        ("cntUsage", wt.DWORD),
        ("th32ProcessID", wt.DWORD),
        ("th32DefaultHeapID", ctypes.POINTER(ctypes.c_ulong)),
        ("th32ModuleID", wt.DWORD),
        ("cntThreads", wt.DWORD),
        ("th32ParentProcessID", wt.DWORD),
        ("pcPriClassBase", wt.LONG),
        ("dwFlags", wt.DWORD),
        ("szExeFile", wt.WCHAR * 260),
    ]


class MODULEENTRY32W(ctypes.Structure):
    _fields_ = [
        ("dwSize", wt.DWORD),
        ("th32ModuleID", wt.DWORD),
        ("th32ProcessID", wt.DWORD),
        ("GlblcntUsage", wt.DWORD),
        ("ProccntUsage", wt.DWORD),
        ("modBaseAddr", ctypes.POINTER(ctypes.c_byte)),
        ("modBaseSize", wt.DWORD),
        ("hModule", wt.HMODULE),
        ("szModule", wt.WCHAR * 256),
        ("szExePath", wt.WCHAR * 260),
    ]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", wt.DWORD),
        ("dwFlags", wt.DWORD),
        ("time", wt.DWORD),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong)),
    ]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wt.WORD),
        ("wScan", wt.WORD),
        ("dwFlags", wt.DWORD),
        ("time", wt.DWORD),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong)),
    ]


class INPUT_UNION(ctypes.Union):
    _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("u", INPUT_UNION)]


shell32.IsUserAnAdmin.argtypes = []
shell32.IsUserAnAdmin.restype = wt.BOOL
shell32.ShellExecuteW.argtypes = [
    wt.HWND, wt.LPCWSTR, wt.LPCWSTR, wt.LPCWSTR, wt.LPCWSTR, ctypes.c_int
]
shell32.ShellExecuteW.restype = wt.HINSTANCE

user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short
user32.SendInput.argtypes = [wt.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.SendInput.restype = wt.UINT
user32.FindWindowW.argtypes = [wt.LPCWSTR, wt.LPCWSTR]
user32.FindWindowW.restype = wt.HWND
user32.GetClientRect.argtypes = [wt.HWND, ctypes.POINTER(wt.RECT)]
user32.GetClientRect.restype = wt.BOOL
user32.ClientToScreen.argtypes = [wt.HWND, ctypes.POINTER(wt.POINT)]
user32.ClientToScreen.restype = wt.BOOL
user32.SetWindowLongPtrW.argtypes = [wt.HWND, ctypes.c_int, ctypes.c_ssize_t]
user32.SetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.GetWindowLongPtrW.argtypes = [wt.HWND, ctypes.c_int]
user32.GetWindowLongPtrW.restype = ctypes.c_ssize_t
user32.SetLayeredWindowAttributes.argtypes = [wt.HWND, wt.COLORREF, wt.BYTE, wt.DWORD]
user32.SetLayeredWindowAttributes.restype = wt.BOOL
user32.SetWindowPos.argtypes = [
    wt.HWND, wt.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wt.UINT
]
user32.SetWindowPos.restype = wt.BOOL
user32.SetWindowDisplayAffinity.argtypes = [wt.HWND, wt.DWORD]
user32.SetWindowDisplayAffinity.restype = wt.BOOL

kernel32.CreateToolhelp32Snapshot.argtypes = [wt.DWORD, wt.DWORD]
kernel32.CreateToolhelp32Snapshot.restype = wt.HANDLE
kernel32.Process32FirstW.argtypes = [wt.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
kernel32.Process32FirstW.restype = wt.BOOL
kernel32.Process32NextW.argtypes = [wt.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
kernel32.Process32NextW.restype = wt.BOOL
kernel32.Module32FirstW.argtypes = [wt.HANDLE, ctypes.POINTER(MODULEENTRY32W)]
kernel32.Module32FirstW.restype = wt.BOOL
kernel32.Module32NextW.argtypes = [wt.HANDLE, ctypes.POINTER(MODULEENTRY32W)]
kernel32.Module32NextW.restype = wt.BOOL
kernel32.OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]
kernel32.OpenProcess.restype = wt.HANDLE
kernel32.ReadProcessMemory.argtypes = [
    wt.HANDLE, wt.LPCVOID, wt.LPVOID, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)
]
kernel32.ReadProcessMemory.restype = wt.BOOL
kernel32.WriteProcessMemory.argtypes = [
    wt.HANDLE, wt.LPVOID, wt.LPCVOID, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)
]
kernel32.WriteProcessMemory.restype = wt.BOOL
kernel32.CloseHandle.argtypes = [wt.HANDLE]
kernel32.CloseHandle.restype = wt.BOOL


def ensure_admin() -> None:
    try:
        if bool(shell32.IsUserAnAdmin()):
            return
        if getattr(sys, "frozen", False):
            exe = sys.executable
            params = " ".join(f'"{a}"' for a in sys.argv[1:])
        else:
            exe = sys.executable
            script = os.path.abspath(sys.argv[0])
            rest = " ".join(f'"{a}"' for a in sys.argv[1:])
            params = f'"{script}" {rest}'.strip()
        ret = shell32.ShellExecuteW(None, "runas", exe, params, None, 1)
        if ctypes.cast(ret, ctypes.c_void_p).value and ctypes.cast(ret, ctypes.c_void_p).value > 32:
            sys.exit(0)
    except SystemExit:
        raise
    except Exception:
        pass


def rgb_to_colorref(hex_color: str) -> int:
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return r | (g << 8) | (b << 16)


def normalize_hex(val: Optional[str], fallback: str) -> str:
    if not val:
        return fallback
    s = val.strip()
    if not s.startswith("#"):
        s = "#" + s
    if len(s) == 7 and all(c in "0123456789abcdefABCDEF" for c in s[1:]):
        return s.lower()
    return fallback


def hsv_hex(hue: float, s: float = 0.95, v: float = 1.0) -> str:
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0, s, v)
    return f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"


def vk_label(vk: int) -> str:
    if vk in KEY_NAMES:
        return KEY_NAMES[vk]
    if 0x30 <= vk <= 0x5A:
        return chr(vk)
    return f"VK_{vk:02X}"


def send_rel_mouse(dx: float, dy: float) -> None:
    ix = int(dx)
    iy = int(dy)
    if ix == 0 and iy == 0:
        return
    inp = INPUT()
    inp.type = INPUT_MOUSE
    inp.u.mi.dx = ix
    inp.u.mi.dy = iy
    inp.u.mi.mouseData = 0
    inp.u.mi.dwFlags = MOUSEEVENTF_MOVE
    inp.u.mi.time = 0
    inp.u.mi.dwExtraInfo = None
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def click_left_mouse() -> None:
    down = INPUT()
    down.type = INPUT_MOUSE
    down.u.mi.dwFlags = MOUSEEVENTF_LEFTDOWN

    up = INPUT()
    up.type = INPUT_MOUSE
    up.u.mi.dwFlags = MOUSEEVENTF_LEFTUP

    arr = (INPUT * 2)(down, up)
    user32.SendInput(2, arr, ctypes.sizeof(INPUT))


def tap_space_key() -> None:
    down = INPUT()
    down.type = INPUT_KEYBOARD
    down.u.ki.wVk = VK_SPACE
    down.u.ki.dwFlags = 0

    up = INPUT()
    up.type = INPUT_KEYBOARD
    up.u.ki.wVk = VK_SPACE
    up.u.ki.dwFlags = KEYEVENTF_KEYUP

    arr = (INPUT * 2)(down, up)
    user32.SendInput(2, arr, ctypes.sizeof(INPUT))


def detect_steam_profile() -> str:
    vdf_candidates = [
        r"C:\Program Files (x86)\Steam\config\loginusers.vdf",
        r"C:\Program Files\Steam\config\loginusers.vdf",
    ]
    for path in vdf_candidates:
        if not os.path.exists(path):
            continue
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            m = re.search(r'"PersonaName"\s+"([^"]+)"', content)
            if m and m.group(1).strip():
                return m.group(1).strip()
        except Exception:
            pass
    return "Steam: Bulunamadı"


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def load_accounts() -> Dict[str, str]:
    if not os.path.exists(ACCOUNTS_FILE):
        return {}
    try:
        with open(ACCOUNTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_accounts(acc: Dict[str, str]) -> None:
    with open(ACCOUNTS_FILE, "w", encoding="utf-8") as f:
        json.dump(acc, f, indent=2)


def prompt_account_login() -> Optional[str]:
    logged_user: List[Optional[str]] = [None]
    accounts = load_accounts()

    win = tk.Tk()
    win.title("LUNDATAK // Account")
    win.geometry("360x220")
    win.resizable(False, False)
    win.configure(bg="#180d06")

    tk.Label(
        win, text="LUNDATAK Account system", bg="#180d06", fg="#ff9e2c",
        font=("Consolas", 12, "bold")
    ).pack(pady=(14, 8))

    tk.Label(win, text="name:", bg="#180d06", fg="#fed7aa", font=("Consolas", 9, "bold")).pack()
    user_entry = tk.Entry(win, bg="#261409", fg="#ffffff", insertbackground="#ff7b00", font=("Consolas", 10))
    user_entry.pack(pady=(2, 8), padx=36, fill=tk.X)

    tk.Label(win, text="Password:", bg="#180d06", fg="#fed7aa", font=("Consolas", 9, "bold")).pack()
    pass_entry = tk.Entry(win, show="*", bg="#261409", fg="#ffffff", insertbackground="#ff7b00", font=("Consolas", 10))
    pass_entry.pack(pady=(2, 12), padx=36, fill=tk.X)

    def do_login() -> None:
        name = user_entry.get().strip()
        pwd = pass_entry.get()
        if not name or not pwd:
            messagebox.showwarning("wrong", "enter name and password.", parent=win)
            return
        h = hash_password(pwd)
        if accounts.get(name) == h:
            logged_user[0] = name
            win.destroy()
        else:
            messagebox.showerror("failed", "name or password wrong.", parent=win)

    def do_register() -> None:
        name = user_entry.get().strip()
        pwd = pass_entry.get()
        if not name or not pwd:
            messagebox.showwarning("wrong", "name password.", parent=win)
            return
        if name in accounts:
            messagebox.showwarning("this name already", "already loggined name,login'press.", parent=win)
            return
        accounts[name] = hash_password(pwd)
        try:
            save_accounts(accounts)
        except Exception as exc:
            messagebox.showerror("login wrong", str(exc), parent=win)
            return
        logged_user[0] = name
        win.destroy()

    btn_frame = tk.Frame(win, bg="#180d06")
    btn_frame.pack()

    tk.Button(
        btn_frame, text="login", command=do_login,
        bg="#ff7b00", fg="#120903", activebackground="#ff9e2c",
        font=("Consolas", 9, "bold"), width=12, relief=tk.FLAT
    ).pack(side=tk.LEFT, padx=6)

    tk.Button(
        btn_frame, text="create account", command=do_register,
        bg="#2a1609", fg="#ffedd5", activebackground="#3d200d",
        font=("Consolas", 9, "bold"), width=12, relief=tk.FLAT
    ).pack(side=tk.LEFT, padx=6)

    user_entry.focus_set()
    win.mainloop()
    return logged_user[0]


def find_pid(exe_name: str) -> Optional[int]:
    snap = kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0)
    if snap == wt.HANDLE(-1).value:
        return None
    try:
        entry = PROCESSENTRY32W()
        entry.dwSize = ctypes.sizeof(PROCESSENTRY32W)
        if not kernel32.Process32FirstW(snap, ctypes.byref(entry)):
            return None
        target = exe_name.lower()
        while True:
            if entry.szExeFile.lower() == target:
                return int(entry.th32ProcessID)
            if not kernel32.Process32NextW(snap, ctypes.byref(entry)):
                break
    finally:
        kernel32.CloseHandle(snap)
    return None


def get_module_base(pid: int, mod_name: str) -> Optional[int]:
    snap = kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPMODULE | TH32CS_SNAPMODULE32, pid)
    if snap == wt.HANDLE(-1).value:
        return None
    try:
        mod = MODULEENTRY32W()
        mod.dwSize = ctypes.sizeof(MODULEENTRY32W)
        if not kernel32.Module32FirstW(snap, ctypes.byref(mod)):
            return None
        target = mod_name.lower()
        while True:
            if mod.szModule.lower() == target:
                return ctypes.cast(mod.modBaseAddr, ctypes.c_void_p).value
            if not kernel32.Module32NextW(snap, ctypes.byref(mod)):
                break
    finally:
        kernel32.CloseHandle(snap)
    return None


class TargetInfo:
    def __init__(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        hx: float,
        hy: float,
        nx: float,
        ny: float,
        cx: float,
        cy: float,
        hp: int,
        is_enemy: bool,
        name: str,
        dist_m: float,
        crouching: bool,
        box3d_edges: List[Tuple[float, float, float, float]],
    ) -> None:
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.hx = hx
        self.hy = hy
        self.nx = nx
        self.ny = ny
        self.cx = cx
        self.cy = cy
        self.hp = hp
        self.is_enemy = is_enemy
        self.name = name
        self.dist_m = dist_m
        self.crouching = crouching
        self.box3d_edges = box3d_edges


class ScanResult:
    def __init__(self) -> None:
        self.targets: List[TargetInfo] = []
        self.ready: bool = False
        self.on_ground: bool = True


class CS2Memory:
    def __init__(self, exe_name: str = "cs2.exe") -> None:
        self.exe_name = exe_name
        self.pid: Optional[int] = None
        self.handle: Optional[wt.HANDLE] = None
        self.client_base: Optional[int] = None
        self.cs2_found: bool = False
        self.offsets_verified: bool = False

        self.local_ctrl_offs: List[int] = list(DEFAULT_LOCAL_CTRL_OFFS)
        self.entity_list_offs: List[int] = list(DEFAULT_ENTITY_LIST_OFFS)
        self.view_matrix_offs: List[int] = list(DEFAULT_VIEW_MATRIX_OFFS)
        self.local_pawn_offs: List[int] = list(DEFAULT_LOCAL_PAWN_OFFS)

        self.active_ctrl_off: int = self.local_ctrl_offs[0]
        self.active_ent_off: Optional[int] = None
        self.active_mat_off: Optional[int] = None
        self._last_fov_written: Optional[int] = None
        self.attach()

    def attach(self) -> bool:
        self.close()
        try:
            pid = find_pid(self.exe_name)
            if pid is None:
                self.cs2_found = False
                self.offsets_verified = False
                return False

            access = (
                PROCESS_VM_READ
                | PROCESS_VM_WRITE
                | PROCESS_VM_OPERATION
                | PROCESS_QUERY_INFORMATION
            )
            handle = kernel32.OpenProcess(access, False, pid)
            if not handle:
                self.cs2_found = True
                self.offsets_verified = False
                return False

            base = get_module_base(pid, "client.dll")
            if not base:
                kernel32.CloseHandle(handle)
                self.cs2_found = True
                self.offsets_verified = False
                return False

            self.pid = pid
            self.handle = handle
            self.client_base = base
            self.cs2_found = True
            self._last_fov_written = None
            self._verify_offsets()
            return True
        except Exception:
            self.close()
            return False

    def rpm(self, addr: int, size: int) -> Optional[bytes]:
        if not self.handle or addr <= 0x10000 or addr > 0x7FFFFFFFFFFF:
            return None
        try:
            buf = ctypes.create_string_buffer(size)
            read_sz = ctypes.c_size_t(0)
            ok = kernel32.ReadProcessMemory(
                self.handle, ctypes.c_void_p(addr), buf, size, ctypes.byref(read_sz)
            )
            if not ok or read_sz.value != size:
                return None
            return buf.raw
        except Exception:
            return None

    def wpm_u32(self, addr: int, value: int) -> bool:
        if not self.handle or addr <= 0x10000 or addr > 0x7FFFFFFFFFFF:
            return False
        try:
            packed = struct.pack("<I", max(0, int(value)) & 0xFFFFFFFF)
            buf = ctypes.create_string_buffer(packed)
            written = ctypes.c_size_t(0)
            ok = kernel32.WriteProcessMemory(
                self.handle,
                ctypes.c_void_p(addr),
                buf,
                len(packed),
                ctypes.byref(written),
            )
            return bool(ok and written.value == len(packed))
        except Exception:
            return False

    def u64(self, addr: int) -> Optional[int]:
        raw = self.rpm(addr, 8)
        return struct.unpack("<Q", raw)[0] if raw else None

    def i32(self, addr: int) -> Optional[int]:
        raw = self.rpm(addr, 4)
        return struct.unpack("<i", raw)[0] if raw else None

    def u32(self, addr: int) -> Optional[int]:
        raw = self.rpm(addr, 4)
        return struct.unpack("<I", raw)[0] if raw else None

    def u8(self, addr: int) -> Optional[int]:
        raw = self.rpm(addr, 1)
        return struct.unpack("<B", raw)[0] if raw else None

    def vec3(self, addr: int) -> Optional[Tuple[float, float, float]]:
        raw = self.rpm(addr, 12)
        return struct.unpack("<fff", raw) if raw else None

    def matrix4(self, addr: int) -> Optional[List[float]]:
        raw = self.rpm(addr, 64)
        return list(struct.unpack("<16f", raw)) if raw else None

    def cstr(self, addr: int, max_len: int = 64) -> str:
        raw = self.rpm(addr, max_len)
        if not raw:
            return ""
        end = raw.find(b"\x00")
        if end != -1:
            raw = raw[:end]
        return raw.decode("utf-8", errors="ignore").strip()

    def _resolve_local_controller(self) -> Tuple[int, int]:
        if not self.client_base:
            return 0, self.local_ctrl_offs[0]
        ptr = self.u64(self.client_base + self.active_ctrl_off) or 0
        if ptr > 0x10000:
            return ptr, self.active_ctrl_off
        for off in self.local_ctrl_offs:
            ptr = self.u64(self.client_base + off) or 0
            if ptr > 0x10000:
                self.active_ctrl_off = off
                return ptr, off
        return 0, self.active_ctrl_off

    def apply_fov(self, enabled: bool, target_fov: int) -> None:
        if not self.client_base or not self.handle:
            return
        local_ctrl, _ = self._resolve_local_controller()
        if local_ctrl <= 0x10000:
            return
        desired_val = int(target_fov) if enabled else 90
        if self._last_fov_written == desired_val:
            return
        cur_fov = self.u32(local_ctrl + CTRL_DESIRED_FOV)
        if cur_fov != desired_val:
            if self.wpm_u32(local_ctrl + CTRL_DESIRED_FOV, desired_val):
                self._last_fov_written = desired_val
        else:
            self._last_fov_written = desired_val

    def _get_identity(self, entity_system: int, index: int) -> Optional[Tuple[int, int, str]]:
        if index < 0 or index > 0x7FFF:
            return None
        chunk = self.u64(entity_system + ENT_CHUNK_ARRAY + 0x8 * (index >> 9))
        if not chunk or chunk <= 0x10000:
            return None
        ident = chunk + ENT_IDENTITY_STRIDE * (index & 0x1FF)
        ent_ptr = self.u64(ident + ENT_IDENTITY_ENTITY)
        if not ent_ptr or ent_ptr <= 0x10000:
            return None
        slot_handle = self.u32(ident + ENT_IDENTITY_HANDLE) or 0
        name_ptr = self.u64(ident + ENT_IDENTITY_DESIGNER_NAME) or 0
        designer = self.cstr(name_ptr, 48) if name_ptr > 0x10000 else ""
        return ent_ptr, slot_handle, designer

    def _resolve_handle(self, entity_system: int, handle: int) -> Optional[int]:
        if not handle or handle == 0xFFFFFFFF:
            return None
        idx = handle & 0x7FFF
        if idx <= 0:
            return None
        res = self._get_identity(entity_system, idx)
        if not res:
            return None
        ent_ptr, slot_handle, _ = res
        if slot_handle != 0 and slot_handle != handle:
            return None
        return ent_ptr

    def _verify_offsets(self) -> None:
        if not self.client_base or not self.handle:
            self.offsets_verified = False
            return

        valid_ent: Optional[int] = None
        for off in self.entity_list_offs:
            ptr = self.u64(self.client_base + off)
            if ptr and ptr > 0x10000:
                valid_ent = off
                break

        valid_mat: Optional[int] = None
        for off in self.view_matrix_offs:
            mat = self.matrix4(self.client_base + off)
            if mat and any(math.isfinite(x) and abs(x) < 1e6 for x in mat):
                valid_mat = off
                break

        self.active_ent_off = valid_ent
        self.active_mat_off = valid_mat
        self.offsets_verified = bool(valid_ent is not None and valid_mat is not None)

    def _build_3d_box_edges(
        self, origin: Tuple[float, float, float], top_z: float, half_xy: float, matrix: List[float], w: int, h: int
    ) -> List[Tuple[float, float, float, float]]:
        ox, oy, oz = origin
        corners_3d = [
            (ox - half_xy, oy - half_xy, oz),
            (ox + half_xy, oy - half_xy, oz),
            (ox + half_xy, oy + half_xy, oz),
            (ox - half_xy, oy + half_xy, oz),
            (ox - half_xy, oy - half_xy, oz + top_z),
            (ox + half_xy, oy - half_xy, oz + top_z),
            (ox + half_xy, oy + half_xy, oz + top_z),
            (ox - half_xy, oy + half_xy, oz + top_z),
        ]
        pts_2d: List[Optional[Tuple[float, float]]] = [world_to_screen(p, matrix, w, h) for p in corners_3d]
        edge_pairs = [
            (0, 1), (1, 2), (2, 3), (3, 0),
            (4, 5), (5, 6), (6, 7), (7, 4),
            (0, 4), (1, 5), (2, 6), (3, 7),
        ]
        edges: List[Tuple[float, float, float, float]] = []
        for a, b in edge_pairs:
            pa = pts_2d[a]
            pb = pts_2d[b]
            if pa and pb:
                edges.append((pa[0], pa[1], pb[0], pb[1]))
        return edges

    def scan_entities(self, width: int, height: int) -> ScanResult:
        res = ScanResult()
        try:
            if not self.client_base or not self.handle:
                if not self.attach():
                    return res

            if not self.offsets_verified or self.active_ent_off is None or self.active_mat_off is None:
                self._verify_offsets()
                if not self.offsets_verified or self.active_ent_off is None or self.active_mat_off is None:
                    return res

            entity_system = self.u64(self.client_base + self.active_ent_off)
            matrix = self.matrix4(self.client_base + self.active_mat_off)
            if not entity_system or not matrix:
                self._verify_offsets()
                return res

            local_pawn = 0
            for poff in self.local_pawn_offs:
                p = self.u64(self.client_base + poff) or 0
                if p > 0x10000:
                    local_pawn = p
                    break

            local_ctrl, _ = self._resolve_local_controller()

            if local_pawn > 0x10000:
                l_flags = self.u32(local_pawn + ENT_FLAGS)
                if l_flags is not None:
                    res.on_ground = bool(l_flags & 1)

            local_origin = None
            if local_pawn > 0x10000:
                l_scene = self.u64(local_pawn + ENT_GAME_SCENE_NODE) or 0
                if l_scene > 0x10000:
                    local_origin = self.vec3(l_scene + SCENE_ABS_ORIGIN)

            local_team = self.u8(local_pawn + ENT_TEAM_NUM) if local_pawn > 0x10000 else 0
            if not local_team and local_ctrl > 0x10000:
                local_team = self.u8(local_ctrl + ENT_TEAM_NUM) or 0

            highest_idx = self.i32(self.client_base + OFF_HIGHEST_ENTITY_INDEX)
            if highest_idx is None or highest_idx <= 0 or highest_idx > 2048:
                highest_idx = 64

            for idx in range(1, min(highest_idx, 128)):
                ident = self._get_identity(entity_system, idx)
                if not ident:
                    continue
                ctrl, _, designer = ident
                if designer != "cs_player_controller":
                    continue
                if local_ctrl > 0x10000 and ctrl == local_ctrl:
                    continue

                pawn_alive = self.u8(ctrl + CTRL_PAWN_IS_ALIVE)
                if pawn_alive is not None and pawn_alive == 0:
                    continue

                pawn_handle = self.u32(ctrl + CTRL_PLAYER_PAWN) or 0
                pawn = self._resolve_handle(entity_system, pawn_handle)
                if not pawn or pawn <= 0x10000:
                    continue
                if local_pawn > 0x10000 and pawn == local_pawn:
                    continue

                scene_node = self.u64(pawn + ENT_GAME_SCENE_NODE) or 0
                if scene_node <= 0x10000:
                    continue
                dormant = self.u8(scene_node + SCENE_DORMANT)
                if dormant is not None and dormant != 0:
                    continue

                hp = self.i32(pawn + ENT_HEALTH) or 0
                if hp <= 0 or hp > 1000:
                    continue

                team = self.u8(pawn + ENT_TEAM_NUM) or 0
                flags = self.u32(pawn + ENT_FLAGS) or 0
                crouching = bool(flags & (1 << 1))
                name = self.cstr(ctrl + CTRL_PLAYER_NAME, 32) or f"P{idx}"
                origin = self.vec3(scene_node + SCENE_ABS_ORIGIN)
                if not origin or not all(math.isfinite(c) and abs(c) < 1e5 for c in origin):
                    continue

                dist_m = 0.0
                if local_origin:
                    dist_m = math.dist(local_origin, origin) / 39.37

                top_z = 54.0 if crouching else 73.0
                head_z = 48.0 if crouching else 66.0
                neck_z = 41.0 if crouching else 56.0
                chest_z = 29.0 if crouching else 42.0

                head_top = (origin[0], origin[1], origin[2] + top_z)
                head_pt = (origin[0], origin[1], origin[2] + head_z)
                neck_pt = (origin[0], origin[1], origin[2] + neck_z)
                chest_pt = (origin[0], origin[1], origin[2] + chest_z)

                foot_s = world_to_screen(origin, matrix, width, height)
                top_s = world_to_screen(head_top, matrix, width, height)
                if not foot_s or not top_s:
                    continue

                head_s = world_to_screen(head_pt, matrix, width, height) or top_s
                neck_s = world_to_screen(neck_pt, matrix, width, height) or head_s
                chest_s = world_to_screen(chest_pt, matrix, width, height) or neck_s

                box_h = abs(foot_s[1] - top_s[1])
                if box_h < 6.0 or box_h > height * 1.8:
                    continue

                center_x = foot_s[0] * 0.65 + top_s[0] * 0.35
                box_w = max(6.0, box_h * (0.56 if crouching else 0.46))
                top_y = min(top_s[1], foot_s[1])
                bot_y = max(top_s[1], foot_s[1])
                x1 = center_x - box_w * 0.5
                y1 = top_y
                x2 = x1 + box_w
                y2 = bot_y

                half_xy = 16.0 if crouching else 14.0
                box3d_edges = self._build_3d_box_edges(origin, top_z, half_xy, matrix, width, height)

                res.targets.append(
                    TargetInfo(
                        x1=x1,
                        y1=y1,
                        x2=x2,
                        y2=y2,
                        hx=head_s[0],
                        hy=head_s[1],
                        nx=neck_s[0],
                        ny=neck_s[1],
                        cx=chest_s[0],
                        cy=chest_s[1],
                        hp=min(100, hp),
                        is_enemy=team != (local_team or 0),
                        name=name,
                        dist_m=dist_m,
                        crouching=crouching,
                        box3d_edges=box3d_edges,
                    )
                )

            res.ready = True
            return res
        except Exception:
            return res

    def close(self) -> None:
        if self.handle:
            try:
                kernel32.CloseHandle(self.handle)
            except Exception:
                pass
            self.handle = None
        self.client_base = None
        self.pid = None
        self.offsets_verified = False


def world_to_screen(
    pos: Tuple[float, float, float], m: List[float], w: int, h: int
) -> Optional[Tuple[float, float]]:
    clip_w = m[12] * pos[0] + m[13] * pos[1] + m[14] * pos[2] + m[15]
    if clip_w < 0.001:
        return None
    clip_x = m[0] * pos[0] + m[1] * pos[1] + m[2] * pos[2] + m[3]
    clip_y = m[4] * pos[0] + m[5] * pos[1] + m[6] * pos[2] + m[7]
    inv_w = 1.0 / clip_w
    sx = (w * 0.5) * (1.0 + clip_x * inv_w)
    sy = (h * 0.5) * (1.0 - clip_y * inv_w)
    if math.isnan(sx) or math.isnan(sy) or math.isinf(sx) or math.isinf(sy):
        return None
    return (sx, sy)


class LundatakSuiteOverlay:
    def __init__(self, mem: CS2Memory, account_name: str, steam_name: str) -> None:
        self.mem = mem
        self.account_name = account_name
        self.steam_name = steam_name
        self.lang = "TR"
        self.active_tab = "Visual"

        self.aim_enabled = True
        self.aim_targets = ["Head", "Neck", "Chest"]
        self.aim_target_idx = 0

        self.triggerbot_enabled = False
        self.bhop_enabled = False
        self.team_check = True

        self.box_enabled = True
        self.box3d_enabled = False
        self.box_glow_enabled = True
        self.skel_enabled = True
        self.skel_glow_enabled = True
        self.menu_glow_enabled = True
        self.line_enabled = True
        self.hp_bar_enabled = True
        self.name_enabled = True
        self.dist_enabled = True
        self.fov_enabled = False

        self.obs_bypass = False
        self.discord_bypass = False

        self.fps_options = [0, 60, 120, 144, 240, 360]
        self.fps_idx = 0

        self.aim_vk = 0x02
        self.trig_vk = 0x05
        self.listening_bind: Optional[str] = None

        self.box_color = "#ff7b00"
        self.box_glow_color = "#ffaa44"
        self.skel_color = "#ffd166"
        self.skel_glow_color = "#ff9e2c"
        self.line_color = "#ff9e2c"

        self.target_fov = 90
        self.aim_fov_px = 140
        self.aim_smooth = 1
        self.box_thickness = 2

        self.menu_open = True
        self.anim = 1.0
        self._rem_x = 0.0
        self._rem_y = 0.0
        self._last_bhop_ts = 0.0
        self._last_trig_ts = 0.0
        self._status_toast = ""
        self._status_until = 0.0
        self._hit_regions: List[Tuple[float, float, float, float, str]] = []

        self._snowflakes = [
            [random.random(), random.random(), random.uniform(0.0025, 0.007), random.uniform(-0.0015, 0.0015), random.uniform(1.5, 3.0)]
            for _ in range(30)
        ]

        self.running = True
        self._last_click_through = None
        self._last_bypass_state: Optional[Tuple[bool, bool]] = None
        self._last_rect: Optional[Tuple[int, int, int, int]] = None
        self.hwnd: Optional[int] = None

        self.root = tk.Tk()
        self.root.title("LUNDATAK_OVERLAY_WIN10")
        self.root.overrideredirect(True)
        self.root.config(bg=TRANSPARENT_KEY)
        self.root.wm_attributes("-topmost", True)

        self.canvas = tk.Canvas(
            self.root, bg=TRANSPARENT_KEY, highlightthickness=0, bd=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self._on_canvas_click)

        self.root.update_idletasks()
        self.hwnd = self._resolve_hwnd()
        self._init_layered_window()
        self._apply_capture_bypass(force=True)
        self._sync_click_through(force=True)

        self._input_thread = threading.Thread(target=self._input_loop, daemon=True)
        self._input_thread.start()
        self._loop()

    def _tr(self, key: str) -> str:
        return I18N.get(self.lang, I18N["TR"]).get(key, key)

    def _set_toast(self, msg: str, dur: float = 2.2) -> None:
        self._status_toast = msg
        self._status_until = time.time() + dur

    def _resolve_hwnd(self) -> Optional[int]:
        try:
            frame_id = self.root.wm_frame()
            if frame_id and str(frame_id).startswith("0x"):
                val = int(str(frame_id), 16)
                if val > 0:
                    return val
        except Exception:
            pass
        found = user32.FindWindowW(None, "LUNDATAK_OVERLAY_WIN10")
        return int(found) if found else None

    def _init_layered_window(self) -> None:
        if not self.hwnd:
            return
        try:
            ex_style = user32.GetWindowLongPtrW(self.hwnd, GWL_EXSTYLE)
            ex_style |= WS_EX_LAYERED | WS_EX_TOPMOST | WS_EX_TOOLWINDOW
            user32.SetWindowLongPtrW(self.hwnd, GWL_EXSTYLE, ex_style)
            user32.SetLayeredWindowAttributes(
                self.hwnd, rgb_to_colorref(TRANSPARENT_KEY), 255, LWA_COLORKEY
            )
        except Exception:
            pass

    def _apply_capture_bypass(self, force: bool = False) -> None:
        cur_state = (self.obs_bypass, self.discord_bypass)
        if not force and cur_state == self._last_bypass_state:
            return
        self._last_bypass_state = cur_state
        if not self.hwnd:
            return
        try:
            want_exclude = self.obs_bypass or self.discord_bypass
            affinity = WDA_EXCLUDEFROMCAPTURE if want_exclude else WDA_NONE
            user32.SetWindowDisplayAffinity(self.hwnd, affinity)

            ex_style = user32.GetWindowLongPtrW(self.hwnd, GWL_EXSTYLE)
            if self.discord_bypass:
                ex_style |= WS_EX_TOOLWINDOW
            user32.SetWindowLongPtrW(self.hwnd, GWL_EXSTYLE, ex_style)
            user32.SetWindowPos(
                self.hwnd, HWND_TOPMOST, 0, 0, 0, 0,
                SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_FRAMECHANGED
            )
        except Exception:
            pass

    def _sync_click_through(self, force: bool = False) -> None:
        click_through = not self.menu_open
        if not force and click_through == self._last_click_through:
            return
        self._last_click_through = click_through
        if not self.hwnd:
            return
        try:
            ex_style = user32.GetWindowLongPtrW(self.hwnd, GWL_EXSTYLE)
            if click_through:
                ex_style |= WS_EX_TRANSPARENT
            else:
                ex_style &= ~WS_EX_TRANSPARENT
            user32.SetWindowLongPtrW(self.hwnd, GWL_EXSTYLE, ex_style)
            user32.SetWindowPos(
                self.hwnd,
                HWND_TOPMOST,
                0, 0, 0, 0,
                SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE | SWP_FRAMECHANGED,
            )
        except Exception:
            pass

    def _sync_rect(self) -> Tuple[int, int, int, int]:
        try:
            game_hwnd = user32.FindWindowW(None, "Counter-Strike 2")
            if game_hwnd:
                rect = wt.RECT()
                pt = wt.POINT(0, 0)
                if user32.GetClientRect(game_hwnd, ctypes.byref(rect)) and user32.ClientToScreen(
                    game_hwnd, ctypes.byref(pt)
                ):
                    w = max(1, rect.right - rect.left)
                    h = max(1, rect.bottom - rect.top)
                    new_rect = (pt.x, pt.y, w, h)
                    if new_rect != self._last_rect:
                        self._last_rect = new_rect
                        self.root.geometry(f"{w}x{h}+{pt.x}+{pt.y}")
                        if self.hwnd:
                            user32.SetWindowPos(self.hwnd, HWND_TOPMOST, pt.x, pt.y, w, h, SWP_NOACTIVATE)
                    return new_rect
        except Exception:
            pass

        w = max(1, self.root.winfo_screenwidth())
        h = max(1, self.root.winfo_screenheight())
        fallback = (0, 0, w, h)
        if fallback != self._last_rect:
            self._last_rect = fallback
            self.root.geometry(f"{w}x{h}+0+0")
        return fallback

    def _input_loop(self) -> None:
        prev_ins = False
        prev_states: Dict[int, bool] = {}
        candidate_vks = [
            0x01, 0x02, 0x04, 0x05, 0x06, 0x09, 0x10, 0x11, 0x12, 0x14, 0x20,
            0xA0, 0xA1, 0xA2, 0xA3, 0xA4, 0xA5,
        ] + list(range(0x30, 0x5B))

        while self.running:
            try:
                ins_down = bool(user32.GetAsyncKeyState(VK_INSERT) & 0x8000)
                if ins_down and not prev_ins:
                    self.menu_open = not self.menu_open
                    self.listening_bind = None
                    if not self.menu_open:
                        self._rem_x = 0.0
                        self._rem_y = 0.0
                    if self.running:
                        self.root.after(0, self._sync_click_through)
                prev_ins = ins_down

                if self.listening_bind and self.running:
                    for vk in candidate_vks:
                        if vk == VK_INSERT:
                            continue
                        down = bool(user32.GetAsyncKeyState(vk) & 0x8000)
                        was = prev_states.get(vk, False)
                        prev_states[vk] = down
                        if down and not was:
                            if self.listening_bind == "aim":
                                self.aim_vk = vk
                                self._set_toast(f"Aim: {vk_label(vk)}")
                            elif self.listening_bind == "trig":
                                self.trig_vk = vk
                                self._set_toast(f"Trigger: {vk_label(vk)}")
                            self.listening_bind = None
                            break
            except Exception:
                pass
            time.sleep(0.01)

    def _pick_custom_color(self, current_hex: str, title: str) -> str:
        try:
            picked = colorchooser.askcolor(color=current_hex, title=title, parent=self.root)
            if picked and picked[1]:
                return normalize_hex(picked[1], current_hex)
        except Exception:
            pass
        typed = simpledialog.askstring(title, "HEX (#ff7b00):", initialvalue=current_hex, parent=self.root)
        return normalize_hex(typed, current_hex)

    def _normalize_cheat_settings(self) -> None:
        self.aim_enabled = False
        self.triggerbot_enabled = False
        self.bhop_enabled = False
        self.box_enabled = False
        self.box3d_enabled = False
        self.box_glow_enabled = False
        self.skel_enabled = False
        self.skel_glow_enabled = False
        self.menu_glow_enabled = False
        self.line_enabled = False
        self.hp_bar_enabled = False
        self.name_enabled = False
        self.dist_enabled = False
        self.fov_enabled = False
        self.target_fov = 90
        self.mem.apply_fov(False, 90)
        self._set_toast("Normal (FOV 90)")

    def _save_cfg(self) -> None:
        data = {
            "lang": self.lang,
            "aim_enabled": self.aim_enabled,
            "aim_target_idx": self.aim_target_idx,
            "triggerbot_enabled": self.triggerbot_enabled,
            "bhop_enabled": self.bhop_enabled,
            "team_check": self.team_check,
            "box_enabled": self.box_enabled,
            "box3d_enabled": self.box3d_enabled,
            "box_glow_enabled": self.box_glow_enabled,
            "skel_enabled": self.skel_enabled,
            "skel_glow_enabled": self.skel_glow_enabled,
            "menu_glow_enabled": self.menu_glow_enabled,
            "line_enabled": self.line_enabled,
            "hp_bar_enabled": self.hp_bar_enabled,
            "name_enabled": self.name_enabled,
            "dist_enabled": self.dist_enabled,
            "fov_enabled": self.fov_enabled,
            "obs_bypass": self.obs_bypass,
            "discord_bypass": self.discord_bypass,
            "fps_idx": self.fps_idx,
            "aim_vk": self.aim_vk,
            "trig_vk": self.trig_vk,
            "box_color": self.box_color,
            "box_glow_color": self.box_glow_color,
            "skel_color": self.skel_color,
            "skel_glow_color": self.skel_glow_color,
            "line_color": self.line_color,
            "target_fov": self.target_fov,
            "aim_fov_px": self.aim_fov_px,
            "aim_smooth": self.aim_smooth,
            "box_thickness": self.box_thickness,
        }
        try:
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            self._set_toast("Saved")
        except Exception:
            self._set_toast("Save error")

    def _load_cfg(self) -> None:
        if not os.path.exists(CONFIG_FILE):
            self._set_toast("No config")
            return
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
            if d.get("lang") in ("TR", "EN"):
                self.lang = d["lang"]
            self.aim_enabled = bool(d.get("aim_enabled", self.aim_enabled))
            self.aim_target_idx = max(0, min(len(self.aim_targets) - 1, int(d.get("aim_target_idx", self.aim_target_idx))))
            self.triggerbot_enabled = bool(d.get("triggerbot_enabled", self.triggerbot_enabled))
            self.bhop_enabled = bool(d.get("bhop_enabled", self.bhop_enabled))
            self.team_check = bool(d.get("team_check", self.team_check))
            self.box_enabled = bool(d.get("box_enabled", self.box_enabled))
            self.box3d_enabled = bool(d.get("box3d_enabled", self.box3d_enabled))
            self.box_glow_enabled = bool(d.get("box_glow_enabled", self.box_glow_enabled))
            self.skel_enabled = bool(d.get("skel_enabled", self.skel_enabled))
            self.skel_glow_enabled = bool(d.get("skel_glow_enabled", self.skel_glow_enabled))
            self.menu_glow_enabled = bool(d.get("menu_glow_enabled", self.menu_glow_enabled))
            self.line_enabled = bool(d.get("line_enabled", self.line_enabled))
            self.hp_bar_enabled = bool(d.get("hp_bar_enabled", self.hp_bar_enabled))
            self.name_enabled = bool(d.get("name_enabled", self.name_enabled))
            self.dist_enabled = bool(d.get("dist_enabled", self.dist_enabled))
            self.fov_enabled = bool(d.get("fov_enabled", self.fov_enabled))
            self.obs_bypass = bool(d.get("obs_bypass", self.obs_bypass))
            self.discord_bypass = bool(d.get("discord_bypass", self.discord_bypass))
            self.fps_idx = max(0, min(len(self.fps_options) - 1, int(d.get("fps_idx", self.fps_idx))))
            self.aim_vk = int(d.get("aim_vk", self.aim_vk))
            self.trig_vk = int(d.get("trig_vk", self.trig_vk))
            self.box_color = normalize_hex(d.get("box_color"), self.box_color)
            self.box_glow_color = normalize_hex(d.get("box_glow_color"), self.box_glow_color)
            self.skel_color = normalize_hex(d.get("skel_color"), self.skel_color)
            self.skel_glow_color = normalize_hex(d.get("skel_glow_color"), self.skel_glow_color)
            self.line_color = normalize_hex(d.get("line_color"), self.line_color)
            self.target_fov = max(60, min(130, int(d.get("target_fov", self.target_fov))))
            self.aim_fov_px = max(30, min(360, int(d.get("aim_fov_px", self.aim_fov_px))))
            self.aim_smooth = max(1, min(25, int(d.get("aim_smooth", self.aim_smooth))))
            self.box_thickness = max(1, min(5, int(d.get("box_thickness", self.box_thickness))))
            self._apply_capture_bypass(force=True)
            self._set_toast("Loaded")
        except Exception:
            self._set_toast("Load error")

    def _on_canvas_click(self, event) -> None:
        for x1, y1, x2, y2, action in reversed(self._hit_regions):
            if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                self._trigger_action(action)
                break

    def _trigger_action(self, action: str) -> None:
        if action.startswith("lang:"):
            self.lang = action.split(":", 1)[1]
            return
        if not self.menu_open or self.anim < 0.35:
            return
        if action.startswith("tab:"):
            self.active_tab = action.split(":", 1)[1]
        elif action == "normalize":
            self._normalize_cheat_settings()
        elif action == "save":
            self._save_cfg()
        elif action == "load":
            self._load_cfg()
        elif action == "toggle:box":
            self.box_enabled = not self.box_enabled
        elif action == "toggle:box3d":
            self.box3d_enabled = not self.box3d_enabled
        elif action == "toggle:boxglow":
            self.box_glow_enabled = not self.box_glow_enabled
        elif action == "toggle:skel":
            self.skel_enabled = not self.skel_enabled
        elif action == "toggle:skelglow":
            self.skel_glow_enabled = not self.skel_glow_enabled
        elif action == "toggle:menuglow":
            self.menu_glow_enabled = not self.menu_glow_enabled
        elif action == "toggle:line":
            self.line_enabled = not self.line_enabled
        elif action == "toggle:hp":
            self.hp_bar_enabled = not self.hp_bar_enabled
        elif action == "toggle:name":
            self.name_enabled = not self.name_enabled
        elif action == "toggle:dist":
            self.dist_enabled = not self.dist_enabled
        elif action == "toggle:team":
            self.team_check = not self.team_check
        elif action == "toggle:aim":
            self.aim_enabled = not self.aim_enabled
        elif action == "toggle:trigger":
            self.triggerbot_enabled = not self.triggerbot_enabled
        elif action == "toggle:bhop":
            self.bhop_enabled = not self.bhop_enabled
        elif action == "toggle:fov":
            self.fov_enabled = not self.fov_enabled
            self.mem._last_fov_written = None
        elif action == "toggle:obs":
            self.obs_bypass = not self.obs_bypass
            self._apply_capture_bypass(force=True)
        elif action == "toggle:disc":
            self.discord_bypass = not self.discord_bypass
            self._apply_capture_bypass(force=True)
        elif action == "atarget:-":
            self.aim_target_idx = (self.aim_target_idx - 1) % len(self.aim_targets)
        elif action == "atarget:+":
            self.aim_target_idx = (self.aim_target_idx + 1) % len(self.aim_targets)
        elif action == "fps:-":
            self.fps_idx = max(0, self.fps_idx - 1)
        elif action == "fps:+":
            self.fps_idx = min(len(self.fps_options) - 1, self.fps_idx + 1)
        elif action == "bind:aim":
            self.listening_bind = "aim"
            self._set_toast(self._tr("Press Key..."), 4.0)
        elif action == "bind:trig":
            self.listening_bind = "trig"
            self._set_toast(self._tr("Press Key..."), 4.0)
        elif action == "color:box":
            self.box_color = self._pick_custom_color(self.box_color, self._tr("Box Color"))
        elif action == "color:boxglow":
            self.box_glow_color = self._pick_custom_color(self.box_glow_color, self._tr("Box Glow Col"))
        elif action == "color:skel":
            self.skel_color = self._pick_custom_color(self.skel_color, self._tr("Skel Color"))
        elif action == "color:skelglow":
            self.skel_glow_color = self._pick_custom_color(self.skel_glow_color, self._tr("Skel Glow Col"))
        elif action == "color:line":
            self.line_color = self._pick_custom_color(self.line_color, self._tr("Line Color"))
        elif action == "fov:-":
            self.target_fov = max(60, self.target_fov - 5)
            self.mem._last_fov_written = None
        elif action == "fov:+":
            self.target_fov = min(130, self.target_fov + 5)
            self.mem._last_fov_written = None
        elif action == "afov:-":
            self.aim_fov_px = max(30, self.aim_fov_px - 15)
        elif action == "afov:+":
            self.aim_fov_px = min(360, self.aim_fov_px + 15)
        elif action == "smooth:-":
            self.aim_smooth = max(1, self.aim_smooth - 1)
            self._rem_x = 0.0
            self._rem_y = 0.0
        elif action == "smooth:+":
            self.aim_smooth = min(25, self.aim_smooth + 1)
            self._rem_x = 0.0
            self._rem_y = 0.0
        elif action == "thick:-":
            self.box_thickness = max(1, self.box_thickness - 1)
        elif action == "thick:+":
            self.box_thickness = min(5, self.box_thickness + 1)

    def _target_point(self, t: TargetInfo) -> Tuple[float, float]:
        mode = self.aim_targets[self.aim_target_idx]
        if mode == "Neck":
            return t.nx, t.ny
        if mode == "Chest":
            return t.cx, t.cy
        return t.hx, t.hy

    def _run_bhop(self, on_ground: bool) -> None:
        if not self.bhop_enabled or not self.mem.cs2_found:
            return
        space_held = bool(user32.GetAsyncKeyState(VK_SPACE) & 0x8000)
        if not space_held or not on_ground:
            return
        now = time.time()
        if now - self._last_bhop_ts >= 0.05:
            self._last_bhop_ts = now
            tap_space_key()

    def _run_triggerbot(self, targets: List[TargetInfo], cx: float, cy: float) -> None:
        if not self.triggerbot_enabled or not self.mem.cs2_found:
            return
        if not bool(user32.GetAsyncKeyState(self.trig_vk) & 0x8000):
            return
        now = time.time()
        if now - self._last_trig_ts < 0.07:
            return
        for t in targets:
            if t.hp <= 0:
                continue
            if self.team_check and not t.is_enemy:
                continue
            if t.x1 <= cx <= t.x2 and t.y1 <= cy <= t.y2:
                self._last_trig_ts = now
                click_left_mouse()
                break

    def _run_aimbot(self, targets: List[TargetInfo], cx: float, cy: float, w: int, h: int) -> Optional[Tuple[float, float]]:
        if not self.aim_enabled or not self.mem.cs2_found:
            self._rem_x = 0.0
            self._rem_y = 0.0
            return None

        if not bool(user32.GetAsyncKeyState(self.aim_vk) & 0x8000):
            self._rem_x = 0.0
            self._rem_y = 0.0
            return None

        best: Optional[Tuple[float, float]] = None
        best_dist = float(self.aim_fov_px)

        for t in targets:
            if t.hp <= 0:
                continue
            if self.team_check and not t.is_enemy:
                continue
            tx, ty = self._target_point(t)
            if tx < 0 or tx > w or ty < 0 or ty > h:
                continue
            dist = math.hypot(tx - cx, ty - cy)
            if dist <= best_dist:
                best_dist = dist
                best = (tx, ty)

        if best is None:
            self._rem_x = 0.0
            self._rem_y = 0.0
            return None

        dx = best[0] - cx
        dy = best[1] - cy
        err_dist = math.hypot(dx, dy)

        if err_dist < 0.8:
            self._rem_x = 0.0
            self._rem_y = 0.0
            return best

        s_val = max(1, int(self.aim_smooth))
        if s_val <= 1:
            alpha = 1.0
        else:
            alpha = 1.0 / (1.0 + (float(s_val) - 1.0) * 0.35)

        raw_x = dx * alpha + self._rem_x
        raw_y = dy * alpha + self._rem_y
        step_x = int(raw_x)
        step_y = int(raw_y)
        self._rem_x = max(-2.0, min(2.0, raw_x - step_x))
        self._rem_y = max(-2.0, min(2.0, raw_y - step_y))

        if step_x != 0 or step_y != 0:
            send_rel_mouse(step_x, step_y)
        return best

    def _draw_pill_toggle(
        self, x1: float, y1: float, w: float, label: str, active: bool, accent: str, action: str
    ) -> float:
        h = 21.0
        x2 = x1 + w
        self.canvas.create_text(
            x1, y1 + h * 0.5, text=label, fill="#fff7ed", anchor="w", font=("Consolas", 8, "bold")
        )
        pw, ph = 34.0, 15.0
        px1 = x2 - pw
        py1 = y1 + (h - ph) * 0.5
        px2 = x2
        py2 = py1 + ph
        self.canvas.create_rectangle(px1, py1, px2, py2, fill=accent if active else "#3a2e25", outline="", width=0)
        kx = (px2 - 8.0) if active else (px1 + 8.0)
        ky = (py1 + py2) * 0.5
        self.canvas.create_oval(kx - 5.5, ky - 5.5, kx + 5.5, ky + 5.5, fill="#ffffff", outline="")
        self._hit_regions.append((x1, y1, x2, y1 + h, action))
        return y1 + h + 3.0

    def _draw_color_row(
        self, x1: float, y1: float, w: float, label: str, hex_col: str, action: str
    ) -> float:
        h = 22.0
        x2 = x1 + w
        self.canvas.create_text(
            x1, y1 + h * 0.5, text=label, fill="#fff7ed", anchor="w", font=("Consolas", 8, "bold")
        )
        sw = 18.0
        self.canvas.create_rectangle(x2 - sw, y1 + 3, x2, y1 + h - 3, fill=hex_col, outline="#ffffff", width=1)
        self._hit_regions.append((x1, y1, x2, y1 + h, action))
        return y1 + h + 3.0

    def _draw_stepper_row(
        self, x1: float, y1: float, w: float, label: str, val_text: str, accent: str, act_m: str, act_p: str
    ) -> float:
        h = 22.0
        x2 = x1 + w
        self.canvas.create_rectangle(x1, y1, x2, y1 + h, fill="#1b120b", outline="#4a2c14", width=1)
        self.canvas.create_text(
            x1 + 8, y1 + h * 0.5, text=label, fill="#fed7aa", anchor="w", font=("Consolas", 8, "bold")
        )
        bw = 18.0
        px1 = x2 - bw - 3
        mx1 = px1 - bw - 4
        self.canvas.create_text(
            mx1 - 6, y1 + h * 0.5, text=val_text, fill=accent, anchor="e", font=("Consolas", 8, "bold")
        )
        self.canvas.create_rectangle(mx1, y1 + 3, mx1 + bw, y1 + h - 3, fill="#29190d", outline="#5c3618")
        self.canvas.create_text(mx1 + bw * 0.5, y1 + h * 0.5, text="-", fill="#ffffff", font=("Consolas", 8, "bold"))
        self.canvas.create_rectangle(px1, y1 + 3, px1 + bw, y1 + h - 3, fill="#29190d", outline=accent)
        self.canvas.create_text(px1 + bw * 0.5, y1 + h * 0.5, text="+", fill=accent, font=("Consolas", 8, "bold"))
        self._hit_regions.append((mx1, y1 + 3, mx1 + bw, y1 + h - 3, act_m))
        self._hit_regions.append((px1, y1 + 3, px1 + bw, y1 + h - 3, act_p))
        return y1 + h + 3.0

    def _draw_snow(self, ox: float, oy: float, w: float, h: float) -> None:
        for flake in self._snowflakes:
            flake[1] = (flake[1] + flake[2]) % 1.0
            flake[0] = (flake[0] + flake[3]) % 1.0
            sx = ox + flake[0] * w
            sy = oy + flake[1] * h
            r = flake[4]
            self.canvas.create_oval(sx - r, sy - r, sx + r, sy + r, fill="#ffedd5", outline="")

    def _draw_top_right_rgb_and_lang(self, w: float) -> None:
        sq = 24.0
        gap = 4.0
        en_x2 = float(w - 14.0)
        en_x1 = en_x2 - sq
        tr_x2 = en_x1 - gap
        tr_x1 = tr_x2 - sq
        y1 = 14.0
        y2 = y1 + sq

        for code, x1, x2 in [("TR", tr_x1, tr_x2), ("EN", en_x1, en_x2)]:
            active = self.lang == code
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill="#ff7b00" if active else "#180d06",
                outline="#ff9e2c",
                width=1,
            )
            self.canvas.create_text(
                (x1 + x2) * 0.5, (y1 + y2) * 0.5,
                text=code,
                fill="#120903" if active else "#ffedd5",
                font=("Consolas", 8, "bold"),
            )
            self._hit_regions.append((x1, y1, x2, y2, f"lang:{code}"))

        base_hue = (time.time() * 0.35) % 1.0
        title_x = tr_x1 - 12.0
        word = "LUNDATAK"
        char_w = 10.0
        start_x = title_x - len(word) * char_w
        for idx, ch in enumerate(word):
            c_col = hsv_hex(base_hue + idx * 0.08)
            self.canvas.create_text(
                start_x + idx * char_w,
                y1 + sq * 0.5,
                text=ch,
                fill=c_col,
                anchor="w",
                font=("Consolas", 12, "bold"),
            )

    def _draw_bottom_left_transparent_user(self, h: float) -> None:
        by = float(h - 36.0)
        self.canvas.create_text(
            18.0,
            by,
            text=f"{self.account_name}  |  {self.steam_name}",
            fill="#ffedd5",
            anchor="w",
            font=("Consolas", 9, "bold"),
        )

    def _draw_orange_glass_menu(self) -> None:
        target = 1.0 if self.menu_open else 0.0
        self.anim += (target - self.anim) * 0.26
        if self.anim <= 0.02:
            return

        eased = 1.0 - ((1.0 - self.anim) ** 3)
        full_w = 720.0
        full_h = 475.0
        cur_w = max(14.0, full_w * eased)
        cur_h = max(14.0, full_h * (0.55 + 0.45 * eased))
        ox = 40.0 - (1.0 - eased) * 24.0
        oy = 36.0 - (1.0 - eased) * 20.0
        rx = ox + cur_w
        by = oy + cur_h
        orange = "#ff7b00"
        glow_edge = "#ff9e2c"

        if self.menu_glow_enabled:
            self.canvas.create_rectangle(ox - 6, oy - 6, rx + 6, by + 6, fill="", outline="#5c2800", width=2)
            self.canvas.create_rectangle(ox - 3, oy - 3, rx + 3, by + 3, fill="#120903", outline=glow_edge, width=2)
        self.canvas.create_rectangle(ox - 1, oy - 1, rx + 1, by + 1, fill="#160c05", outline=orange, width=2)
        self.canvas.create_rectangle(ox, oy, rx, by, fill="#1c1007", outline="#5c3111", width=1)

        if self.anim < 0.30:
            return

        self._draw_snow(ox + 2, oy + 2, max(10.0, cur_w - 4), max(10.0, cur_h - 4))

        self.canvas.create_text(
            ox + 14, oy + 17, text="LUNDATAK", fill="#ff9e2c", anchor="w", font=("Consolas", 11, "bold")
        )
        tabs = ["Visual", "Aimbot", "Misc"]
        tab_x = ox + 122.0
        tab_w = 82.0
        for idx, tname in enumerate(tabs):
            tx1 = tab_x + idx * tab_w
            tx2 = tx1 + tab_w
            if tx2 > rx - 14:
                break
            sel = self.active_tab == tname
            self.canvas.create_text(
                (tx1 + tx2) * 0.5, oy + 17,
                text=self._tr(tname),
                fill="#ffffff" if sel else "#fdba74",
                font=("Consolas", 9, "bold"),
            )
            if sel:
                self.canvas.create_line(tx1 + 8, oy + 31, tx2 - 8, oy + 31, fill=orange, width=2)
            self._hit_regions.append((tx1, oy + 4, tx2, oy + 32, f"tab:{tname}"))

        self.canvas.create_line(ox + 10, oy + 33, rx - 10, oy + 33, fill="#6b3710", width=1)

        area_x1 = ox + 14.0
        area_w = max(175.0, (rx - ox) * 0.50 - 16.0)
        right_x1 = area_x1 + area_w + 12.0
        right_w = max(145.0, rx - right_x1 - 14.0)
        col_top = oy + 40.0
        col_bot = by - 14.0
        if col_bot <= col_top + 45:
            return

        cy = col_top
        if self.active_tab == "Aimbot":
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("Aimbot Enable"), self.aim_enabled, orange, "toggle:aim")
            cy = self._draw_stepper_row(
                area_x1, cy, area_w, self._tr("Aim Target"), self.aim_targets[self.aim_target_idx], orange, "atarget:-", "atarget:+"
            )
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("Triggerbot"), self.triggerbot_enabled, orange, "toggle:trigger")
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("Bunnyhop"), self.bhop_enabled, orange, "toggle:bhop")
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("Team Check"), self.team_check, orange, "toggle:team")
            cy = self._draw_stepper_row(area_x1, cy, area_w, self._tr("Aim FOV"), f"{self.aim_fov_px}px", orange, "afov:-", "afov:+")
            cy = self._draw_stepper_row(area_x1, cy, area_w, self._tr("Smooth"), f"{self.aim_smooth}", orange, "smooth:-", "smooth:+")
        elif self.active_tab == "Misc":
            fps_val = self.fps_options[self.fps_idx]
            fps_txt = "INF" if fps_val == 0 else f"{fps_val}"
            cy = self._draw_stepper_row(area_x1, cy, area_w, self._tr("FPS Limiter"), fps_txt, orange, "fps:-", "fps:+")
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("Menu Glow"), self.menu_glow_enabled, orange, "toggle:menuglow")
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("OBS Bypass"), self.obs_bypass, orange, "toggle:obs")
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("Discord Bypass"), self.discord_bypass, orange, "toggle:disc")
            cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr("FOV Changer"), self.fov_enabled, orange, "toggle:fov")
            cy = self._draw_stepper_row(area_x1, cy, area_w, "FOV", f"{self.target_fov}", orange, "fov:-", "fov:+")
        else:
            rows = [
                ("ESP Box", self.box_enabled, "toggle:box"),
                ("3D Box", self.box3d_enabled, "toggle:box3d"),
                ("Box Glow", self.box_glow_enabled, "toggle:boxglow"),
                ("Skeleton ESP", self.skel_enabled, "toggle:skel"),
                ("Skeleton Glow", self.skel_glow_enabled, "toggle:skelglow"),
                ("Menu Glow", self.menu_glow_enabled, "toggle:menuglow"),
                ("Distance Line", self.line_enabled, "toggle:line"),
                ("Health Bar", self.hp_bar_enabled, "toggle:hp"),
                ("Player Name", self.name_enabled, "toggle:name"),
                ("Distance", self.dist_enabled, "toggle:dist"),
                ("Team Check", self.team_check, "toggle:team"),
                ("FOV Changer", self.fov_enabled, "toggle:fov"),
            ]
            for key_lbl, st_flag, act in rows:
                if cy + 22 > col_bot - 4:
                    break
                cy = self._draw_pill_toggle(area_x1, cy, area_w, self._tr(key_lbl), st_flag, orange, act)

        ry = col_top
        ry = self._draw_color_row(right_x1, ry, right_w, self._tr("Box Color"), self.box_color, "color:box")
        ry = self._draw_color_row(right_x1, ry, right_w, self._tr("Box Glow Col"), self.box_glow_color, "color:boxglow")
        ry = self._draw_color_row(right_x1, ry, right_w, self._tr("Skel Color"), self.skel_color, "color:skel")
        ry = self._draw_color_row(right_x1, ry, right_w, self._tr("Skel Glow Col"), self.skel_glow_color, "color:skelglow")
        ry = self._draw_color_row(right_x1, ry, right_w, self._tr("Line Color"), self.line_color, "color:line")

        aim_bind_txt = self._tr("Press Key...") if self.listening_bind == "aim" else f"{self._tr('Aim Bind')}: [{vk_label(self.aim_vk)}]"
        self.canvas.create_rectangle(
            right_x1, ry, right_x1 + right_w, ry + 22,
            fill="#331a08" if self.listening_bind == "aim" else "#241307",
            outline=orange, width=1,
        )
        self.canvas.create_text(
            right_x1 + right_w * 0.5, ry + 11, text=aim_bind_txt, fill="#ffffff", font=("Consolas", 8, "bold")
        )
        self._hit_regions.append((right_x1, ry, right_x1 + right_w, ry + 22, "bind:aim"))
        ry += 25.0

        trig_bind_txt = self._tr("Press Key...") if self.listening_bind == "trig" else f"{self._tr('Trig Bind')}: [{vk_label(self.trig_vk)}]"
        self.canvas.create_rectangle(
            right_x1, ry, right_x1 + right_w, ry + 22,
            fill="#331a08" if self.listening_bind == "trig" else "#241307",
            outline=orange, width=1,
        )
        self.canvas.create_text(
            right_x1 + right_w * 0.5, ry + 11, text=trig_bind_txt, fill="#ffffff", font=("Consolas", 8, "bold")
        )
        self._hit_regions.append((right_x1, ry, right_x1 + right_w, ry + 22, "bind:trig"))
        ry += 25.0

        self.canvas.create_rectangle(
            right_x1, ry, right_x1 + right_w, ry + 22,
            fill="#241307", outline="#fdba74", width=1
        )
        self.canvas.create_text(
            right_x1 + right_w * 0.5, ry + 11,
            text=self._tr("Reset Normal"), fill="#fdba74", font=("Consolas", 8, "bold")
        )
        self._hit_regions.append((right_x1, ry, right_x1 + right_w, ry + 22, "normalize"))
        ry += 27.0

        if col_bot - ry > 22:
            by_btn = col_bot - 22.0
            gap = 8.0
            bw = (right_w - gap) * 0.5
            for idx, (b_key, b_act, b_col) in enumerate(
                [("Save Config", "save", "#ff9e2c"), ("Load Config", "load", "#fdba74")]
            ):
                bx1 = right_x1 + idx * (bw + gap)
                bx2 = bx1 + bw
                self.canvas.create_rectangle(bx1, by_btn, bx2, by_btn + 22, fill="#241307", outline=b_col, width=1)
                self.canvas.create_text((bx1 + bx2) * 0.5, by_btn + 11, text=self._tr(b_key), fill=b_col, font=("Consolas", 8, "bold"))
                self._hit_regions.append((bx1, by_btn, bx2, by_btn + 22, b_act))

    def _draw_target_visuals(self, t: TargetInfo, cx: float, h: float) -> None:
        mid_x = (t.x1 + t.x2) * 0.5
        box_h = max(6.0, t.y2 - t.y1)

        if self.line_enabled:
            self.canvas.create_line(cx, float(h - 4), mid_x, t.y2, fill=self.line_color, width=1)

        if self.skel_enabled:
            hip_y = t.y1 + box_h * 0.56
            shoulder_y = t.ny + box_h * 0.05
            if self.skel_glow_enabled:
                self.canvas.create_line(t.hx, t.hy, t.nx, t.ny, fill=self.skel_glow_color, width=3)
                self.canvas.create_line(t.nx, t.ny, mid_x, hip_y, fill=self.skel_glow_color, width=3)
                self.canvas.create_line(t.x1 + 3, shoulder_y, t.x2 - 3, shoulder_y, fill=self.skel_glow_color, width=3)
                self.canvas.create_line(mid_x, hip_y, t.x1 + 4, t.y2, fill=self.skel_glow_color, width=3)
                self.canvas.create_line(mid_x, hip_y, t.x2 - 4, t.y2, fill=self.skel_glow_color, width=3)
            self.canvas.create_line(t.hx, t.hy, t.nx, t.ny, fill=self.skel_color, width=1)
            self.canvas.create_line(t.nx, t.ny, mid_x, hip_y, fill=self.skel_color, width=1)
            self.canvas.create_line(t.x1 + 3, shoulder_y, t.x2 - 3, shoulder_y, fill=self.skel_color, width=1)
            self.canvas.create_line(mid_x, hip_y, t.x1 + 4, t.y2, fill=self.skel_color, width=1)
            self.canvas.create_line(mid_x, hip_y, t.x2 - 4, t.y2, fill=self.skel_color, width=1)

        if self.box_glow_enabled and (self.box_enabled or self.box3d_enabled):
            if self.box_enabled:
                self.canvas.create_rectangle(
                    t.x1 - 2, t.y1 - 2, t.x2 + 2, t.y2 + 2, outline=self.box_glow_color, width=1
                )

        if self.box3d_enabled:
            for ex1, ey1, ex2, ey2 in t.box3d_edges:
                if self.box_glow_enabled:
                    self.canvas.create_line(ex1, ey1, ex2, ey2, fill=self.box_glow_color, width=3)
                self.canvas.create_line(ex1, ey1, ex2, ey2, fill=self.box_color, width=1)

        if self.box_enabled:
            self.canvas.create_rectangle(
                t.x1, t.y1, t.x2, t.y2, outline=self.box_color, width=self.box_thickness
            )

        parts: List[str] = []
        if self.name_enabled:
            parts.append(t.name)
        if self.dist_enabled and t.dist_m > 0:
            parts.append(f"{t.dist_m:.0f}m")
        if parts:
            self.canvas.create_text(
                t.x1, max(6.0, t.y1 - 13.0),
                text=" | ".join(parts),
                fill=self.box_color,
                anchor="nw",
                font=("Consolas", 8, "bold"),
            )

        if self.hp_bar_enabled:
            bx = t.x1 - 5.0
            ratio = max(0.0, min(1.0, t.hp / 100.0))
            fy1 = t.y2 - (t.y2 - t.y1) * ratio
            self.canvas.create_line(bx, t.y1, bx, t.y2, fill="#120903", width=4)
            self.canvas.create_line(bx, fy1, bx, t.y2, fill="#22ff88", width=2)

    def _loop(self) -> None:
        if not self.running:
            return
        t0 = time.perf_counter()
        try:
            _, _, w, h = self._sync_rect()
            if not self.hwnd:
                self.hwnd = self._resolve_hwnd()
                self._init_layered_window()
                self._apply_capture_bypass(force=True)

            if not self.mem.cs2_found or not self.mem.pid:
                self.mem.attach()

            self.mem.apply_fov(self.fov_enabled, self.target_fov)
            scan = self.mem.scan_entities(w, h)
            cx, cy = w * 0.5, h * 0.5

            self._run_bhop(scan.on_ground)
            aim_pt = self._run_aimbot(scan.targets, cx, cy, w, h)
            self._run_triggerbot(scan.targets, cx, cy)

            self.canvas.delete("all")
            self._hit_regions.clear()

            if self.aim_enabled and self.mem.cs2_found:
                r = float(self.aim_fov_px)
                self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r, outline="#ff7b00", width=1)

            if aim_pt:
                self.canvas.create_line(cx, cy, aim_pt[0], aim_pt[1], fill="#ffd166", width=1)

            if self.mem.cs2_found:
                for t in scan.targets:
                    if self.team_check and not t.is_enemy:
                        continue
                    self._draw_target_visuals(t, cx, h)

            self._draw_top_right_rgb_and_lang(w)
            self._draw_bottom_left_transparent_user(h)
            self._draw_orange_glass_menu()

            if time.time() < self._status_until and self._status_toast:
                self.canvas.create_text(
                    w * 0.5, float(h - 14),
                    text=self._status_toast,
                    fill="#ff9e2c",
                    anchor="center",
                    font=("Consolas", 8, "bold"),
                )
        except Exception:
            pass

        if self.running:
            fps_cap = self.fps_options[self.fps_idx]
            if fps_cap > 0:
                target_ms = 1000.0 / float(fps_cap)
                elapsed_ms = (time.perf_counter() - t0) * 1000.0
                delay_ms = max(1, int(round(target_ms - elapsed_ms)))
            else:
                delay_ms = 1
            self.root.after(delay_ms, self._loop)

    def run(self) -> None:
        try:
            self.root.mainloop()
        finally:
            self.running = False
            self.mem.close()


if __name__ == "__main__":
    ensure_admin()
    account_name = prompt_account_login()
    if not account_name:
        sys.exit(0)
    steam_name = detect_steam_profile()
    app = LundatakSuiteOverlay(CS2Memory("cs2.exe"), account_name=account_name, steam_name=steam_name)
    app.run()
