from __future__ import annotations

import math
import pathlib
from typing import Iterable

import cv2
import numpy as np
from PIL import Image, ImageDraw

BASE_DIR = pathlib.Path(__file__).resolve().parent
INPUT = BASE_DIR / "originals" / "hd5"
OUT_DIR = BASE_DIR / "stickers"
SCRATCH_DIR = BASE_DIR / "boards"

SRC_GPT_LIMIT = INPUT / "gpt-limit.jpg"
SRC_WHIP = [
    INPUT / "whip-f1.jpg",
    INPUT / "whip-f2.jpg",
    INPUT / "whip-f3.jpg",
]
SRC_SPIN_ASTRA = INPUT / "spin-astra.jpg"
SRC_SPIN_HAJIMI = INPUT / "spin-hajimi.jpg"


def chroma_cutout(path: pathlib.Path) -> Image.Image:
    """Cut out flat neon-green (#00FF00) background + interior green pockets with clean white edge despill."""
    rgb = np.array(Image.open(path).convert("RGB"), dtype=np.uint8)
    h, w, _ = rgb.shape
    rf = rgb[:, :, 0].astype(np.float32)
    gf = rgb[:, :, 1].astype(np.float32)
    bf = rgb[:, :, 2].astype(np.float32)

    rb_max = np.maximum(rf, bf)
    g_excess = gf - rb_max

    # 1. Border-connected main green screen
    cand_outer = ((gf > 125) & (g_excess > 32)).astype(np.uint8)
    num_labels, labels = cv2.connectedComponents(cand_outer, connectivity=4)
    border_labels = set()
    border_labels.update(labels[0, :].tolist())
    border_labels.update(labels[h - 1, :].tolist())
    border_labels.update(labels[:, 0].tolist())
    border_labels.update(labels[:, w - 1].tolist())
    border_labels.discard(0)
    outer_bg = np.isin(labels, list(border_labels))

    # 2. Enclosed strong pure-green pockets (arm/hair/whip gaps)
    interior_bg = (gf > 145) & (g_excess > 48)
    bg_mask = outer_bg | interior_bg

    # Slight cleanup: dilate background mask by 1px only where pixels are visibly green-tinted
    bg_u8 = bg_mask.astype(np.uint8)
    kernel_1 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    kernel_3 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    dil_1 = cv2.dilate(bg_u8, kernel_1, iterations=1).astype(bool)
    dil_3 = cv2.dilate(bg_u8, kernel_3, iterations=1).astype(bool)

    alpha = np.where(bg_mask, 0.0, 255.0).astype(np.float32)

    # Edge feather band: any pixel right next to green background with green excess gets feathered & despilled
    edge_band = dil_3 & (~bg_mask)
    inner_edge = dil_1 & (~bg_mask)

    # Remove stubborn 1px JPEG fringe on inner edge where green still clearly dominates
    hard_fringe = inner_edge & (g_excess > 24)
    alpha[hard_fringe] = 0.0

    soft_t = np.clip((g_excess - 8.0) / 28.0, 0.0, 1.0)
    edge_update = edge_band & (~hard_fringe) & (g_excess > 8.0)
    alpha[edge_update] = np.minimum(alpha[edge_update], 255.0 * (1.0 - soft_t[edge_update]))

    # Green despill on the entire 3px border band so white die-cut outline never looks lime/mint
    rf_out = rf.copy()
    gf_out = gf.copy()
    bf_out = bf.copy()

    despill_zone = edge_band & (g_excess > 2.0)
    gf_out[despill_zone] = rb_max[despill_zone]
    # Lift slightly greenish-white sticker border pixels cleanly toward pure white to avoid gray fringe
    white_border = despill_zone & (rb_max > 195) & (np.abs(rf - bf) < 30)
    rf_out[white_border] = np.minimum(255.0, rf_out[white_border] + 18.0)
    gf_out[white_border] = np.minimum(255.0, gf_out[white_border] + 18.0)
    bf_out[white_border] = np.minimum(255.0, bf_out[white_border] + 18.0)

    # Smooth tiny alpha jaggies with light Gaussian ONLY in edge_band
    alpha_blur = cv2.GaussianBlur(alpha, (3, 3), 0.7)
    alpha_final = np.where(dil_3, alpha_blur, alpha)
    alpha_final = np.clip(alpha_final, 0.0, 255.0)
    alpha_final[bg_mask] = 0.0
    alpha_final[alpha_final < 12.0] = 0.0

    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[:, :, 0] = np.clip(rf_out, 0, 255).astype(np.uint8)
    rgba[:, :, 1] = np.clip(gf_out, 0, 255).astype(np.uint8)
    rgba[:, :, 2] = np.clip(bf_out, 0, 255).astype(np.uint8)
    rgba[:, :, 3] = alpha_final.astype(np.uint8)
    # Zero RGB on fully transparent pixels for clean WebP encoding
    rgba[rgba[:, :, 3] == 0] = 0

    return Image.fromarray(rgba, mode="RGBA")


