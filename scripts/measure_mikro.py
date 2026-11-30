#!/usr/bin/env python3
"""Recreate the microscopy measurements and annotated figures.

Usage (working directory is arbitrary):
    python scripts/measure_mikro.py

Requirements: Python 3.9+ and Pillow. Pillow 10.1+ is needed only if none of
DejaVu Sans, Liberation Sans, or Arial can be found and the scalable built-in
font fallback is used.

All project paths are resolved relative to this script:
    source_images/M-029.png, M-030.png, M-031.png,
                  M-033.png, M-034.png, M-036.png
    figures/mikro_*.png
    data/mikro_measurements.json and data/mikro_measurements.csv

The input PNGs must retain their original 1920 x 1080 pixels. The coordinates
below are manually selected image-axis chords, not automatically detected grain
boundaries. The scale is 50 micrometres / 142 pixels. No representative mean
grain size is calculated.

Font lookup first checks an optional project fonts/ directory and then Pillow's
font-name lookup. DejaVu Sans is preferred. Liberation Sans or Arial are allowed
fallbacks; finally a scalable built-in Pillow font is used. Fallbacks can change
label appearance, but not the measurement coordinates or numeric results. To
reproduce the original label appearance, put DejaVuSans.ttf and
DejaVuSans-Bold.ttf into fonts/ or install these fonts on the local machine.
"""
from pathlib import Path
import json
import math
import warnings
from PIL import Image, ImageDraw, ImageFont

PROJECT = Path(__file__).resolve().parent.parent
SOURCES = PROJECT / 'source_images'
FIGURES = PROJECT / 'figures'
DATA = PROJECT / 'data'
SOURCE_IDS = ('M-029', 'M-030', 'M-031', 'M-033', 'M-034', 'M-036')


def load_font(size, bold=False):
    """Find a TrueType font without relying on operating-system-specific paths."""
    names = (('DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf', 'arialbd.ttf')
             if bold else
             ('DejaVuSans.ttf', 'LiberationSans-Regular.ttf', 'arial.ttf'))
    for index, name in enumerate(names):
        candidates = [PROJECT / 'fonts' / name, name]
        for candidate in candidates:
            try:
                font = ImageFont.truetype(str(candidate), size)
            except OSError:
                continue
            if index:
                warnings.warn(f'DejaVu Sans unavailable; using {name} for labels.',
                              RuntimeWarning)
            return font
    try:
        font = ImageFont.load_default(size=size)
    except TypeError as exc:
        raise RuntimeError(
            'No suitable TrueType font found. Install DejaVu Sans, place its '
            'TTF files in the project fonts/ directory, or use Pillow 10.1+.'
        ) from exc
    warnings.warn('Using the scalable built-in Pillow font for labels. '
                  'Measurement values are unchanged.', RuntimeWarning)
    return font


