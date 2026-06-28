import math
import os
import random
import shutil
import time

GREEN = "\033[92m"
DARK = "\033[32m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
WHITE = "\033[97m"
DIM = "\033[2m"
BOLD = "\033[1m"
RESET = "\033[0m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"

GLYPHS = "01アイウエオカキクケコサシスセソABCDEFGHIJKLMNOPQRSTUVWXYZ#$%&@"
HEX = "0123456789ABCDEF"

COMMANDS = [
    "sudo nmap -sV --top-ports 1000 10.0.0.0/24",
    "openssl enc -aes-256-cbc -d -in vault.bin",
    "python exploit_sim.py --target ghost-node --dry-run",
    "ssh root@127.0.0.1 -p 2222",
    "grep -R TOKEN /var/log/shadow-cache",
    "hydra --simulation --threads 64 gateway.local",
    "tcpdump -i eth0 port 443 --visualize",
]

LOGS = [
    "handshake accepted",
    "decoy route spawned",
    "packet burst normalized",
    "firewall echo detected",
    "hash fragment matched",
    "kernel shadow clean",
    "ghost node moved",
    "session key rotated",
    "trace signature wiped",
    "honeypot skipped",
]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def term_size():
    size = shutil.get_terminal_size((118, 36))
    return max(92, size.columns), max(28, size.lines)


def paint(text, color):
    return f"{color}{text}{RESET}"


def strip_ansi_len(text):
    count = 0
    skip = False
    for ch in text:
        if ch == "\033":
            skip = True
        elif skip and ch == "m":
            skip = False
        elif not skip:
            count += 1
    return count


def fit(text, width):
    plain = strip_ansi_len(text)
    if plain <= width:
        return text + " " * (width - plain)
    visible = 0
    out = []
    skip = False
    for ch in text:
        if ch == "\033":
            skip = True
            out.append(ch)
        elif skip:
            out.append(ch)
            if ch == "m":
                skip = False
        elif visible < width - 1:
            out.append(ch)
            visible += 1
    return "".join(out) + ">" + RESET


def box(title, lines, width, height):
    width = max(18, width)
    height = max(4, height)
    title_text = f" {title} "
    top = paint("┌" + title_text + "─" * max(0, width - len(title_text) - 2) + "┐", DARK)
    bottom = paint("└" + "─" * (width - 2) + "┘", DARK)
    body = [top]
    for i in range(height - 2):
        content = lines[i] if i < len(lines) else ""
        body.append(paint("│", DARK) + fit(content, width - 2) + paint("│", DARK))
    body.append(bottom)
    return body


def bar(width, value, color=GREEN):
    value = max(0, min(1, value))
    filled = int(width * value)
    return paint("█" * filled, color) + paint("░" * (width - filled), DIM)


def fake_ip():
    return ".".join(str(random.randint(1, 254)) for _ in range(4))


def boot_sequence():
    w, _ = term_size()
    print(HIDE_CURSOR, end="")
    clear()
    logo = [
        "███╗   ██╗███████╗██╗  ██╗██╗   ██╗███████╗",
        "████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔════╝",
        "██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║███████╗",
        "██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║╚════██║",
        "██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝███████║",
        "╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝",
    ]
    print()
    for line in logo:
        print(paint(line.center(w), GREEN + BOLD))
        time.sleep(0.08)
    print()
    for step in [
        "mounting visual shell",
        "loading fake zero-day library",
        "generating decoy traffic",
        "starting matrix compositor",
        "warming up cube renderer",
    ]:
        print(paint("  [OK] ", GREEN + BOLD) + step)
        time.sleep(0.18)
    print()
    for i in range(101):
        if i % 4 == 0:
            print("\r" + paint("  BREACH SIMULATION ", CYAN) + bar(46, i / 100, CYAN) + f" {i:3d}%", end="")
            time.sleep(0.025)
    print("\n\n" + paint("  ACCESS GRANTED // CINEMATIC MODE ENABLED", GREEN + BOLD))
    time.sleep(0.8)