def tight_bbox(im: Image.Image, alpha_thresh: int = 20) -> tuple[int, int, int, int]:
    arr = np.array(im.getchannel("A"))
    ys, xs = np.where(arr >= alpha_thresh)
    if len(xs) == 0:
        return (0, 0, im.width, im.height)
    return (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)


def union_bbox(bboxes: Iterable[tuple[int, int, int, int]]) -> tuple[int, int, int, int]:
    bbs = list(bboxes)
    return (
        min(b[0] for b in bbs),
        min(b[1] for b in bbs),
        max(b[2] for b in bbs),
        max(b[3] for b in bbs),
    )


def fit_bbox_to_canvas(
    im: Image.Image,
    bbox: tuple[int, int, int, int],
    canvas_size: int,
    margin_ratio: float = 0.045,
) -> Image.Image:
    crop = im.crop(bbox)
    cw, ch = crop.size
    max_dim = max(1, int(round(canvas_size * (1.0 - 2.0 * margin_ratio))))
    scale = min(max_dim / cw, max_dim / ch)
    nw = max(1, int(round(cw * scale)))
    nh = max(1, int(round(ch * scale)))
    resized = crop.resize((nw, nh), Image.Resampling.LANCZOS)
    out = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    px = (canvas_size - nw) // 2
    py = (canvas_size - nh) // 2
    out.alpha_composite(resized, (px, py))
    return out


def save_transparent_webp(
    frames: list[Image.Image], durations: list[int], out_path: pathlib.Path
) -> None:
    frames[0].save(
        out_path,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        quality=92,
        method=6,
        background=(0, 0, 0, 0),
    )


def save_transparent_gif(
    frames: list[Image.Image], durations: list[int], out_path: pathlib.Path
) -> None:
    """Build one shared 255-color palette across all frames, index 255 reserved for transparency."""
    w, h = frames[0].size
    # Sample sheet of all frames flattened over white just for palette estimation (masked later)
    opaque_pixels = []
    for fr in frames:
        arr = np.array(fr, dtype=np.uint8)
        mask = arr[:, :, 3] >= 128
        if np.any(mask):
            opaque_pixels.append(arr[mask][:, :3])
    all_rgb = np.concatenate(opaque_pixels, axis=0)
    # Cap sample size so MEDIANCUT is fast and balanced
    if len(all_rgb) > 200_000:
        idx = np.linspace(0, len(all_rgb) - 1, 200_000, dtype=np.int64)
        all_rgb = all_rgb[idx]
    side = int(math.ceil(math.sqrt(len(all_rgb))))
    pad = np.zeros((side * side, 3), dtype=np.uint8)
    pad[: len(all_rgb)] = all_rgb
    sample_img = Image.fromarray(pad.reshape((side, side, 3)), mode="RGB")
    pal_img = sample_img.quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    raw_pal = pal_img.getpalette()[: 255 * 3]
    if len(raw_pal) < 255 * 3:
        raw_pal += [0] * (255 * 3 - len(raw_pal))
    full_pal = raw_pal + [0, 0, 0]  # Index 255 = transparent key

    pal_ref = Image.new("P", (1, 1))
    pal_ref.putpalette(full_pal)

    gif_frames: list[Image.Image] = []
    for fr in frames:
        arr = np.array(fr, dtype=np.uint8)
        alpha = arr[:, :, 3]
        rgb_img = Image.fromarray(arr[:, :, :3], mode="RGB")
        q = rgb_img.quantize(palette=pal_ref, dither=Image.Dither.NONE)
        q_arr = np.array(q, dtype=np.uint8)
        q_arr[q_arr == 255] = 254  # never collide with transparent index
        q_arr[alpha < 128] = 255
        gf = Image.fromarray(q_arr, mode="P")
        gf.putpalette(full_pal)
        gf.info["transparency"] = 255
        gf.info["disposal"] = 2
        gif_frames.append(gf)

    gif_frames[0].save(
        out_path,
        format="GIF",
        save_all=True,
        append_images=gif_frames[1:],
        duration=durations,
        loop=0,
        transparency=255,
        disposal=2,
        optimize=False,
    )


