#!/usr/bin/env python3
"""Zugkurven aus den drei mitgelieferten Original-PDFs erneut darstellen.

Die CSV-Dateien enthalten Grafikpunkte aus PDF-Vektorpfaden, keine originalen
Maschinenrohdaten. Die Achsentransformation wurde an den Originalachsen und
deren Hauptgitterlinien bestimmt. Es werden keine Kurven geglättet, Punkte
erfunden, lokalen Dehnungen berechnet oder Spannungsmodelle angepasst.

Aufruf aus beliebigem Arbeitsverzeichnis:
    python scripts/extract_zug_curves.py

Benötigt Python 3 mit PyMuPDF, numpy und matplotlib.
"""

from pathlib import Path
import argparse
import hashlib
import json

import fitz  # PyMuPDF
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


PROJECT = Path(__file__).resolve().parents[1]
CONFIG = {
    "P1": dict(
        id="Z-061", color="orange",
        sha256="eff101dd8c84707fd25a5c07be20e6843fc88a8516011a55edf30da1a0fe65ba",
        x_ticks=[101.475006, 243.502502, 385.529968, 527.842468],
        x_values=[0, 10, 20, 30],
        y_ticks=[595.529968, 546.772522, 498.300018, 449.542511],
        y_values=[0, 100, 200, 300],
        xmax=.38, ymax=350, vmax=321, speed=2,
    ),
    "P2": dict(
        id="Z-060", color="teal",
        sha256="87392ebc6f9bbcf6838669cd70c5c04ac34a586ea9462d60c89e1025327d5a82",
        x_ticks=[107.430008, 216.007507, 324.862488, 433.724976],
        x_values=[0, 20, 40, 60],
        y_ticks=[611.729980, 572.617493, 533.775024, 494.940002, 456.105011],
        y_values=[0, 500, 1000, 1500, 2000],
        xmax=80, ymax=2200, vmax=2010, speed=100,
    ),
    "P3": dict(
        id="Z-062", color="orange",
        sha256="682d02f90d94ce986253d48898bc8cb702f903645b8dbb3f7808b88a57d442c9",
        x_ticks=[107.430008, 216.007507, 324.862488, 433.724976],
        x_values=[0, 20, 40, 60],
        y_ticks=[611.729980, 574.882507, 538.3125, 501.464996, 464.894989],
        y_values=[0, 500, 1000, 1500, 2000],
        xmax=3.6, ymax=2300, vmax=2130, speed=2,
    ),
}


