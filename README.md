# Informe anual de gestión 2026 · Maestría en Desarrollo Local (UTN)

Código en Python de las once figuras del **Informe anual de gestión 2026** de la Maestría en Desarrollo Local, mención Proyectos de Economía Social y Solidaria, de la Facultad de Posgrado de la Universidad Técnica del Norte (código del informe: GAC-FP-DLP-L-2026-0001-INF).

## Cómo reproducir las figuras

```bash
pip install -r requirements.txt
python graficos_informe_anual_2026.py
```

El script crea la carpeta `figuras/` con once imágenes PNG, numeradas igual que en el informe.

| Figura | Archivo | Qué muestra |
|---|---|---|
| 1 | `figura_1_indicadores_clave.png` | Indicadores clave de la maestría, año 2026 |
| 2 | `figura_2_maestrantes_por_cohorte.png` | Maestrantes matriculados por cohorte |
| 3 | `figura_3_modulos_por_docente.png` | Módulos por docente en los ciclos activos |
| 4 | `figura_4_admitidos_y_matriculados.png` | Postulantes admitidos y matriculados en las dos convocatorias |
| 5 | `figura_5_calificaciones_examen_complexivo.png` | Calificaciones del examen complexivo de la VI cohorte |
| 6 | `figura_6_estudios_de_caso.png` | Estudios de caso del examen complexivo, por ubicación de la organización |
| 7 | `figura_7_maestrantes_por_sexo.png` | Maestrantes con actividad en 2026, por sexo |
| 8 | `figura_8_maestrantes_por_edad.png` | Maestrantes con actividad en 2026, por rango de edad |
| 9 | `figura_9_maestrantes_por_provincia.png` | Maestrantes con actividad en 2026, por provincia |
| 10 | `figura_10_beneficiarios_vinculacion.png` | Beneficiarios del proyecto de vinculación con la sociedad |
| 11 | `figura_11_memorandos_por_tipo.png` | Memorandos emitidos por la coordinación, por tipo de gestión |

## Reutilización

El código es de libre uso para los coordinadores de otros programas: basta descargar el script, cambiar los datos de cada figura por los del programa propio y ejecutarlo. La paleta, el tema de las barras y los pictogramas se conservan.

## Datos y diseño

- Corte de los datos: 10 de diciembre de 2026.
- Los datos son totales agregados; el script no contiene datos personales de maestrantes.
- Paleta: rojo UTN `#da1a25`, blanco y grises. Barras con tema tipo ggplot2 hecho en matplotlib; pictogramas con una figura por persona u organización.
- Las figuras no llevan título dentro de la imagen: en el informe el título y la nota van fuera, según las normas APA 7.

## Autor

Ing. Mario Leguisamo, M.Sc · Coordinador de la Maestría en Desarrollo Local, mención Proyectos de Economía Social y Solidaria · Universidad Técnica del Norte, Ibarra, Ecuador.
