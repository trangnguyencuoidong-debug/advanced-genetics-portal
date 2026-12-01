---
name: frontend-medical-ui
description: >-
  Frontend & UI design system for the Advanced Clinical Genetics & AI Portal
  (MkDocs Material). Use whenever crafting custom CSS, Home dashboard layouts,
  module cards, Mermaid clinical diagrams, typography, light/dark themes, or
  interactive study progress widgets.
---

# Frontend Medical Editorial UI Skill

## Design Philosophy
Create a **high-trust, modern scientific & clinical editorial interface** inspired by premier biomedical portals (Nature Medicine, NEJM Evidence, Broad Institute) layered seamlessly onto Material for MkDocs.

## Color & Theme System
- **Primary**: Clinical Teal (`#00796b` / `#00897b`)
- **Accent**: Precision Cyan (`#00acc1` / `#26c6da`)
- **Light Mode Surface**: Pure crisp white (`#ffffff`) with subtle cool-slate card surfaces (`#f8fafc`) and hairline borders (`#e2e8f0`).
- **Dark Mode Surface**: Deep clinical slate (`#0f172a` / `#1e293b`) with translucent cyan/teal borders (`rgba(38, 198, 218, 0.22)`), ensuring WCAG AA contrast (>= 4.5:1) for all text and badges.

## Typography & Scannability
- Body text: `Inter`, clean line-height (`1.65`), generous vertical rhythm.
- Technical / Gene / Variant / Code text: `JetBrains Mono`.
- Use structured scannable blocks:
  - Clinical Pearl callouts (`!!! tip "Clinical Pearl"`)
  - High-yield summary tables (`| Syndrome | Gene(s) | Inheritance | Key Features | Diagnostic Test |`)
  - Mermaid flowcharts (`flowchart LR` / `flowchart TD`) for diagnostic and AI pipelines (always quote node labels with parentheses or special characters).
  - Collapsible Self-Assessment answers (`??? question "..."`).

## Component Patterns
1. **Hero Section (`index.md`)**: Split or layered banner featuring the bespoke scientific illustration, concise mission statement, live overall progress meter, and quick-jump CTAs.
2. **Track & Module Cards**: Responsive CSS Grid (`repeat(auto-fit, minmax(280px, 1fr))`) with subtle elevation, hover accent border, lesson count badge, and live completion percentage synced from `study-progress.js`.
3. **Study Progress Widget**: Clean, non-intrusive bar below `h1` showing overall progress, current module completion, "Mark Lesson as Completed" toggle, and Export/Import JSON buttons.
4. **Mobile First Responsiveness**:
   - No horizontal overflow on `390px` viewports.
   - Tables wrapped cleanly and scrollable horizontally if wide.
   - Hero and card grids stack smoothly into 1 column on mobile.
   - Touch targets >= 40px height for buttons.

## Visual Asset Standards
- Store all generated images in `docs/assets/images/`.
- Optimize file sizes (compressed PNG/WebP, reasonable dimensions) for fast initial load.
- Always include descriptive `alt` text and `loading="lazy"` on below-the-fold images.
