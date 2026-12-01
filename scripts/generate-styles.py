#!/usr/bin/env python3
"""Write blog/styles.css — editorial design system."""
from pathlib import Path

CSS = r'''/*
  WhyDoWeNeedAI editorial design system
  Docs: docs/design-system.md
*/

:root {
  --color-ink: #1e3a5c;
  --color-ink-muted: #4a6278;
  --color-ink-soft: #5c7389;
  --color-paper: #ffffff;
  --color-paper-elevated: #ffffff;
  --color-accent: #1859a9;
  --color-accent-dark: #134a8c;
  --color-sky: #9fd3e6;
  --color-accent-soft: #e8f4fa;
  --color-section: #eef6fb;
  --color-gold: #f2a93b;
  --color-gold-soft: #fef3e2;
  --color-border: #d4e4ef;
  --color-border-strong: #b8d4e8;
  --color-success: #15803d;

  --font-display: "Nunito", system-ui, sans-serif;
  --font-sans: "Inter", system-ui, -apple-system, Segoe UI, Roboto, sans-serif;

  --text-base: 1.0625rem;
  --text-base-lg: 1.125rem;
  --text-lead: 1.1875rem;
  --text-h1: clamp(1.875rem, 4vw, 2.75rem);
  --text-h2: clamp(1.375rem, 2.5vw, 1.75rem);
  --text-h3: 1.25rem;
  --text-dek: clamp(1.0625rem, 2vw, 1.25rem);
  --text-kicker: 0.75rem;
  --text-meta: 0.875rem;
  --text-caption: 0.8125rem;

  --measure: 32.5em;
  --measure-wide: 70rem;
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-5: 1.5rem;
  --space-6: 2rem;
  --space-7: 2.5rem;
  --space-8: 3rem;
  --space-9: 4rem;

  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --radius-xl: 20px;

  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.06);
  --shadow-md: 0 8px 24px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 16px 40px rgba(15, 23, 42, 0.1);

  --ratio-hero: 16 / 9;
  --ratio-card: 3 / 2;

  /* legacy aliases */
  --blue: var(--color-accent);
  --blue-dark: var(--color-accent-dark);
  --ink: var(--color-ink);
  --sub: var(--color-ink-muted);
  --soft: var(--color-accent-soft);
  --border: var(--color-border);
  --warm: var(--color-section);
  --warm-border: var(--color-border);
  --white: var(--color-paper-elevated);
  --shadow: var(--shadow-md);
}

*, *::before, *::after { box-sizing: border-box; }

html { scroll-behavior: smooth; }

:root {
  --header-scroll-offset: calc(3.25rem + 16px);
}

h1[id], h2[id], h3[id], h4[id], h5[id], h6[id],
.article-body h2, .article-body h3,
#editorial-correction {
  scroll-margin-top: var(--header-scroll-offset);
}

body {
  margin: 0;
  color: var(--color-ink);
  background: var(--color-paper);
  font-family: var(--font-sans);
  font-size: var(--text-base);
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

@media (min-width: 768px) {
  body { font-size: var(--text-base-lg); }
}

a { color: var(--color-accent-dark); }
a:hover { color: var(--color-accent); }

img { display: block; max-width: 100%; height: auto; }

.visually-hidden {
  position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px;
  overflow: hidden; clip: rect(0,0,0,0); white-space: nowrap; border: 0;
}

.hidden-field { display: none; }

.skip-link {
  position: absolute; top: -80px; left: var(--space-4); z-index: 200;
  padding: var(--space-3) var(--space-4); border-radius: var(--radius-md);
  background: var(--color-ink); color: var(--color-paper-elevated);
  font-weight: 600; text-decoration: none;
}
.skip-link:focus { top: var(--space-3); outline: 2px solid var(--color-accent); outline-offset: 2px; }

/* —— Header —— */
.site-header {
  position: sticky; top: 0; z-index: 50;
  border-bottom: 1px solid var(--color-border);
  background: rgba(255, 255, 255, 0.94);
  backdrop-filter: blur(12px);
}

.nav-inner {
  display: flex; align-items: center; justify-content: space-between; gap: var(--space-4);
  width: min(var(--measure-wide), calc(100% - 2rem));
  min-height: 3.25rem;
  margin: 0 auto;
}

.brand {
  display: inline-flex; align-items: center;
  text-decoration: none; min-width: 0; flex-shrink: 0;
}
.brand-lockup { display: block; height: 34px; width: auto; max-width: min(72vw, 320px); }
@media (max-width: 640px) {
  .brand-lockup { height: 28px; max-width: min(78vw, 260px); }
}
.masthead-logo {
  display: block;
  width: min(280px, 38vw);
  max-width: 100%;
  height: auto;
  flex-shrink: 0;
}
@media (max-width: 639px) {
  .masthead--front {
    display: block;
    padding: var(--space-3) 0 var(--space-2);
    border-bottom: 1px solid var(--color-border);
  }
  .masthead--front .masthead-logo,
  .masthead--front .masthead-tagline,
  .masthead--front .masthead-sub { display: none; }
  .masthead--front .masthead-inner--front {
    display: block;
    width: min(var(--measure-wide), calc(100% - 2rem));
    margin: 0 auto;
  }
  .masthead--front .masthead-dateline { margin: 0; line-height: 1.35; }
  .home-section--lead { padding-top: var(--space-4); }
}
@media (min-width: 640px) {
  .masthead--front {
    padding: var(--space-4) 0 var(--space-3);
    border-bottom: 1px solid var(--color-border);
  }
  .masthead-inner--front {
    display: flex;
    align-items: center;
    gap: var(--space-5);
    flex-wrap: nowrap;
  }
  .masthead--front .masthead-logo {
    width: auto;
    height: 64px;
    max-width: min(280px, 34vw);
    object-fit: contain;
    flex-shrink: 0;
  }
  .masthead--front .masthead-tagline {
    margin: 0;
    font-size: clamp(1.25rem, 2.2vw, 1.75rem);
    line-height: 1.2;
    max-width: none;
  }
  .masthead--front .masthead-sub { display: none; }
}
.home-latest-list {
  margin: 0;
  padding: 0;
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 0;
  border: 1px solid #d6dee8;
  border-radius: var(--radius-lg);
  overflow: hidden;
  background: var(--color-paper);
}
.home-latest-item {
  border-bottom: 1px solid var(--color-border);
}
.home-latest-item:last-child { border-bottom: none; }
.home-latest-link {
  display: block;
  padding: var(--space-4) var(--space-5);
  color: inherit;
  text-decoration: none;
}
.home-latest-link:hover .home-latest-title { color: var(--color-accent-dark); }
.home-latest-title {
  margin: var(--space-1) 0 var(--space-2);
  font-family: var(--font-display);
  font-size: 1.125rem;
  font-weight: 800;
  line-height: 1.3;
}
.home-latest-dek {
  margin: 0 0 var(--space-2);
  color: var(--color-ink-muted);
  font-size: 0.9375rem;
  line-height: 1.5;
}
.footer-logo {
  display: block;
  width: min(220px, 70vw);
  height: auto;
  margin-bottom: var(--space-3);
}
.brand-mascot { display: block; width: auto; object-fit: contain; flex-shrink: 0; }
.brand-mascot--sm { height: 72px; }
.brand-mascot--md { height: 112px; }
.brand-mascot--lg { height: clamp(140px, 22vw, 200px); }

.nav-toggle {
  display: none;
  padding: var(--space-2) var(--space-3);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-paper-elevated);
  font: inherit; font-size: 0.875rem; font-weight: 600;
  cursor: pointer;
}
.nav-toggle:focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }

.nav-panel { display: contents; }

.nav-links {
  display: flex; align-items: center; flex-wrap: wrap; justify-content: flex-end;
  gap: var(--space-2) var(--space-4);
}
@media (min-width: 901px) and (max-width: 1280px) {
  .nav-links {
    flex-wrap: nowrap;
    gap: var(--space-2) var(--space-3);
  }
}
@media (min-width: 1281px) {
  .nav-links { flex-wrap: nowrap; }
}
.nav-links a {
  color: var(--color-ink-muted); font-size: 0.875rem; font-weight: 500;
  text-decoration: none; white-space: nowrap;
}
.nav-links a:hover, .nav-links a:focus-visible { color: var(--color-accent-dark); }
.nav-links a[aria-current="page"] { color: var(--color-accent-dark); font-weight: 600; }
.nav-cta {
  padding: 0.35rem 0.75rem !important;
  border: 1px solid var(--color-border-strong);
  border-radius: 999px;
  background: var(--color-paper-elevated);
}

@media (max-width: 1199px) {
  .nav-toggle { display: inline-flex; }
  .nav-panel {
    display: none;
    position: absolute; left: 0; right: 0; top: 100%;
    max-height: calc(100vh - 3.25rem);
    max-height: calc(100dvh - 3.25rem);
    overflow-y: auto;
    padding: var(--space-4) var(--space-4) var(--space-5);
    border-bottom: 1px solid var(--color-border);
    background: var(--color-paper);
    box-shadow: var(--shadow-md);
  }
  body.nav-open .nav-panel { display: block; }
  .nav-links { flex-direction: column; align-items: stretch; }
  .nav-links a { padding: var(--space-2) 0; }
}

/* —— Layout —— */
main, .page-main {
  width: min(var(--measure-wide), calc(100% - 2rem));
  margin: 0 auto;
}

.article-main {
  width: min(var(--measure-wide), calc(100% - 2rem));
  max-width: 100%;
  overflow-x: clip;
}

/* —— Typography —— */
h1, h2, h3, .card-title, .section-title, .masthead-title, .masthead-tagline {
  font-family: var(--font-display);
  font-weight: 800;
  color: var(--color-ink);
  letter-spacing: -0.015em;
  line-height: 1.15;
}

h1 { font-size: var(--text-h1); margin: 0 0 var(--space-4); }
h2 { font-size: var(--text-h2); margin: 0 0 var(--space-3); }
h3 { font-size: var(--text-h3); margin: 0 0 var(--space-2); }

.eyebrow, .topic-label {
  display: inline-block;
  margin-bottom: var(--space-3);
  font-family: var(--font-sans);
  font-size: var(--text-kicker);
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--color-accent-dark);
  text-decoration: none;
}
.topic-label:hover { text-decoration: underline; }

/* —— Buttons —— */
.button {
  display: inline-flex; align-items: center; justify-content: center;
  min-height: 2.75rem; padding: 0.6rem 1.1rem;
  border: 1px solid var(--color-accent);
  border-radius: var(--radius-md);
  background: var(--color-accent);
  color: var(--color-paper-elevated) !important;
  font-size: 0.9375rem; font-weight: 600; text-decoration: none;
  cursor: pointer;
}
.button:hover, .button:focus-visible {
  background: var(--color-accent-dark);
  border-color: var(--color-accent-dark);
  outline: 2px solid rgba(37, 99, 235, 0.25);
  outline-offset: 2px;
}
.button--secondary, .button.secondary {
  background: var(--color-paper-elevated);
  color: var(--color-accent-dark) !important;
  border-color: var(--color-border-strong);
}
.button--secondary:hover, .button.secondary:hover {
  background: var(--color-accent-soft);
}

/* —— Cards —— */
.card {
  border: 1px solid #d6dee8;
  border-radius: var(--radius-lg);
  background: var(--color-paper);
  box-shadow: none;
  overflow: hidden;
  color: var(--color-ink);
}
.card--text .card-link { padding: var(--space-4) var(--space-5); }
.card--text .topic-label { color: var(--color-accent); }
.card-link {
  display: block; padding: var(--space-5);
  color: inherit; text-decoration: none;
}
.card-link:hover .card-title { color: var(--color-accent-dark); }
.card-title { font-size: 1.25rem; margin: var(--space-2) 0; }
.card-dek { margin: 0; color: var(--color-ink-muted); font-size: 0.9375rem; line-height: 1.55; }
.card--lead .card-link { padding: 0; }
.card--lead .card-media { overflow: hidden; }
.card--lead .card-body { padding: var(--space-5) var(--space-5) var(--space-6); }
.card--standard .card-media { overflow: hidden; }
.card--standard .card-media:not(.card-media--typographic) { aspect-ratio: var(--ratio-card); }
.card--standard .card-media img:not(.hero-plate-mark) { width: 100%; height: 100%; object-fit: cover; }
.card--standard .card-media--typographic { height: 88px; }
@media (min-width: 768px) {
  .card--standard .card-media--typographic { height: clamp(96px, 10vw, 120px); }
}
.card--compact .card-link { padding: var(--space-4); }

.post-meta {
  display: flex; flex-wrap: wrap; gap: var(--space-2);
  color: var(--color-ink-soft); font-size: var(--text-meta); font-weight: 500;
}

.read-link {
  font-weight: 600; font-size: 0.9375rem; text-decoration: none;
}
.read-link::after { content: " →"; }

/* —— Homepage —— */
.masthead {
  padding: var(--space-7) 0 var(--space-5);
  border-bottom: 1px solid var(--color-border);
  background: var(--color-paper);
}
.masthead-inner {
  display: flex; align-items: center; gap: var(--space-6); flex-wrap: wrap;
  max-width: var(--measure-wide); margin: 0 auto;
}
.masthead-copy { flex: 1 1 16rem; min-width: 0; }
.masthead-tagline {
  max-width: 36rem; margin: 0 0 var(--space-3);
  font-size: clamp(1.5rem, 3.5vw, 2.125rem);
  font-weight: 900;
  line-height: 1.18;
}
.masthead-sub {
  margin: 0; color: var(--color-ink-muted); font-size: var(--text-lead);
}
.pub-dateline {
  margin: 0;
  font-size: 0.8125rem;
  font-weight: 600;
  letter-spacing: 0.02em;
  color: var(--color-ink-soft);
}
.masthead--front .masthead-dateline {
  margin: 0 0 var(--space-2);
}
.masthead--front .masthead-inner {
  width: min(var(--measure-wide), calc(100% - 2rem));
  margin: 0 auto;
}
.home-section--editors-picks .section-title::after {
  content: "";
  display: inline-block;
  width: 0.45em; height: 0.45em;
  margin-left: 0.35em;
  border-radius: 2px;
  background: var(--color-gold);
  vertical-align: 0.15em;
}
.home-section--editors-picks {
  background: var(--color-paper);
  padding: var(--space-6) 0;
  border-radius: 0;
  border: none;
}
.home-section--editors-picks .card { border-color: #d6dee8; }

.home-section { padding: var(--space-7) 0; }
.home-section + .home-section { border-top: 1px solid var(--color-border); }

.section-header {
  display: flex; align-items: baseline; justify-content: space-between;
  gap: var(--space-4); margin-bottom: var(--space-5); flex-wrap: wrap;
}
.section-title { font-size: 1.5rem; margin: 0; }
.section-intro { margin: var(--space-2) 0 0; max-width: 36rem; color: var(--color-ink-muted); font-size: 1rem; }

.home-section--lead { padding-top: var(--space-5); }
.lead-front {
  border-top: 2px solid var(--color-ink);
  padding-top: var(--space-5);
  display: grid;
  gap: var(--space-6);
}
@media (min-width: 900px) {
  .lead-front {
    grid-template-columns: minmax(0, 1fr) minmax(14rem, 18rem);
    gap: var(--space-7);
    align-items: start;
  }
}
.lead-story--front { min-width: 0; }
.lead-story--front .topic-label { display: inline-block; margin-bottom: var(--space-2); }
.lead-story-headline,
.lead-story h2.lead-story-headline {
  font-size: clamp(1.75rem, 5vw, 3rem);
  font-weight: 900;
  line-height: 1.1;
  margin: 0 0 var(--space-3);
}
@media (min-width: 1100px) {
  .lead-story-headline,
  .lead-story h2.lead-story-headline { font-size: 48px; }
}
.lead-story-headline a { color: inherit; text-decoration: none; }
.lead-story-headline a:hover { color: var(--color-accent-dark); }
.lead-story .lead-dek {
  margin: 0 0 var(--space-3);
  color: var(--color-ink-muted);
  font-size: var(--text-dek);
  line-height: 1.5;
  max-width: 38rem;
}
.lead-byline { margin: 0 0 var(--space-3); }
.lead-cta { margin: 0; }
.lead-story-rail {
  border-left: 1px solid #d6dee8;
  padding-left: var(--space-5);
}
.lead-story-rail-mobile {
  margin-top: var(--space-6);
  padding-top: var(--space-5);
  border-top: 1px solid var(--color-border);
}
@media (min-width: 900px) {
  .lead-story-rail-mobile { display: none; }
}
@media (max-width: 899px) {
  .lead-story-rail { display: none; }
  .lead-story-rail-mobile .lead-rail-list {
    gap: var(--space-3);
  }
  .lead-story-rail-mobile .lead-rail-num {
    font-size: 1rem;
  }
  .lead-story-rail-mobile .lead-rail-title {
    font-size: 0.9375rem;
    line-height: 1.35;
  }
}
.lead-rail-heading {
  margin: 0 0 var(--space-3);
  font-family: var(--font-sans);
  font-size: var(--text-kicker);
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--color-ink-soft);
}
.lead-rail-list {
  margin: 0;
  padding: 0;
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-4);
}
.lead-rail-item { display: flex; gap: var(--space-3); align-items: flex-start; }
.lead-rail-num {
  font-family: var(--font-display);
  font-weight: 900;
  font-size: 1.25rem;
  color: var(--color-accent);
  line-height: 1.2;
  min-width: 1.25rem;
}
.lead-rail-item a {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
  text-decoration: none;
  color: var(--color-ink);
}
.lead-rail-item a:hover .lead-rail-title { color: var(--color-accent-dark); }
.lead-rail-kicker {
  font-size: var(--text-kicker);
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--color-accent);
}
.lead-rail-title {
  font-family: var(--font-display);
  font-weight: 800;
  font-size: 0.9375rem;
  line-height: 1.35;
}

.card-grid {
  display: grid; gap: var(--space-5);
  grid-template-columns: repeat(auto-fill, minmax(min(100%, 16rem), 1fr));
}
.card-grid--picks { grid-template-columns: repeat(auto-fill, minmax(min(100%, 18rem), 1fr)); }

.module-readyscore {
  display: flex; align-items: center; gap: var(--space-5); flex-wrap: wrap;
  padding: var(--space-6);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border);
  background: linear-gradient(135deg, var(--color-accent-soft) 0%, var(--color-paper) 55%);
}
.module-readyscore--compact { padding: var(--space-5); }
.module-readyscore p { margin: 0 0 var(--space-4); color: var(--color-ink-muted); }
.module-readyscore-copy { flex: 1 1 14rem; }
.module-nocos {
  margin: var(--space-7) 0 var(--space-6);
  padding: var(--space-6);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border);
  background: linear-gradient(135deg, var(--color-accent-soft) 0%, var(--color-paper) 55%);
}
.module-nocos p { margin: 0 0 var(--space-4); color: var(--color-ink-muted); }
.module-title { font-family: var(--font-display); font-size: 1.125rem; font-weight: 800; margin: 0 0 var(--space-2); }

/* —— Newsletter —— */
.newsletter-block {
  padding: var(--space-7) var(--space-6);
  border-radius: var(--radius-xl);
  border: 1px solid var(--color-border);
  background: var(--color-paper);
  box-shadow: var(--shadow-sm);
}
.newsletter-block-inner {
  display: flex; align-items: flex-start; gap: var(--space-5); flex-wrap: wrap;
  max-width: 40rem; margin: 0 auto;
}
.newsletter-block .section-title { margin-bottom: var(--space-3); }
.newsletter-block p { margin: 0 0 var(--space-4); color: var(--color-ink-muted); }
.newsletter-compact { position: relative; padding-top: var(--space-6); }
.newsletter-compact .brand-mascot--sm { position: absolute; top: var(--space-4); right: var(--space-4); opacity: 0.92; }
.newsletter-form { max-width: 28rem; margin: 0 auto; text-align: left; }
.newsletter-label { display: block; margin-bottom: var(--space-2); font-size: var(--text-meta); font-weight: 600; }
.newsletter-row { display: flex; gap: var(--space-2); flex-wrap: wrap; }
.newsletter-row input[type="email"] {
  flex: 1 1 12rem; min-width: 0;
  padding: 0.65rem 0.85rem;
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-md);
  font: inherit;
}
.newsletter-row input:focus { outline: 2px solid rgba(37,99,235,0.3); border-color: var(--color-accent); }
.newsletter-form--compact .newsletter-row { flex-direction: column; }
.newsletter-compact { padding: var(--space-5); border: 1px solid var(--color-border); border-radius: var(--radius-lg); background: var(--color-paper-elevated); }
.newsletter-compact p { font-size: 0.9375rem; color: var(--color-ink-muted); }
.newsletter-soon {
  margin: 0 0 var(--space-4);
  font-weight: 600;
  color: var(--color-ink-muted);
}
html[data-newsletter="off"] .newsletter-form { display: none; }
html[data-newsletter="on"] .newsletter-soon { display: none; }

.article-hero-caption {
  margin: 0;
  padding: var(--space-2) var(--space-3);
  font-size: var(--text-caption);
  color: var(--color-ink-soft);
  text-align: right;
  background: var(--color-paper-elevated);
  border-top: 1px solid var(--color-border);
}
.article-hero--screenshot .article-hero-caption { text-align: left; }

/* —— Footer —— */
.site-footer {
  margin-top: var(--space-9);
  border-top: 1px solid var(--color-border);
  background: var(--color-paper-elevated);
}
.footer-inner {
  display: grid; gap: var(--space-6);
  width: min(var(--measure-wide), calc(100% - 2rem));
  margin: 0 auto; padding: var(--space-7) 0;
}
@media (min-width: 768px) {
  .footer-inner { grid-template-columns: 1fr 2fr; }
}
.footer-brand .brand-mascot { margin-bottom: var(--space-3); }
.footer-tagline { margin: 0 0 var(--space-2); font-family: var(--font-display); font-weight: 800; font-size: 1.0625rem; }
.footer-copy { margin: 0; color: var(--color-ink-soft); font-size: var(--text-meta); }
.footer-nav { display: grid; gap: var(--space-5); grid-template-columns: repeat(auto-fit, minmax(10rem, 1fr)); }
.footer-col { display: flex; flex-direction: column; gap: var(--space-2); }
.footer-col-title { margin: 0 0 var(--space-1); font-size: var(--text-kicker); font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase; color: var(--color-ink-soft); }
.footer-col a { color: var(--color-ink-muted); font-size: 0.9375rem; text-decoration: none; font-weight: 500; }
.footer-col a:hover { color: var(--color-accent-dark); }

/* —— Articles —— */
.breadcrumbs {
  padding-top: var(--space-5);
  font-size: var(--text-meta); color: var(--color-ink-soft); font-weight: 500;
}
.breadcrumbs a { text-decoration: none; }

.article-header {
  padding: var(--space-4) 0 var(--space-3);
  border-bottom: 1px solid var(--color-border);
}
.article-header h1 {
  max-width: none;
  font-size: clamp(1.375rem, 2.6vw, 2rem);
  line-height: 1.14;
  margin: 0 0 var(--space-3);
}
.article-dek {
  max-width: var(--measure); margin: 0 0 var(--space-3);
  color: var(--color-ink-muted); font-size: clamp(1rem, 1.8vw, 1.125rem); line-height: 1.48;
}
.article-correction-fold {
  margin: var(--space-3) 0 var(--space-4);
  max-width: var(--measure);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-paper);
  font-size: 0.9rem;
}
.article-correction-fold summary {
  cursor: pointer;
  padding: 0.5rem 0.85rem;
  font-weight: 700;
  font-size: var(--text-meta);
  list-style: none;
}
.article-correction-fold summary::-webkit-details-marker { display: none; }
.article-correction-fold[open] summary { border-bottom: 1px solid var(--color-border); }
.article-correction-above {
  padding: var(--space-3) var(--space-4);
}
.article-correction-above .callout {
  margin: 0;
  padding: 0;
  border: none;
  background: transparent;
}
@media (max-width: 767px) {
  .breadcrumbs { padding-top: var(--space-3); font-size: 0.75rem; line-height: 1.35; }
  .article-header { padding: var(--space-3) 0; }
  .article-header h1 { font-size: 1.35rem; }
  .article-dek { font-size: 0.98rem; line-height: 1.45; }
  .article-meta { font-size: 0.8125rem; }
  .article-disclosure { margin-top: var(--space-2); font-size: 0.8125rem; }
  .article-hero--typographic { display: none; }
}
.article-meta {
  display: flex; flex-wrap: wrap; gap: 0.35rem 0.75rem;
  color: var(--color-ink-soft); font-size: var(--text-meta); font-weight: 500;
}
.article-meta > :nth-child(even) { display: none; }
.article-disclosure { margin-top: var(--space-3); font-size: var(--text-meta); color: var(--color-ink-soft); font-weight: 500; line-height: 1.5; }

.article-hero {
  margin: var(--space-3) 0 var(--space-4);
  border-radius: var(--radius-md);
  overflow: hidden;
  border: none;
}
.article-hero img:not(.hero-plate-mark) { width: 100%; aspect-ratio: var(--ratio-hero); object-fit: cover; }

.article-layout {
  display: block;
}
.article-layout-main {
  min-width: 0;
  max-width: var(--measure);
}
@media (min-width: 1100px) {
  .article-layout {
    display: grid;
    grid-template-columns: minmax(0, var(--measure)) minmax(0, 1fr);
    gap: var(--space-6);
    align-items: start;
    max-width: none;
  }
  .article-layout-main { max-width: var(--measure); }
  .article-toc-fold { display: none !important; }
  .article-toc-rail {
    display: block;
    position: sticky;
    top: 4.25rem;
    align-self: start;
    max-width: 15.5rem;
    max-height: calc(100vh - var(--header-scroll-offset) - 32px);
    overflow-y: auto;
    margin-left: auto;
    padding: var(--space-4) var(--space-4) var(--space-4) var(--space-5);
    border-left: 1px solid var(--color-border);
    scrollbar-width: thin;
    scrollbar-color: rgba(30, 58, 92, 0.28) transparent;
  }
  .article-toc-rail::-webkit-scrollbar { width: 6px; }
  .article-toc-rail::-webkit-scrollbar-track { background: transparent; }
  .article-toc-rail::-webkit-scrollbar-thumb {
    background: rgba(30, 58, 92, 0.22);
    border-radius: 999px;
  }
  .article-toc-rail::-webkit-scrollbar-thumb:hover {
    background: rgba(30, 58, 92, 0.35);
  }
}
@media (min-width: 1100px) and (max-width: 1439px) {
  .article-layout {
    gap: var(--space-3);
    grid-template-columns: minmax(0, var(--measure)) minmax(10.5rem, 13.5rem);
    width: min(100%, calc(var(--measure) + 13.5rem + var(--space-4)));
    margin-inline: auto;
  }
  .article-toc-rail {
    max-width: 13.5rem;
    margin-left: 0;
    padding-left: var(--space-3);
  }
}
@media (max-width: 1099.98px) {
  .article-toc-rail { display: none !important; }
}
.article-toc-fold {
  margin: 0 0 var(--space-4);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-paper);
  font-size: 0.9rem;
}
.article-toc-fold[hidden] { display: none; }
.article-toc-fold summary {
  cursor: pointer;
  padding: 0.55rem 0.85rem;
  font-weight: 700;
  font-size: var(--text-meta);
  letter-spacing: 0.03em;
  list-style: none;
  color: var(--color-ink);
}
.article-toc-fold summary::-webkit-details-marker { display: none; }
.article-toc-fold[open] summary { border-bottom: 1px solid var(--color-border); }
.article-toc--fold {
  padding: var(--space-3) var(--space-4) var(--space-4);
}
.article-toc-rail-title {
  margin: 0 0 var(--space-3);
  font-size: var(--text-kicker);
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--color-ink-soft);
}
.article-toc {
  font-size: 0.875rem;
  line-height: 1.45;
}
.article-toc[hidden] { display: none; }
.article-toc ul {
  margin: 0;
  padding: 0;
  list-style: none;
}
.article-toc li { margin-bottom: 0.35rem; }
.article-toc a { text-decoration: none; color: var(--color-ink-muted); font-weight: 500; }
.article-toc a:hover { color: var(--color-accent-dark); }

.article-body {
  padding: var(--space-4) 0 var(--space-7);
  max-width: var(--measure);
}
.article-body > * { max-width: var(--measure); }
.article-body > pre { max-width: none; }
.article-body .callout#editorial-correction {
  margin: 0 0 var(--space-4);
  padding: var(--space-3) var(--space-4);
  font-size: 0.9rem;
  line-height: 1.5;
}
.article-body .callout#editorial-correction h2 {
  font-size: 1.05rem;
  margin: 0 0 0.5em;
}
.article-body .callout#editorial-correction h3 {
  font-size: 0.95rem;
  margin: 0.75em 0 0.35em;
}
.article-body p { margin: 0 0 1.25em; }
.article-body h2 {
  margin-top: 2em; margin-bottom: 0.6em;
  font-size: var(--text-h2);
}
.article-body h3 { margin-top: 1.5em; margin-bottom: 0.5em; font-size: 1.125rem; font-weight: 600; font-family: var(--font-sans); }
.article-body ul, .article-body ol { margin: 0 0 1.25em; padding-left: 1.35rem; }
.article-body li { margin-bottom: 0.4em; }
.article-body strong { font-weight: 600; }
.article-body blockquote {
  margin: 1.5em 0; padding: var(--space-4) var(--space-5);
  border-left: 3px solid var(--color-accent);
  background: var(--color-accent-soft);
  color: var(--color-ink-muted);
}
.article-body pre {
  margin: 0 0 1.25em;
  padding: 16px;
  border: 1px solid var(--color-border);
  border-radius: 8px;
  background: var(--color-accent-soft);
  font-size: 15px;
  line-height: 1.55;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  overflow-x: auto;
}
.article-body pre code {
  background: none;
  padding: 0;
  font-size: inherit;
}

.table-wrap {
  width: 100%; max-width: 100%; margin: 1.25em 0;
  overflow-x: auto; -webkit-overflow-scrolling: touch;
}
.article-body table {
  width: 100%; min-width: 32rem; border-collapse: collapse;
  font-size: 0.94em; line-height: 1.45;
}
.article-body th, .article-body td {
  padding: 0.65rem 0.85rem;
  border: 1px solid var(--color-border);
  text-align: left; vertical-align: top;
}
.article-body .table-wrap th, .article-body .table-wrap td {
  overflow-wrap: normal; word-break: normal; min-width: 8rem;
}
.article-body th { background: var(--color-accent-soft); font-weight: 600; }
.article-body tbody tr:nth-child(even) td { background: var(--color-accent-soft); }

.short-answer, .article-body > .short-answer, .article-body > p.short-answer, .verdict.short-answer {
  margin: 0 0 1.5em;
  padding: var(--space-4) var(--space-5);
  border: 1px solid #b8d4f5;
  border-left: 4px solid var(--color-accent);
  border-radius: var(--radius-md);
  background: var(--color-accent-soft);
}
.short-answer p:last-child { margin-bottom: 0; }

.our-take, .article-body > .our-take {
  margin: 2em 0;
  padding: var(--space-5);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-md);
  background: var(--color-paper);
}
.our-take-label {
  margin: 0 0 var(--space-2);
  font-size: var(--text-kicker); font-weight: 700;
  letter-spacing: 0.06em; text-transform: uppercase;
  color: var(--color-gold);
}
.key-takeaways { border-left: 4px solid var(--color-gold); }
.our-take p:not(.our-take-label) { margin: 0; }

.pull-quote {
  margin: 2em 0; padding: var(--space-5) 0;
  border-top: 2px solid var(--color-ink);
  border-bottom: 2px solid var(--color-ink);
  font-family: var(--font-display);
  font-weight: 800;
  font-size: 1.35rem; line-height: 1.35;
}

.error-page {
  text-align: center;
  padding: var(--space-8) 0 var(--space-9);
}
.error-page .brand-mascot { margin: 0 auto var(--space-5); }
.error-page h1 { margin-bottom: var(--space-3); }
.error-page .button { margin: var(--space-2); }
.about-header { display: flex; gap: var(--space-5); align-items: flex-start; flex-wrap: wrap; }
.about-header .brand-mascot--md { flex-shrink: 0; }
.about-header-copy { flex: 1 1 16rem; min-width: 0; }
.callout { margin: 1.75em 0; padding: var(--space-5); border-radius: var(--radius-md); border: 1px solid var(--color-border); background: var(--color-accent-soft); }
.callout--info { border-color: #b8d4f5; background: var(--color-accent-soft); }
.callout--warning { border-color: #f5d0a8; background: #fff7ed; }
.callout--tip { border-color: #a7d9b8; background: #f0fdf4; }
.key-takeaways { margin: 1.75em 0; padding: var(--space-5); border: 1px solid var(--color-border); border-radius: var(--radius-md); }
.key-takeaways h3 { margin-top: 0; font-family: var(--font-sans); font-size: 1rem; }
figure.article-figure { margin: 1.75em 0; }
figure.article-figure figcaption { margin-top: var(--space-2); font-size: var(--text-caption); color: var(--color-ink-soft); }

.article-share {
  padding: var(--space-5) 0;
  border-top: 1px solid var(--color-border);
}
.article-share-label { margin: 0 0 var(--space-3); font-size: var(--text-meta); font-weight: 600; text-transform: uppercase; letter-spacing: 0.04em; }
.share-actions { display: flex; flex-wrap: wrap; gap: var(--space-2); }
.share-btn {
  padding: 0.4rem 0.75rem;
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-md);
  background: var(--color-paper-elevated);
  font: inherit; font-size: 0.875rem; font-weight: 500;
  color: var(--color-ink); text-decoration: none; cursor: pointer;
}
.share-btn:hover, .share-btn:focus-visible { border-color: var(--color-accent); outline: none; }

.read-next { padding: var(--space-6) 0; }
.read-next-grid { display: grid; gap: var(--space-4); }
@media (min-width: 640px) { .read-next-grid { grid-template-columns: repeat(3, 1fr); } }
.topic-more { margin-top: var(--space-4); font-weight: 600; }

.article-end-modules {
  display: grid; gap: var(--space-5);
  margin-bottom: var(--space-7);
}
@media (min-width: 768px) { .article-end-modules { grid-template-columns: 1fr 1fr; } }

.article-nav {
  display: flex; justify-content: space-between; gap: var(--space-4);
  padding: var(--space-5) 0 var(--space-8);
  border-top: 1px solid var(--color-border);
  font-size: 0.9375rem; font-weight: 600;
}
.article-nav a { text-decoration: none; }

/* Blog archive */
.archive-filters { display: flex; flex-wrap: wrap; gap: var(--space-2); margin-bottom: var(--space-6); }
.archive-filters a {
  padding: 0.35rem 0.75rem;
  border: 1px solid var(--color-border);
  border-radius: 999px;
  font-size: 0.875rem; font-weight: 500;
  text-decoration: none; color: var(--color-ink-muted);
}
.archive-filters a[aria-current="true"], .archive-filters a:hover {
  border-color: var(--color-accent); color: var(--color-accent-dark); background: var(--color-accent-soft);
}

.archive-list { display: flex; flex-direction: column; gap: 0; }
.archive-item--text {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: var(--space-4);
  padding: var(--space-5) 0;
  border-bottom: 1px solid var(--color-border);
  align-items: start;
}
.archive-item-mark-link {
  display: block;
  text-decoration: none;
  line-height: 0;
  padding-top: 0.15rem;
}
.archive-mark {
  width: 40px;
  height: auto;
  object-fit: contain;
  opacity: 0.92;
}
.archive-item-body { min-width: 0; }
.archive-dek {
  margin: 0 0 var(--space-2);
  color: var(--color-ink-muted);
  font-size: 0.9375rem;
  line-height: 1.5;
}
.archive-item h2 { font-size: 1.2rem; margin: 0 0 var(--space-2); }
.archive-item h2 a { color: inherit; text-decoration: none; }
.archive-item h2 a:hover { color: var(--color-accent-dark); }

/* Search */
.search-page input[type="search"] {
  width: 100%; max-width: 28rem;
  padding: 0.75rem 1rem;
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-md);
  font: inherit; font-size: 1rem;
}
.search-results { margin-top: var(--space-5); display: flex; flex-direction: column; gap: var(--space-4); }
.search-hit {
  padding: var(--space-4);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  background: var(--color-paper-elevated);
}
.search-hit a { text-decoration: none; color: inherit; }
.search-hit h2 { font-size: 1.125rem; margin: 0 0 var(--space-1); }
.search-hit p { margin: 0; color: var(--color-ink-muted); font-size: 0.9375rem; }
.search-meta { font-size: var(--text-meta); color: var(--color-ink-soft); }
.search-input {
  display: block;
  width: 100%;
  max-width: 35rem;
  min-height: 2.75rem;
  height: 44px;
  margin: var(--space-4) 0 var(--space-2);
  padding: 0.65rem 0.85rem;
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-md);
  font: inherit;
  font-size: 1rem;
}
.search-input:focus {
  outline: 2px solid rgba(24, 89, 169, 0.2);
  border-color: var(--color-accent);
}

/* Topic hub */
.topic-hero { padding: var(--space-6) 0 var(--space-5); border-bottom: 1px solid var(--color-border); }
.topic-hero h1 { margin-bottom: var(--space-3); }
.topic-hero p { max-width: var(--measure); margin: 0; color: var(--color-ink-muted); font-size: var(--text-lead); }

/* Trust / forms */
.contact-form {
  max-width: 32rem; margin-top: var(--space-5);
  padding: var(--space-5);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  background: var(--color-paper-elevated);
}
.contact-form label { display: block; margin-bottom: var(--space-4); font-weight: 600; }
.contact-form input, .contact-form textarea {
  width: 100%; margin-top: var(--space-2); padding: 0.65rem 0.85rem;
  border: 1px solid var(--color-border-strong); border-radius: var(--radius-md);
  font: inherit;
}
.contact-form textarea { min-height: 10rem; resize: vertical; }
.contact-form input:focus, .contact-form textarea:focus {
  outline: 2px solid rgba(37,99,235,0.25); border-color: var(--color-accent);
}
.policy-note { margin-top: var(--space-4); font-size: var(--text-meta); color: var(--color-ink-soft); }

/* Typographic hero plates (default until hero assets ship) */
.hero-plate {
  position: relative;
  display: flex; flex-direction: row; align-items: center; justify-content: space-between;
  width: 100%; min-height: 0;
  padding: 0 var(--space-4);
  background: linear-gradient(90deg, var(--color-accent-soft) 0%, var(--color-section) 100%);
  border: 1px solid var(--color-border);
  color: var(--color-ink);
  text-align: left;
  gap: var(--space-3);
  overflow: hidden;
}
.hero-plate-mark {
  position: static;
  width: auto !important;
  max-width: none !important;
  object-fit: contain !important;
  object-position: center;
  opacity: 0.95;
  pointer-events: none;
  flex-shrink: 0;
}
.hero-plate--card .hero-plate-mark {
  height: 32px !important;
  flex-shrink: 0;
}
.hero-plate--lead .hero-plate-mark {
  height: 44px !important;
  flex-shrink: 0;
}
.hero-plate--article .hero-plate-mark {
  height: 36px !important;
  flex-shrink: 0;
}
.card-media--typographic .hero-plate-mark,
.archive-item-thumb--typographic .hero-plate-mark {
  width: auto !important;
  height: 32px !important;
  object-fit: contain !important;
}
.lead-story-media--typographic .hero-plate-mark {
  height: 44px !important;
}
.hero-plate-topic {
  font-family: var(--font-sans);
  font-size: 0.65rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--color-accent);
  background: var(--color-paper);
  flex: 0 1 auto;
  max-width: calc(100% - 3.5rem);
  padding: 0.2rem 0.5rem;
  border-radius: 999px;
  border: 1px solid var(--color-border);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.hero-plate--article {
  height: clamp(40px, 5.5vw, 48px);
  border-radius: var(--radius-md);
  justify-content: flex-end;
  padding: 0 var(--space-4);
}
.hero-plate--article .hero-plate-topic { display: none; }
.hero-plate--lead {
  height: 140px;
  border-radius: var(--radius-lg);
  padding: 0 var(--space-5);
}
@media (min-width: 768px) {
  .hero-plate--lead { height: clamp(160px, 22vw, 220px); }
}
.hero-plate--card {
  height: 100%;
  border-radius: var(--radius-md);
  padding: 0 var(--space-3);
}
.hero-plate-link { display: block; text-decoration: none; color: inherit; border-radius: var(--radius-lg); overflow: hidden; }
.card-media--typographic,
.lead-story-media--typographic { overflow: hidden; border-radius: var(--radius-lg); }
.card-media--typographic .hero-plate { border: none; border-radius: 0; }
.archive-item-thumb--typographic { display: block; border-radius: var(--radius-md); overflow: hidden; text-decoration: none; }
.archive-item-thumb--typographic .card-media { margin: 0; }
.article-hero--typographic { margin: var(--space-3) 0 var(--space-4); }
.article-hero--typographic .hero-plate { width: 100%; }

/* Legacy homepage classes (compat) */
.home-hero, .hero { padding: var(--space-6) 0; }
.quiz-cta-secondary {
  padding: var(--space-5); margin: var(--space-7) 0;
  border: 1px dashed var(--color-border);
  border-radius: var(--radius-md);
  text-align: center; color: var(--color-ink-muted); font-size: 0.9375rem;
}
.cta-panel, .post-grid, .post-card, .home-article-list, .home-article-card,
.home-featured, .home-featured-card, .home-topic-section, .editorial-strip {
  /* mapped to new card/grid patterns where pages still reference them */
}
.post-card, .home-article-card, .home-featured-card {
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  background: var(--color-paper-elevated);
  padding: var(--space-5);
}

@media (max-width: 375px) {
  .nav-inner, main, .article-main { width: calc(100% - 1.25rem); }
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { transition: none !important; }
}
/* Editorial pilot: scoped to the homepage and invoice model. */
.editorial-home .masthead--front { padding: 2.5rem 0 2rem; border-bottom: 1px solid var(--color-border); background: white; }
.editorial-home .masthead-inner--front { display: block; max-width: none; padding: 0; }
.editorial-home .masthead-copy { max-width: 760px; }
.editorial-home .masthead-dateline { font-size: .75rem; text-transform: uppercase; letter-spacing: .09em; margin-bottom: .8rem; }
.editorial-home .masthead-tagline { font-size: clamp(2rem, 4.1vw, 3.6rem); line-height: 1.08; max-width: none; margin: 0 0 .7rem; }
.editorial-home .masthead-tagline, .editorial-home .masthead-sub { display: block; }
.editorial-home .masthead-sub { font-size: 1rem; max-width: 650px; margin: 0; }
.editorial-home .home-section { padding-block: 2.5rem; }
.editorial-home .lead-front { display: grid; grid-template-columns: minmax(0, 2.2fr) minmax(250px, 1fr); gap: 2.5rem; }
.editorial-home .lead-story--front { padding: 0; background: none; border: 0; }
.editorial-image { display: block; width: 100%; height: auto; aspect-ratio: 5/3; object-fit: cover; }
.editorial-photo { aspect-ratio: 16/9; border-radius: 14px; }
.editorial-article-cover figcaption a { color: inherit; }
.editorial-cover-link { display: block; margin-bottom: 1.3rem; overflow: hidden; border-radius: 4px; }
.editorial-home .lead-story-headline { font-size: clamp(1.8rem, 3vw, 2.7rem); line-height: 1.1; margin: .6rem 0 .8rem; max-width: 24ch; }
.editorial-home .lead-dek { font-size: 1.06rem; max-width: 62ch; }
.editorial-home .lead-story-rail-mobile { display: none; }
.editorial-home .lead-story-rail { display: block; padding: 0 0 0 1.8rem; border-left: 1px solid var(--color-border); align-self: stretch; }
.editorial-home .lead-rail-heading { font-size: 1.2rem; margin-bottom: 1rem; }
.editorial-home .lead-rail-item { padding: 1.4rem 0; }
.editorial-home .lead-rail-title { font-size: 1.15rem; line-height: 1.35; }
.editorial-home .lead-rail-num { font-size: 1rem; }
.editorial-home .card--text { padding: 0; border: 0; box-shadow: none; border-radius: 0; background: transparent; }
.editorial-home .card--text .card-link { padding: 0; display: block; height: 100%; }
.editorial-home .card-body { padding: 1.1rem 0; }
.editorial-home .card-title { font-size: 1.35rem; line-height: 1.25; }
.editorial-home .card-dek { font-size: .95rem; }
.editorial-home .card-grid--picks { gap: 1.8rem; }
.editorial-home .home-section--featured { border-block: 1px solid var(--color-border); }
.editorial-home .home-latest-list { border: 0; border-radius: 0; display: grid; grid-template-columns: 1fr 1fr; column-gap: 2.5rem; }
.editorial-home .home-latest-link { display: block; padding: 0; }
.editorial-home .home-latest-item { padding-block: 1.2rem; }
.editorial-home .home-latest-title { font-size: 1.25rem; margin-block: .5rem; }
.editorial-home .home-latest-dek { font-size: .95rem; }
.editorial-home .home-latest-link .post-meta { margin-top: .6rem; }
.editorial-home .home-section--editors-picks .card-body { border-top: 3px solid var(--color-accent); }
.editorial-article-cover { margin: 1.5rem 0 2rem; }
.editorial-article-cover figcaption { color: var(--color-ink-muted); font-size: .78rem; line-height: 1.5; margin-top: .6rem; }
.test-results { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 1rem; margin: 1.5rem 0; }
.test-result { background: var(--color-section); padding: 1rem; border-top: 3px solid var(--color-accent); }
.test-result dt { font-size: .85rem; font-weight: 600; }
.test-result dd { font-size: 1.75rem; font-weight: 800; margin: .5rem 0 0; line-height: 1.2; }
.test-result dd strong { display: block; }
.test-result dd span { display: block; font-size: .75rem; font-weight: 400; line-height: 1.5; margin-top: .5rem; }
.test-detail { border-block: 1px solid var(--color-border); margin: 1.5rem 0; padding: 1rem 0; }
.test-detail summary { cursor: pointer; color: var(--color-accent); font-weight: 700; padding: .4rem 0; }
.test-detail[open] summary { margin-bottom: 1rem; }
.test-scope { font-size: .95rem; border-left: 3px solid var(--color-gold); padding-left: 1rem; }
.invoice-checks { background: var(--color-section); padding: 1.5rem 1.5rem 1.5rem 2.8rem; }
@media (max-width: 760px) {
 .editorial-home .lead-front { grid-template-columns: 1fr; gap: 1.8rem; }
 .editorial-home .lead-story-rail { display: block; padding: 1rem 0 0; border-left: 0; border-top: 1px solid var(--color-border); }
 .editorial-home .lead-story-rail-mobile { display: none; }
 .editorial-home .masthead--front { padding-block: 1.5rem; }
 .editorial-home .home-latest-list { grid-template-columns: 1fr; }
 .editorial-home .home-section { padding-block: 1.8rem; }
 .test-results { gap: .5rem; }
 .test-result { padding: .75rem; }
 .test-result dd { font-size: 1.4rem; }
}
@media (max-width: 420px) { .test-results { grid-template-columns: 1fr; } }
.format-label { display: inline-block; font-size: .75rem; font-weight: 500; color: var(--color-ink-muted); margin: 0 0 .7rem .6rem; text-transform: none; letter-spacing: normal; }
.card-body > .format-label { margin-left: 0; }
'''

Path(__file__).resolve().parents[1].joinpath("blog/styles.css").write_text(CSS)
print("Wrote blog/styles.css", len(CSS), "bytes")