def extract_curve(probe, config, source_dir, figure_dir, data_dir):
    """Den farblich eindeutig ausgewählten Originalkurvenpfad extrahieren."""
    source = source_dir / f"{config['id']}.pdf"
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != config["sha256"]:
        raise ValueError(
            f"{source.name}: Datei weicht vom geprüften Original ab. "
            "Achsentransformation und Pfadauswahl müssen zuerst neu geprüft werden."
        )

    with fitz.open(source) as doc:
        page = doc[0]
        paths = []
        for index, drawing in enumerate(page.get_drawings()):
            rgb = drawing["color"]
            if not rgb or drawing["rect"].y0 < 430 or drawing["rect"].y1 > 650:
                continue
            selected = (
                config["color"] == "orange" and rgb[0] > .9 and .4 < rgb[1] < .7
            ) or (
                config["color"] == "teal" and rgb[0] < .1 and rgb[1] > .7
            )
            if selected:
                paths.append((index, drawing))
        if not paths:
            raise ValueError(f"{probe}: Kein passender Kurvenpfad gefunden.")

        transform_x = np.polyfit(config["x_ticks"], config["x_values"], 1)
        transform_y = np.polyfit(config["y_ticks"], config["y_values"], 1)
        csv_rows, segments = [], []
        for index, drawing in paths:
            segment = []
            for item in drawing["items"]:
                if item[0] != "l":
                    raise ValueError(f"{probe}: Unerwarteter Pfadtyp {item[0]!r}.")
                start, end = item[1:]
                if not segment:
                    segment.append([start.x, start.y])
                segment.append([end.x, end.y])
            raw = np.array(segment)
            values = np.column_stack((
                np.polyval(transform_x, raw[:, 0]),
                np.polyval(transform_y, raw[:, 1]),
            ))
            segments.append(values)
            csv_rows.extend([
                [index, i, raw[i, 0], raw[i, 1], values[i, 0], values[i, 1]]
                for i in range(len(raw))
            ])
        np.savetxt(
            data_dir / f"zug_{probe}_grafikpunkte.csv", csv_rows, delimiter=",",
            header="pdf_path_index,point_index,pdf_x_pt,pdf_y_pt,software_dehnung_percent,force_N",
            comments="", fmt="%.8g",
        )

        # Der unretuschierte Originalausschnitt ermöglicht die Rückprüfung.
        crop = fitz.Rect(50, 425 if probe == "P1" else 447,
                         535, 638 if probe == "P1" else 657)
        with fitz.open() as cropped:
            target = cropped.new_page(width=crop.width, height=crop.height)
            target.show_pdf_page(target.rect, doc, 0, clip=crop)
            cropped.save(figure_dir / f"zug_{probe}_originalausschnitt.pdf")

    fig, ax = plt.subplots(figsize=(6.5, 3.45))
    line_color = {"P1": "#b36516", "P2": "#087e8b", "P3": "#6f4ba0"}[probe]
    for segment in segments:
        ax.plot(segment[:, 0], segment[:, 1], color=line_color, lw=1.7)
    ax.set_xlim(0, config["xmax"])
    ax.set_ylim(0, config["ymax"])
    ax.grid(alpha=.24, color="#91a5af", linewidth=.6)
    ax.set_axisbelow(True)
    ax.set_ylabel("Kraft F [N]")
    ax.set_xlabel("Dehnung [%] laut Softwaregrafik")
    german_number = FuncFormatter(lambda value, position: f"{value:g}".replace(".", ","))
    ax.xaxis.set_major_formatter(german_number)
    ax.yaxis.set_major_formatter(german_number)
    ax.set_title(
        f"{probe}  |  Prüfgeschwindigkeit {config['speed']} mm/min",
        loc="left", fontweight="bold", color="#193c4b", pad=12,
    )
    ax.text(
        .02, .96, f"Protokoll: Fmax = {config['vmax']} N", transform=ax.transAxes,
        ha="left", va="top", fontsize=9, color="#445560",
    )
    fig.text(
        .115, .015,
        f"Originaler PDF-Kurvenpfad ({config['id']}); Achsen neu skaliert, keine Rohdaten.",
        fontsize=8, color="#566a78",
    )
    fig.subplots_adjust(left=.115, right=.975, bottom=.20, top=.85)
    fig.savefig(figure_dir / f"zug_{probe}_kurve.pdf")
    fig.savefig(figure_dir / f"zug_{probe}_kurve.png", dpi=150)
    plt.close(fig)

    points = np.vstack(segments)
    return dict(
        probe=probe, source=config["id"], source_file=source.name, sha256=digest,
        pdf_paths=[index for index, drawing in paths], points=len(points),
        transformation_x=transform_x.tolist(), transformation_y=transform_y.tolist(),
        display_max_force=float(points[:, 1].max()),
        display_max_strain=float(points[:, 0].max()),
        note=(
            "Grafikkoordinaten aus dem originalen PDF-Vektorpfad; keine ursprünglichen "
            "Maschinenrohdaten. Die gedruckten Tabellenwerte haben Vorrang. "
            "Die Prozentachse stammt unverändert aus der Softwaregrafik und ist "
            "keine unabhängig kalibrierte lokale Probendehnung."
        ),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=PROJECT / "source_reports")
    parser.add_argument("--figure-dir", type=Path, default=PROJECT / "figures")
    parser.add_argument("--data-dir", type=Path, default=PROJECT / "data")
    args = parser.parse_args()
    args.figure_dir.mkdir(parents=True, exist_ok=True)
    args.data_dir.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.labelcolor": "#21313e", "axes.edgecolor": "#627380",
        "xtick.color": "#445560", "ytick.color": "#445560",
        "pdf.fonttype": 42, "savefig.facecolor": "white",
    })
    metadata = [
        extract_curve(probe, config, args.source_dir, args.figure_dir, args.data_dir)
        for probe, config in CONFIG.items()
    ]
    (args.data_dir / "zug_kurven_metadaten.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for entry in metadata:
        print(f"{entry['probe']}: {entry['points']} Grafikpunkte aus {entry['source_file']}")


if __name__ == "__main__":
    main()