def main():
    # A resized source would invalidate both the coordinates and the pixel scale.
    for sid in SOURCE_IDS:
        source = SOURCES / f'{sid}.png'
        if not source.is_file():
            raise FileNotFoundError(f'Missing source image: {source}')
        with Image.open(source) as image:
            if image.size != (1920, 1080):
                raise ValueError(f'{source.name}: expected 1920 x 1080 pixels, '
                                 f'found {image.width} x {image.height}.')
    FIGURES.mkdir(parents=True, exist_ok=True)
    DATA.mkdir(parents=True, exist_ok=True)
    F = FIGURES
    font = load_font(24)
    small = load_font(20)
    bold = load_font(29, bold=True)

    # Coordinates refer to original 1920 x 1080 PNG, x from left and y from top.
    records=[
     dict(id='S2-A',source='M-029',anchor=[650,530],horizontal=[[613,530],[699,530]],vertical=[[650,499],[650,565]],label=[575,470]),
     dict(id='S2-B',source='M-029',anchor=[930,355],horizontal=[[862,355],[971,355]],vertical=[[930,297],[930,413]],label=[996,268]),
     dict(id='S2-C',source='M-029',anchor=[1010,754],horizontal=[[950,754],[1067,754]],vertical=[[1010,729],[1010,784]],label=[1090,708]),
     dict(id='S3-A',source='M-033',anchor=[442,350],horizontal=[[423,350],[487,350]],vertical=[[442,330],[442,391]],label=[350,280]),
     dict(id='S3-B',source='M-033',anchor=[550,585],horizontal=[[509,585],[602,585]],vertical=[[550,535],[550,624]],label=[605,528]),
     dict(id='S3-C',source='M-033',anchor=[925,750],horizontal=[[884,750],[955,750]],vertical=[[925,719],[925,767]],label=[988,698])]
    for r in records:
     for axis in ['horizontal','vertical']:
      p,q=r[axis];length=math.dist(p,q);r[axis+'_px']=length;r[axis+'_um']=length*50/142
      r[axis+'_rounded_um']=round(r[axis+'_um'],1)
    method=dict(title='Beispielhafte Bildstrecken an sichtbaren hellen Zonen',not_grain_size=True,
     selection='Je drei ausgewählte helle, im gewählten Bildfeld visuell abgrenzbare Zonen von S2 und S3. Bewusste Auswahl zur Demonstration, keine Zufallsauswahl oder vollständige Erfassung. Rand des kreisförmigen Felds, sehr lange Kratzer und das große zentrale dunkle Oberflächenmerkmal von S2 wurden nicht als Zonen ausgewählt.',
     measurement='Zwei orthogonale, bildachsenparallele Strecken pro Zone durch den angegebenen Anker. Endpunkte manuell an den äußeren Kontrastübergang gesetzt. Die Strecken sind weder maximale Feretdurchmesser noch normgerechte Kornsehnen. Innere dunkle Punkte in hellen Zonen werden nicht als nachgewiesene Korngrenzen behandelt.',
     calibration=dict(scale_um=50,black_end_strokes_px=[[1490,977],[1632,977]],length_px=142,um_per_px=50/142,source_resolution=[1920,1080],screen_zoom='79,3 %, nicht nochmals mitmultipliziert',note='Abstand zwischen den schwarzen Endstrichen des Maßstabs, nicht Breite der weißen Beschriftungsbox. Maßstab als gültige Abbildungsskala angenommen; kein unabhängiger Objektmikrometerabgleich im Datensatz.'),
     uncertainty='Keine formale Messunsicherheit ermittelt. Beispiel einer Endpunkt-Sensitivität: ±5 Pixel je Ende ergeben ungünstig ±10 Pixel bzw. ±3,52 µm für eine Strecke. Dies ist eine Sensitivitätsannahme, keine nachgewiesene Wiederholpräzision. Ein Pixel am Maßstab entspricht etwa 0,7 % relativem Skalierungsunterschied. Systematische Unsicherheit der Mikroskopkalibrierung unbekannt.',
     source_ids=['M-029','M-033'],measurements=records,
     existing_software_measurement=dict(source='M-031',reported_length_um=201.49,approx_endpoints_px=[[543,835],[930,412]],raster_length_px=math.dist([543,835],[930,412]),raster_length_um=math.dist([543,835],[930,412])*50/142,note='Originalwert aus der Laborsoftware unverändert übernommen. Rasterprüfung ungefähr 201,9 µm plausibel; Endpunkte nur näherungsweise im Screenshot. Nicht als Korndurchmesser identifiziert.'),
     references=[dict(title='Evident: Grain Size Analysis in Metals and Alloys',url='https://evidentscientific.com/en/applications/grain-size-analysis',accessed='2026-11-27'),dict(title='ASTM E112: Standard Test Methods for Determining Average Grain Size, öffentliche Scope-/Significance-Seite',url='https://store.astm.org/standards/e112',accessed='2026-11-27')])
    (DATA / 'mikro_measurements.json').write_text(json.dumps(method, ensure_ascii=False, indent=2), encoding='utf-8')
    # Keep image pixels and native scale intact. Crop only UI and add a separate caption band.
    CROP=(14,148,1640,1010)
    for sid,sample in [('M-029','P4_S2'),('M-033','P4_S3')]:
     im=Image.open(SOURCES / f'{sid}.png').convert('RGB');d=ImageDraw.Draw(im)
     for r in records:
      if r['source']!=sid:continue
      for axis,col in [('horizontal',(0,235,255)),('vertical',(255,220,30))]:
       p,q=r[axis];d.line((*p,*q),fill=(0,0,0),width=7);d.line((*p,*q),fill=col,width=3)
       for x,y in [p,q]:
        if axis=='horizontal':cap=(x,y-7,x,y+7)
        else:cap=(x-7,y,x+7,y)
        d.line(cap,fill=(0,0,0),width=5);d.line(cap,fill=col,width=2)
      lx,ly=r['label'];txt=r['id'];bbox=d.textbbox((lx,ly),txt,font=bold)
      d.line((lx+10,ly+28,*r['anchor']),fill=(255,255,255),width=2)
      d.rounded_rectangle((bbox[0]-8,bbox[1]-5,bbox[2]+8,bbox[3]+5),radius=5,fill=(12,20,30));d.text((lx,ly),txt,font=bold,fill='white')
     crop=im.crop(CROP);out=Image.new('RGB',(crop.width,crop.height+125),'white');out.paste(crop,(0,55));od=ImageDraw.Draw(out)
     od.text((15,10),f'{sample} | Drei ausgewählte sichtbare Zonen | Quelle {sid}',font=bold,fill=(15,35,50))
     od.text((15,crop.height+65),'Cyan: horizontale Strecke     Gelb: vertikale Strecke     Originalmaßstab unten rechts',font=font,fill=(15,35,50))
     od.text((15,crop.height+97),'Bildstrecken an Kontrastzonen; keine nachgewiesenen Kornabmessungen.',font=small,fill=(70,80,90))
     out.save(F/f'mikro_{sample.lower()}_messungen.png')
    # Source image with original software annotation; no relabeling of specimen or value.
    im=Image.open(SOURCES / 'M-031.png').convert('RGB').crop(CROP)
    out=Image.new('RGB',(im.width,im.height+100),'white');out.paste(im,(0,55));d=ImageDraw.Draw(out)
    d.text((15,10),'P4_S2 | Vorhandene Softwaremessung: 201,49 µm | Quelle M-031',font=bold,fill=(15,35,50))
    d.text((15,im.height+65),'Die rote Strecke ist bereits im Original enthalten; sie belegt keine mittlere Korngröße.',font=font,fill=(15,35,50));out.save(F/'mikro_s2_originalstrecke.png')
    # Native-image overview of four specimens/fields for the chapter.
    items=[('M-030','P4_S2 | 20x / 100 µm'),('M-033','P4_S3 | 50x / 50 µm'),('M-034','P4_S4 | 20x / 100 µm'),('M-036','P4_S5 | 50x / 50 µm')]
    w=1000;tileh=600;montage=Image.new('RGB',(2000,1200),'white');md=ImageDraw.Draw(montage)
    for i,(sid,label) in enumerate(items):
     im=Image.open(SOURCES / f'{sid}.png').convert('RGB').crop(CROP);im.thumbnail((w,tileh-70))
     x=(i%2)*w;y=(i//2)*tileh
     md.text((x+15,y+10),label+' | '+sid,font=bold,fill=(15,35,50));montage.paste(im,(x+(w-im.width)//2,y+55))
    montage.save(F/'mikro_uebersicht.png')
    # Simple CSV for inspectability.
    import csv
    with (DATA / 'mikro_measurements.csv').open('w', newline='', encoding='utf-8') as f:
     writer=csv.writer(f);writer.writerow(['Zone','Quelle','Achse','x1_px','y1_px','x2_px','y2_px','Pixel','Mikrometer_approx'])
     for r in records:
      for axis in ['horizontal','vertical']:
       writer.writerow([r['id'],r['source'],axis,*r[axis][0],*r[axis][1],r[axis+'_px'],r[axis+'_rounded_um']])
    print([(r['id'],r['horizontal_px'],r['vertical_px'],r['horizontal_rounded_um'],r['vertical_rounded_um'])for r in records])
    print('software raster check',method['existing_software_measurement'])


if __name__ == '__main__':
    main()
