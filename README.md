<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/desk-dark.svg">
  <img src="assets/desk-light.svg" width="330" alt="Pixel art: Dias Issabek in headphones at a desk with a laptop, a glowing green flask and a sleeping cat">
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/whoami-dark.svg">
  <img src="assets/whoami-light.svg" width="490" alt="whoami: Dias Issabek Badrenov. I write code. Some of it glows. By lines of code in my public repositories: 71% software, 29% biology. Software: AI agents that check each other's work, contributor to Dreamshift, tested on Windows, macOS and Linux; Python, JavaScript, NumPy, Claude Code. Biology: models of glowing biosensors for iGEM 2026, constants from papers, nothing fitted. Speaks Kazakh, Russian and English.">
</picture>
</div>

# Hi, I'm Dias Issabek

I build AI agents that check each other's work, and I fix bugs in open source. Some of my code is biology: it works out which signs of a disease a glowing sensor could really read. I type in Kazakh, Russian and English, which is how half of the bugs below were found.

## Bug collection

Real bugs, labelled the way a biologist would do it. Click one to see what happened to it.

<p align="center">
<a href="https://github.com/dreamshiftdev/dreamshift/pull/9212"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bug-letter-dark.svg"><img src="assets/bug-letter-light.svg" width="270" alt="Littera occulta, a butterfly with Қ on one wing and К on the other. Search for казакша did not find Қазақша because of the tails. Dreamshift #9212, merged."></picture></a>
<a href="https://github.com/dreamshiftdev/dreamshift/pull/9211"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bug-key-dark.svg"><img src="assets/bug-key-light.svg" width="270" alt="Clavis cyrillica, a beetle with a key for a back. The C key types Cyrillic С in Russian, and shortcuts ignore it. Dreamshift #9211, in review."></picture></a>
<a href="https://github.com/dreamshiftdev/dreamshift/issues/9213"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bug-number-dark.svg"><img src="assets/bug-number-light.svg" width="270" alt="Coccinella octopunctata, a ladybird with one spot too many. 8 701 is +7 701 in Kazakhstan, but it is saved as +8 701. Dreamshift #9213, confirmed."></picture></a>
<a href="https://github.com/baddeka/rens-office/commit/b3633bcaed5fcc879769d769625ff934ac13a136"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bug-line-dark.svg"><img src="assets/bug-line-light.svg" width="270" alt="Linea abscissa, a caterpillar cut off at a line break. Windows cut the instructions for AI agents after line one. Rens Office, fixed."></picture></a>
<a href="https://github.com/baddeka/rens-office/commit/3898bcc8feeebd08a63e9284ec034d3e16bcc9fc"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bug-tab-dark.svg"><img src="assets/bug-tab-light.svg" width="270" alt="Tabula septima, an ant that holds six browser tabs with six legs while a seventh stays grey. Browsers allow six connections per site, so tab seven froze. Rens Office, fixed."></picture></a>
<a href="https://github.com/baddeka/will-it-glow/commit/09e136ca42e88d6ef6c385350e3340bdfe26bdf4"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/bug-page-dark.svg"><img src="assets/bug-page-light.svg" width="270" alt="Pagina mendax, a moth whose wings are two pages with the numbers 310 and 83. The page computed with 310 and told its reader 83. Will it glow?, fixed."></picture></a>
</p>

## One letter is enough

In code, my fix for the first bug above:

```diff
@@ search: қ counts as к @@
- казакша → nothing found
+ казакша → Қазақша
```

In biology, the gene of GFP, the protein that makes a jellyfish glow:

```diff
@@ T becomes C @@
- TAT → glows green
+ CAT → glows blue
```

The first one is [from 2026](https://github.com/dreamshiftdev/dreamshift/pull/9212), the second one is [from 1994](https://pmc.ncbi.nlm.nih.gov/articles/PMC45466/). I like both for the same reason.

## How I work

- **The author never approves their own work.** In [Rens Office](https://github.com/baddeka/rens-office) one AI agent builds, and another one has to say YES.
- **Numbers come from papers, not from fitting.** [Will it glow?](https://github.com/baddeka/will-it-glow) gives 8.8 for a value it was never told. Experiments measured about 9.
- **It has to work on the computer people have:** Windows, macOS, Linux, and a keyboard that isn't English.

## Tools

<img src="assets/tools.svg" width="588" alt="Python, JavaScript, HTML, CSS, NumPy, SciPy, FFmpeg, Git, GitHub Actions, Claude Code">
