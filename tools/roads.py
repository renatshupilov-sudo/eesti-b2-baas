#!/usr/bin/env python3
"""Teeilmajaamad (balticroads.net) → roads.json для сайта погоды.

Сайт balticroads.net не разрешает читать данные из браузера (нет CORS), поэтому
GitHub Actions раз в 15 минут собирает данные всех эстонских дорожных станций
(4 запроса) и кладёт JSON в ветку roads-data; сайт читает его через raw.githubusercontent.com.

Запуск: python3 tools/roads.py out/roads.json
Только стандартная библиотека Python.
"""
import json
import re
import sys
import time
import urllib.request

BASE = "https://www.balticroads.net/"
UA = "eesti-ilm-r/1.0 (+https://renatshupilov-sudo.github.io/eesti-b2-baas/weather/)"
GROUP_EE_ROADS = 17
# параметры карты balticroads: 1 — воздух, 2 — дорога, 11 — состояние дороги, 4 — тип осадков
TYPES = {"air": 1, "road": 2, "status": 11, "ptype": 4}
# цвет-флаг станции (последняя колонка) → предупреждение (по легенде balticroads)
WARN = {
    "#FE0904": "cold_rain",          # холодный дождь — гололёд
    "#FC9634": "cold_old_precip",    # старые осадки на холодной дороге
    "#6666FF": "cold_wet_surface",   # мокрая холодная дорога
    "#ABABAB": "stale",              # данные старше 2 часов
    "#94CA94": "stale",              # данные старше 1 часа
    "#64FE04": "ok",
}
# Опорные точки для перевода пикселей карты balticroads в координаты (только Эстония)
KNOWN = {
    "Jõhvi": (59.359, 27.413), "N-Jõesuu": (59.456, 28.043), "Ikla": (57.877, 24.372),
    "Emmaste": (58.700, 22.600), "Häädemeeste": (58.077, 24.497), "Jüri": (59.358, 24.892),
    "Kanepi": (57.986, 26.756), "Kadrina": (59.334, 26.143), "Aegviidu": (59.287, 25.613),
    "Audru": (58.411, 24.369), "Adavere": (58.705, 25.889), "Haljala 1": (59.432, 26.264),
    "Jõgeva": (58.746, 26.395),
}


def fetch(url, post=False, tries=4):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, method="POST" if post else "GET", headers={"User-Agent": UA}, data=b"" if post else None)
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # сеть иногда рвётся — повторяем
            last = e
            time.sleep(3 * (i + 1))
    raise last


def stations_from_index(html):
    """Список станций зашит в страницу: id, имя, x, y, zoom, камера."""
    out = {}
    for line in html.split("\n"):
        r = line.split("\t")
        if len(r) == 6 and r[0].strip().isdigit() and r[2].isdigit() and r[3].isdigit():
            out[r[0].strip()] = {"name": r[1], "x": int(r[2]), "y": int(r[3]), "camera": r[5].strip() == "1"}
    return out


def solve3(A, b):
    """Решение 3×3 (метод Крамера) для аффинного преобразования."""
    def det(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    d = det(A)
    res = []
    for k in range(3):
        m = [row[:] for row in A]
        for i in range(3):
            m[i][k] = b[i]
        res.append(det(m) / d)
    return res


def fit_affine(st):
    """Метод наименьших квадратов: lat/lon = a + b·x + c·y по опорным станциям."""
    pts = [(st_by_name[n]["x"] / 1000, st_by_name[n]["y"] / 1000, ll) for n, ll in KNOWN.items()
           for st_by_name in [{v["name"]: v for v in st.values()}] if n in st_by_name]
    if len(pts) < 4:
        raise RuntimeError("мало опорных точек")
    coefs = []
    for k in (0, 1):
        AtA = [[0.0] * 3 for _ in range(3)]
        Atb = [0.0] * 3
        for x, y, ll in pts:
            f = (1.0, x, y)
            for i in range(3):
                Atb[i] += f[i] * ll[k]
                for j in range(3):
                    AtA[i][j] += f[i] * f[j]
        coefs.append(solve3(AtA, Atb))
    return lambda x, y: tuple(round(c[0] + c[1] * x / 1000 + c[2] * y / 1000, 4) for c in coefs)


def clean(v):
    v = (v or "").replace("&nbsp;", "").strip()
    return v or None


def num(v):
    try:
        return float(v.replace(",", "."))
    except (ValueError, AttributeError):
        return None


def main(out):
    html = fetch(BASE)
    st = stations_from_index(html)
    to_ll = fit_affine(st)
    data = {}
    for key, t in TYPES.items():
        txt = fetch(f"{BASE}?getmapdata=1&mapdatatype={t}&stationgroups={GROUP_EE_ROADS}"
                    "&maplasttime=0&maptime=0&maptimegap=0&maptimepos=0&mapstation=0", post=True)
        for line in txt.split("\n"):
            r = line.split("\t")
            if len(r) == 6 and r[0].strip().isdigit():
                sid = r[0].strip()
                d = data.setdefault(sid, {})
                d[key] = clean(r[1])
                if clean(r[2]):
                    d["time"] = r[2].strip()
                if key == "road":
                    d["warn"] = WARN.get(r[5].strip().upper(), None)
    stations = []
    for sid, d in data.items():
        s = st.get(sid)
        if not s:
            continue
        lat, lon = to_ll(s["x"], s["y"])
        stations.append({
            "id": int(sid), "name": s["name"], "lat": lat, "lon": lon, "camera": s["camera"],
            "air": num(d.get("air")), "road": num(d.get("road")), "status": d.get("status"),
            "ptype": d.get("ptype"), "time": d.get("time"), "warn": d.get("warn"),
        })
    # камеры: имя последнего снимка есть только в данных станции — по запросу на станцию, с паузой
    for s in stations:
        if not s["camera"]:
            continue
        try:
            first = fetch(f"{BASE}?getstationdata=1&mapstation={s['id']}&maptime=0", post=True, tries=2).split("\n")[0].split("\t")
            if len(first) >= 4 and first[2].strip().endswith(".jpg") and not first[2].startswith("http"):
                s["pic"] = first[2].strip()
                s["pictime"] = first[3].strip() or None
        except Exception as e:
            print("pic", s["id"], e)
        time.sleep(0.4)
    stations.sort(key=lambda x: x["name"])
    res = {"updated": int(time.time()), "source": "balticroads.net (Transpordiamet)", "stations": stations}
    with open(out, "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, separators=(",", ":"))
    print(f"stations: {len(stations)}; with road temp: {sum(1 for s in stations if s['road'] is not None)}; "
          f"camera pics: {sum(1 for s in stations if s.get('pic'))}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "roads.json")