def draw_paper_sheet(
    layer: Image.Image,
    cx: float,
    cy: float,
    angle_deg: float,
    w: int = 34,
    h: int = 44,
    alpha: int = 245,
) -> None:
    pw, ph = w + 12, h + 12
    card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    x0, y0 = 6, 6
    x1, y1 = 6 + w, 6 + h
    # White rounded sheet with crisp dark-brown-purple outline & tiny text lines
    d.rounded_rectangle([x0, y0, x1, y1], radius=4, fill=(255, 253, 255, alpha), outline=(66, 48, 84, alpha), width=3)
    line_col = (145, 130, 175, alpha)
    for idx in range(4):
        ly = y0 + 10 + idx * 8
        lw = w - 12 if idx < 3 else (w - 18)
        d.line([x0 + 6, ly, x0 + 6 + lw, ly], fill=line_col, width=3)
    rot = card.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=True)
    layer.alpha_composite(rot, (int(round(cx - rot.width / 2)), int(round(cy - rot.height / 2))))


def draw_starburst(
    layer: Image.Image,
    cx: float,
    cy: float,
    r_outer: float,
    r_inner: float,
    points: int = 8,
    phase_deg: float = 0.0,
) -> None:
    d = ImageDraw.Draw(layer)
    outer_pts = []
    inner_pts = []
    for i in range(points * 2):
        ang = math.radians(phase_deg + i * (180.0 / points))
        ro = r_outer if i % 2 == 0 else r_inner
        ri = (r_outer * 0.62) if i % 2 == 0 else (r_inner * 0.55)
        outer_pts.append((cx + ro * math.cos(ang), cy + ro * math.sin(ang)))
        inner_pts.append((cx + ri * math.cos(ang), cy + ri * math.sin(ang)))
    # Crisp dark outline + bright amber-yellow + hot white core
    d.polygon(outer_pts, fill=(255, 224, 72, 255), outline=(120, 62, 26, 255))
    d.line(outer_pts + [outer_pts[0]], fill=(120, 62, 26, 255), width=4)
    d.polygon(inner_pts, fill=(255, 252, 215, 255))


def draw_spin_rings(
    layer: Image.Image, cx: float, cy: float, frame_idx: int, total_frames: int
) -> None:
    d = ImageDraw.Draw(layer)
    phase = (frame_idx / total_frames) * 360.0
    # Lower horizontal swirl ellipse under the spinning top
    rx1, ry1 = 152, 50
    rx2, ry2 = 122, 38
    cy_base = cy + 92
    for offset, col, width in (
        (0, (132, 188, 255, 195), 9),
        (160, (255, 212, 110, 210), 8),
        (250, (186, 152, 255, 175), 6),
    ):
        start = (phase * 2.0 + offset) % 360.0
        end = start + 115.0
        bbox = [cx - rx1, cy_base - ry1, cx + rx1, cy_base + ry1]
        d.arc(bbox, start=start, end=end, fill=col, width=width)
    for offset, col, width in (
        (45, (255, 232, 130, 180), 7),
        (215, (150, 212, 255, 180), 6),
    ):
        start = (phase * 2.0 + offset) % 360.0
        end = start + 95.0
        bbox = [cx - rx2, cy_base - ry2, cx + rx2, cy_base + ry2]
        d.arc(bbox, start=start, end=end, fill=col, width=width)

    # Mid-air radial speed arcs around the spinning top
    for rad, off, span, col, width in (
        (168, 20, 58, (186, 224, 255, 195), 7),
        (168, 200, 62, (255, 216, 128, 195), 7),
        (184, 110, 42, (215, 186, 255, 170), 5),
        (184, 290, 42, (255, 236, 168, 170), 5),
    ):
        start = (phase + off) % 360.0
        end = start + span
        bbox = [cx - rad, cy - rad, cx + rad, cy + rad]
        d.arc(bbox, start=start, end=end, fill=col, width=width)


