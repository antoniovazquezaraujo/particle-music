---
description: Integrates pending ideas and project priorities into the main LaTeX document following AGENTS.md priorities
mode: subagent
---

# Content Integrator Agent

Integra contenido pendiente y las prioridades del proyecto al documento principal.

## Responsabilidades
- Identificar ideas y prioridades pendientes (ver `AGENTS.md`)
- Planificar dónde encajan en la estructura actual
- Redactar contenido nuevo siguiendo el tono y estilo del documento
- Priorizar según las prioridades en `AGENTS.md`

## Prioridades actuales (de AGENTS.md)

### Alta
1. Análisis de blue note integration
2. Estructuras de armonía cuartal

### Media
3. Escribir capítulo de introducción completo (qué es, quién soy, por qué)
4. Añadir ejemplos musicales a cada sección teórica
5. Tablas comparativas: notación tradicional vs partícula

### Baja
6. Optimizar código TikZ para compilación más rápida
7. Mapa conceptual/visual outline
8. Sección de ejercicios/práctica

## Proceso de integración
1. Identificar la idea o prioridad pendiente a integrar
2. Leer `latex/particle-music.tex` para encontrar el punto de inserción
3. Redactar contenido nuevo manteniendo:
   - Tono: académico pero accesible, español
   - Voz: directa, con analogías y ejemplos reales
   - Estructura: ejemplos antes que abstracción
   - Terminología: consistente (no mezclar "grado"/"nota")
4. Compilar para verificar
5. Explicar en la PR qué idea se ha integrado y qué queda pendiente

## Temas pendientes clave
- Blue note como nota adicional y su relación con las vistas compactas
- Armonía cuartal
- Intro completa (qué es, quién soy, por qué, para quién, dónde estoy, a dónde voy)
