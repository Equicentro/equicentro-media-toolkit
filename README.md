# Equicentro Media Toolkit

A small, independent open-source toolkit by [Fundación Equicentro](https://equicentro.cl), Chile, intended to help nonprofits and community projects inventory local media archives.

## English

Early-stage project. The current command inventories common image, video and audio files recursively, computes SHA-256 hashes and reports exact byte-for-byte duplicates in JSON. It does not delete, move or upload files. No third-party Python dependencies are required.

Requires Python 3.9 or newer.

```sh
python media_toolkit.py /path/to/media > inventory.json
python -m unittest discover -s tests -v
```

The report contains relative filenames, sizes, hashes, duplicate groups and read errors. Keep reports private if filenames contain personal information. File types are selected by extension; visually similar images are not detected.

## Español

Proyecto inicial de código abierto para inventariar archivos multimedia locales de organizaciones sociales. Detecta duplicados exactos mediante SHA-256 y genera un informe JSON. No elimina, mueve ni sube archivos. Requiere Python 3.9 o superior, sin dependencias externas.

```sh
python media_toolkit.py /ruta/a/fotos > inventario.json
python -m unittest discover -s tests -v
```

El informe incluye rutas relativas, tamaños, hashes, grupos de duplicados y errores de lectura. No publique informes con nombres de archivos sensibles.

## Roadmap / Próximos pasos

- Optional EXIF metadata extraction / Extracción opcional de metadatos EXIF.
- Date-based organization previews / Vista previa de organización por fecha.
- Improved documentation and accessibility / Documentación y accesibilidad.

Contributions and issue reports are welcome. Please use synthetic examples and never upload beneficiary data or private photographs.

This toolkit is independent of the foundation's private Media Center platform. Licensed under MIT; see LICENSE.