def build_spin_frames() -> list[Image.Image]:
    """2x supersampled 640x640 -> 320x320, 12-frame silky spinning top + whip-swinging Hajimi."""
    astra_raw = chroma_cutout(SRC_SPIN_ASTRA)
    hajimi_raw = chroma_cutout(SRC_SPIN_HAJIMI)

    astra_crop = astra_raw.crop(tight_bbox(astra_raw))
    aw, ah = astra_crop.size
    a_scale = 252.0 / max(aw, ah)
    astra_spr = astra_crop.resize(
        (int(round(aw * a_scale)), int(round(ah * a_scale))), Image.Resampling.LANCZOS
    )

    hajimi_crop = hajimi_raw.crop(tight_bbox(hajimi_raw))
    hw, hh = hajimi_crop.size
    h_scale = 398.0 / hh
    hajimi_spr = hajimi_crop.resize(
        (int(round(hw * h_scale)), int(round(hh * h_scale))), Image.Resampling.LANCZOS
    )

    # Locate bottom-center of Hajimi's feet in sprite space
    h_arr = np.array(hajimi_spr.getchannel("A"))
    bot_ys = np.where(h_arr >= 32)[0]
    y_bot = int(bot_ys.max())
    foot_xs = np.where(h_arr[max(0, y_bot - 18) : y_bot + 1, :] >= 32)[1]
    x_foot = float(foot_xs.mean()) if len(foot_xs) else hajimi_spr.width * 0.5

    # Pivot canvas (640x640): Hajimi anchored at bottom-right; Astra spinning on the left
    S = 640
    foot_anchor = (478.0, 586.0)
    astra_base = (212.0, 358.0)

    # Build a slightly padded sprite centered on Hajimi's feet so rotation pivots cleanly at her boots
    pad = max(int(x_foot), hajimi_spr.width - int(x_foot), int(y_bot), hajimi_spr.height - int(y_bot)) + 40
    hajimi_piv = Image.new("RGBA", (pad * 2, pad * 2), (0, 0, 0, 0))
    hajimi_piv.alpha_composite(hajimi_spr, (pad - int(round(x_foot)), pad - y_bot))

    angles = [-4.0, -6.5, 2.0, 8.5, 5.0, 0.0, -4.0, -6.5, 2.0, 8.5, 5.0, 0.0]
    bounces = [0, -6, 4, 10, 4, -2, 0, -6, 4, 10, 4, -2]
    total = 12

    out_frames: list[Image.Image] = []
    for k in range(total):
        canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))

        # Wobbling spinning top center
        wob_x = 6.0 * math.sin(2.0 * math.pi * k / total)
        wob_y = 7.0 * math.cos(4.0 * math.pi * k / total)
        acx = astra_base[0] + wob_x
        acy = astra_base[1] + wob_y

        # Layer 1: swirling rings behind spinning Astra
        draw_spin_rings(canvas, acx, acy, k, total)

        # Layer 2: back-orbiting paper sheet(s) — wide elliptical ring so sheets frame Astra without blocking her eyes
        papers = []
        for idx in range(3):
            theta = (k / total) * 2.0 * math.pi + idx * (2.0 * math.pi / 3.0)
            px = acx + 158.0 * math.cos(theta)
            py = acy + 82.0 * math.sin(theta) + 40.0
            p_ang = math.degrees(theta) * 0.7 + idx * 35.0
            papers.append((math.sin(theta), px, py, p_ang))
        for depth, px, py, p_ang in papers:
            if depth < 0:
                draw_paper_sheet(canvas, px, py, p_ang, w=28, h=36)

        # Layer 3: spinning Astra ball (30 deg per frame -> full 360 deg loop!)
        rot_astra = astra_spr.rotate(k * 30.0, resample=Image.Resampling.BICUBIC, expand=True)
        canvas.alpha_composite(
            rot_astra,
            (int(round(acx - rot_astra.width / 2)), int(round(acy - rot_astra.height / 2))),
        )

        # Layer 4: front-orbiting paper sheets (orbiting across her lower half so her dizzy face stays visible)
        for depth, px, py, p_ang in papers:
            if depth >= 0:
                draw_paper_sheet(canvas, px, py, p_ang, w=30, h=38)

        # Layer 5: elastic-swinging Hajimi supervisor on right
        ang = angles[k]
        # Subtle squash-stretch bounce on whip strike
        sx = 1.03 if k in (3, 9) else (0.98 if k in (1, 7) else 1.0)
        sy = 0.96 if k in (3, 9) else (1.03 if k in (1, 7) else 1.0)
        sw = max(1, int(round(hajimi_piv.width * sx)))
        sh = max(1, int(round(hajimi_piv.height * sy)))
        stretched = hajimi_piv.resize((sw, sh), Image.Resampling.LANCZOS)
        rot_h = stretched.rotate(ang, resample=Image.Resampling.BICUBIC, expand=False)
        hx = int(round(foot_anchor[0] - rot_h.width / 2))
        hy = int(round(foot_anchor[1] + bounces[k] - rot_h.height / 2))
        canvas.alpha_composite(rot_h, (hx, hy))

        # Layer 6: whip crack motion arc & yellow comic starburst cleanly placed between whip tip and Astra
        if k in (3, 4, 9, 10):
            d = ImageDraw.Draw(canvas)
            is_peak = k in (3, 9)
            bx = acx + 102.0
            by = acy - 68.0 + (0 if is_peak else 12)
            # Crisp dynamic curved swoosh tucked tightly along the left edge of the whip coil
            arc_box = [bx - 48, by - 58, bx + 56, by + 58]
            d.arc(arc_box, start=205 if is_peak else 218, end=318 if is_peak else 305, fill=(255, 224, 72, 230), width=8 if is_peak else 5)
            d.arc([arc_box[0] + 8, arc_box[1] + 8, arc_box[2] - 8, arc_box[3] - 8], start=212, end=306, fill=(255, 250, 210, 210), width=4)
            draw_starburst(
                canvas,
                bx,
                by,
                r_outer=36.0 if is_peak else 23.0,
                r_inner=15.0 if is_peak else 9.0,
                points=8,
                phase_deg=15.0 if is_peak else 36.0,
            )

        out_frames.append(canvas.resize((320, 320), Image.Resampling.LANCZOS))
    return out_frames


