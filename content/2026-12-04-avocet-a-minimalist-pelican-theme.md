---
Title: Avocet, a minimalist Pelican theme
Date: 2026-12-04 00:00
Modified: 2026-12-04 00:00
Category: Tooling
Tags: pelican, avocet, css
Slug: 2026-12-04-avocet-a-minimalist-pelican-theme
Authors: Stefan Jenkner
Summary: Avocet is the Pelican theme this blog now runs on. It stays simple and cheap to maintain, with one stylesheet, no build step and no libraries to update.
---

This blog now runs on [Avocet](https://github.com/stefanjenkner/avocet), a [Pelican](https://getpelican.com) theme I created. It is highly inspired by [Flex v3](https://github.com/alexandrevicenzi/Flex/tree/v3), and I built it to learn and refresh my knowledge.

<figure class="align-center">
  <img src="/images/avocet.svg" alt="Flat style avocet overlapping a circle" width="160" height="200">
</figure>

The last themes I built about 10 years ago used [Less.js](https://lesscss.org) or [Sass](https://sass-lang.com), Font Awesome and a build pipeline. I suspected that modern CSS made most of that unnecessary. Building Avocet confirmed that one stylesheet can cover the whole design. [Custom properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties) do the work I used a preprocessor for, while automatic dark mode needs no JavaScript because the [prefers-color-scheme](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-color-scheme) media query follows the operating system. I left it out of Avocet for now, so the theme stays light.

These are the goals it is built around:

- No build step so the theme renders straight from a Git checkout.
- No runtime dependencies beyond Pelican and Jinja.
- Works without JavaScript.
- A light theme with a fixed sidebar, a single column of text and the red accent colors.
- One stylesheet, built on CSS custom properties.

Analytics and advertising were non-goals for me so I left them out.