class CyberTerminal:
    def __init__(self):
        self.w, self.h = term_size()
        self.frame = 0
        self.logs = []
        self.command = random.choice(COMMANDS)
        self.command_pos = 0
        self.targets = [{"ip": fake_ip(), "state": "SCAN", "risk": random.random()} for _ in range(8)]
        self.drops = [random.randint(-self.h, 0) for _ in range(self.w)]
        self.speeds = [random.randint(1, 3) for _ in range(self.w)]

    def resize(self):
        w, h = term_size()
        if w != self.w or h != self.h:
            self.w, self.h = w, h
            self.drops = [random.randint(-self.h, 0) for _ in range(self.w)]
            self.speeds = [random.randint(1, 3) for _ in range(self.w)]

    def type_command(self, width):
        self.command_pos += 1
        if self.command_pos > len(self.command) + 26:
            self.command = random.choice(COMMANDS)
            self.command_pos = 0
        shown = self.command[: min(self.command_pos, len(self.command))]
        cursor = "█" if self.frame % 10 < 5 else " "
        return fit(paint("root@nexus:~$ ", GREEN + BOLD) + paint(shown + cursor, WHITE), width)

    def matrix_lines(self, width, height):
        lines = []
        for row in range(height):
            chars = []
            for x in range(width):
                if row == 0:
                    self.drops[x] += self.speeds[x]
                    if self.drops[x] - 12 > height:
                        self.drops[x] = random.randint(-height, 0)
                        self.speeds[x] = random.randint(1, 3)
                head = self.drops[x]
                if row == head:
                    chars.append(paint(random.choice(GLYPHS), WHITE + BOLD))
                elif head - 12 < row < head:
                    chars.append(paint(random.choice(GLYPHS), GREEN if random.random() > 0.12 else CYAN))
                else:
                    chars.append(" ")
            lines.append("".join(chars))
        return lines

    def cube_lines(self, width, height):
        canvas = [[" " for _ in range(width)] for _ in range(height)]
        angle = self.frame * 0.06
        points = []
        base = [
            (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
            (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)
        ]
        for x, y, z in base:
            xr = x * math.cos(angle) - z * math.sin(angle)
            zr = x * math.sin(angle) + z * math.cos(angle)
            yr = y * math.cos(angle * 0.7) - zr * math.sin(angle * 0.7)
            scale = min(width, height * 2) * 0.22
            px = int(width / 2 + xr * scale)
            py = int(height / 2 + yr * scale * 0.55)
            points.append((px, py))
        edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
        for a, b in edges:
            self.draw_line(canvas, points[a], points[b], "▓")
        for x, y in points:
            if 0 <= x < width and 0 <= y < height:
                canvas[y][x] = "◆"
        return [paint("".join(row), CYAN) for row in canvas]

    @staticmethod
    def draw_line(canvas, p1, p2, ch):
        x1, y1 = p1
        x2, y2 = p2
        steps = max(abs(x2 - x1), abs(y2 - y1), 1)
        for i in range(steps + 1):
            t = i / steps
            x = int(x1 + (x2 - x1) * t)
            y = int(y1 + (y2 - y1) * t)
            if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
                canvas[y][x] = ch

    def target_lines(self, width, height):
        states = ["OPEN", "CLOSED", "FILTER", "GHOST", "TRACE"]
        if self.frame % 8 == 0:
            target = random.choice(self.targets)
            target["state"] = random.choice(states)
            target["risk"] = random.random()
        lines = []
        for t in self.targets[:height]:
            state_color = GREEN if t["state"] == "OPEN" else RED if t["state"] == "CLOSED" else YELLOW
            risk = bar(max(5, width - 25), t["risk"], RED if t["risk"] > 0.7 else YELLOW if t["risk"] > 0.4 else GREEN)
            lines.append(f"{paint(t['ip'], CYAN)} {paint(t['state'].ljust(6), state_color)} {risk}")
        return lines

    def hex_lines(self, width, height):
        lines = []
        for i in range(height):
            addr = f"0x{(self.frame * 16 + i * 32) % 65536:04X}"
            dump = " ".join(random.choice(HEX) + random.choice(HEX) for _ in range(max(4, (width - 10) // 3)))
            lines.append(paint(addr, YELLOW) + " " + paint(dump[: width - 7], DARK))
        return lines

    def log_lines(self, width, height):
        if self.frame % 4 == 0:
            stamp = time.strftime("%H:%M:%S")
            level = random.choice(["AUTH", "SCAN", "WARN", "NODE", "ROOT"])
            msg = random.choice(LOGS)
            self.logs.append(f"[{stamp}] {level:<4} {msg}")
            self.logs = self.logs[-height:]
        output = []
        for line in self.logs[-height:]:
            output.append(paint(line, RED if "WARN" in line else GREEN))
        return output

    def render(self):
        self.resize()
        self.frame += 1
        clear()
        top_h = max(11, self.h // 2 - 3)
        bottom_h = self.h - top_h - 6
        left_w = max(34, self.w // 3)
        mid_w = max(28, self.w // 3)
        right_w = self.w - left_w - mid_w

        title = " NEXUS-9 // MOVIE HACKER TERMINAL "
        print(paint(title.ljust(self.w, "═"), GREEN + BOLD))
        print(self.type_command(self.w))
        print(paint("─" * self.w, DARK))

        left_box = box("TARGET MAP", self.target_lines(left_w - 2, top_h - 2), left_w, top_h)
        mid_box = box("ROTATING CIPHER CUBE", self.cube_lines(mid_w - 2, top_h - 2), mid_w, top_h)
        right_box = box("MATRIX RAIN", self.matrix_lines(max(1, right_w - 2), top_h - 2), right_w, top_h)
        for a, b, c in zip(left_box, mid_box, right_box):
            print(a + b + c)

        hex_w = self.w // 2
        log_w = self.w - hex_w
        hex_box = box("MEMORY HEX DUMP", self.hex_lines(hex_w - 2, bottom_h - 2), hex_w, bottom_h)
        log_box = box("EVENT LOG", self.log_lines(log_w - 2, bottom_h - 2), log_w, bottom_h)
        for a, b in zip(hex_box, log_box):
            print(a + b)

        scan = (self.frame % self.w)
        footer = [" "] * self.w
        for i in range(max(0, scan - 8), min(self.w, scan + 8)):
            footer[i] = "▓"
        print(paint("".join(footer), CYAN))
        print(paint(" CTRL+C EXIT | PURE VISUAL SIMULATION | NO REAL HACKING ".center(self.w, "═"), YELLOW + BOLD))

    def run(self):
        while True:
            self.render()
            time.sleep(0.055)


try:
    boot_sequence()
    CyberTerminal().run()
except KeyboardInterrupt:
    clear()
    print(SHOW_CURSOR + paint("SESSION CLOSED. TERMINAL RESTORED.", GREEN + BOLD))
except Exception:
    print(SHOW_CURSOR, end="")
    raise