def make_checkerboard(w: int, h: int, cell: int = 16) -> Image.Image:
    ys, xs = np.indices((h, w))
    grid = ((xs // cell) + (ys // cell)) % 2
    arr = np.where(grid[:, :, None] == 0, 232, 198).astype(np.uint8)
    rgb = np.repeat(arr, 3, axis=2)
    alpha = np.full((h, w, 1), 255, dtype=np.uint8)
    return Image.fromarray(np.concatenate([rgb, alpha], axis=2), mode="RGBA")


def build_contact_sheet(
    gpt_limit_320: Image.Image,
    whip_320: list[Image.Image],
    spin_320: list[Image.Image],
    out_path: pathlib.Path,
) -> None:
    tile = 320
    pad = 16
    cols = 4
    rows = 3
    W = cols * tile + (cols + 1) * pad
    H = rows * tile + (rows + 1) * pad
    sheet = Image.new("RGBA", (W, H), (30, 32, 42, 255))
    d = ImageDraw.Draw(sheet)

    top_items = [
        ("gpt-limit (320)", gpt_limit_320),
        ("whip f1 (windup)", whip_320[0]),
        ("whip f2 (impact)", whip_320[1]),
        ("whip f3 (rebound)", whip_320[2]),
    ]
    mid_items = [
        ("spin f0 (0 deg)", spin_320[0]),
        ("spin f3 (90 deg + hit)", spin_320[3]),
        ("spin f6 (180 deg)", spin_320[6]),
        ("spin f9 (270 deg + hit)", spin_320[9]),
    ]
    dark_items = [
        ("DARK: gpt-limit", gpt_limit_320),
        ("DARK: whip f2", whip_320[1]),
        ("DARK: spin f3", spin_320[3]),
        ("DARK: spin f9", spin_320[9]),
    ]

    for r_idx, (row_items, is_dark) in enumerate(
        [(top_items, False), (mid_items, False), (dark_items, True)]
    ):
        for c_idx, (label, img) in enumerate(row_items):
            x = pad + c_idx * (tile + pad)
            y = pad + r_idx * (tile + pad)
            bg = (
                Image.new("RGBA", (tile, tile), (24, 24, 38, 255))
                if is_dark
                else make_checkerboard(tile, tile, 16)
            )
            bg.alpha_composite(img)
            sheet.alpha_composite(bg, (x, y))
            d.rectangle([x, y, x + tile - 1, y + tile - 1], outline=(110, 115, 138, 255), width=2)
            d.rectangle([x + 4, y + 4, x + 190, y + 26], fill=(15, 18, 28, 200))
            d.text((x + 10, y + 8), label, fill=(255, 255, 255, 255))

    sheet.convert("RGB").save(out_path, format="PNG")


def verify_artifact(path: pathlib.Path, *, animated: bool = False, expect_frames: int | None = None) -> None:
    assert path.exists() and path.stat().st_size > 0, f"Missing or empty: {path}"
    with Image.open(path) as im:
        size = im.size
        mode = im.mode
        is_anim = bool(getattr(im, "is_animated", False))
        n_frames = int(getattr(im, "n_frames", 1))
        rgba0 = im.convert("RGBA")
        corners = [
            rgba0.getpixel((0, 0))[3],
            rgba0.getpixel((size[0] - 1, 0))[3],
            rgba0.getpixel((0, size[1] - 1))[3],
            rgba0.getpixel((size[0] - 1, size[1] - 1))[3],
        ]
        # Count remaining pure-neon-green pixels (sanity check for missed background)
        arr = np.array(rgba0, dtype=np.int16)
        opaque = arr[:, :, 3] > 20
        green_leak = int(np.sum(opaque & (arr[:, :, 1] > 165) & ((arr[:, :, 1] - np.maximum(arr[:, :, 0], arr[:, :, 2])) > 65)))
    if animated:
        assert is_anim, f"Expected animated image: {path}"
        if expect_frames is not None:
            assert n_frames == expect_frames, f"Expected {expect_frames} frames, got {n_frames}: {path}"
    assert max(corners) == 0, f"Non-transparent corner pixels {corners} in {path}"
    print(
        f"OK  {path.name:18s}  {size[0]}x{size[1]}  mode={mode:4s}  anim={str(is_anim):5s}  "
        f"frames={n_frames:2d}  corners={corners}  green_leak={green_leak}  bytes={path.stat().st_size:,}"
    )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Static sticker: gpt-limit
    limit_cut = chroma_cutout(SRC_GPT_LIMIT)
    limit_bb = tight_bbox(limit_cut)
    gpt_limit_320 = fit_bbox_to_canvas(limit_cut, limit_bb, 320, margin_ratio=0.04)
    gpt_limit_512 = fit_bbox_to_canvas(limit_cut, limit_bb, 512, margin_ratio=0.04)
    gpt_limit_320.save(OUT_DIR / "gpt-limit.png", format="PNG", optimize=True)
    gpt_limit_512.save(OUT_DIR / "gpt-limit-hd.png", format="PNG", optimize=True)

    # 2. Animated sticker A: whip-gpt (union bbox locked across all 3 frames!)
    whip_cuts = [chroma_cutout(p) for p in SRC_WHIP]
    whip_union = union_bbox(tight_bbox(im) for im in whip_cuts)
    whip_320 = [fit_bbox_to_canvas(im, whip_union, 320, margin_ratio=0.04) for im in whip_cuts]
    whip_seq = [whip_320[0], whip_320[1], whip_320[2], whip_320[1]]
    whip_durs = [130, 105, 115, 105]
    save_transparent_webp(whip_seq, whip_durs, OUT_DIR / "whip-gpt.webp")
    save_transparent_gif(whip_seq, whip_durs, OUT_DIR / "whip-gpt.gif")

    # 3. Animated sticker B: spin-gpt (12-frame silky spinning top + elastic Hajimi)
    spin_frames = build_spin_frames()
    spin_durs = [60] * len(spin_frames)
    save_transparent_webp(spin_frames, spin_durs, OUT_DIR / "spin-gpt.webp")
    save_transparent_gif(spin_frames, spin_durs, OUT_DIR / "spin-gpt.gif")

    # 4. Contact sheet QA
    qa_path = SCRATCH_DIR / "qa_contact_sheet.png"
    build_contact_sheet(gpt_limit_320, whip_320, spin_frames, qa_path)

    # 5. Programmatic readback checks
    print("=== VERIFICATION ===")
    verify_artifact(OUT_DIR / "gpt-limit.png", animated=False)
    verify_artifact(OUT_DIR / "gpt-limit-hd.png", animated=False)
    verify_artifact(OUT_DIR / "whip-gpt.webp", animated=True, expect_frames=4)
    verify_artifact(OUT_DIR / "whip-gpt.gif", animated=True, expect_frames=4)
    verify_artifact(OUT_DIR / "spin-gpt.webp", animated=True, expect_frames=12)
    verify_artifact(OUT_DIR / "spin-gpt.gif", animated=True, expect_frames=12)
    print(f"QA sheet: {qa_path} ({qa_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
