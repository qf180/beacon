# Beacon

Beacon rassemble les sources que vous suivez, retire les doublons et transforme le reste en briefing quotidien.

Il note chaque élément selon vos règles, ajoute le contexte seulement quand il aide, et produit un briefing Markdown. Vous pouvez le lire en local, ou l'envoyer par e-mail, WeChat ou webhook.

[English](README.en.md) · [简体中文](../../README.md) · [日本語](README.ja.md) · **Français**

## Ce que fait Beacon

- Suivre RSS, Hacker News, Reddit, Telegram, X, GitHub et l'actualité financière au même endroit
- Utiliser des profils pour décider ce qui compte, comment le noter et quoi écrire
- Fusionner les reprises d'un même sujet et empêcher un thème d'occuper tout le briefing
- Consulter les briefings précédents et le web quand un contexte est utile
- Produire du Markdown multilingue, et le publier éventuellement avec GitHub Pages

Les profils fournis sont `tech-news`, `tech-blog`, `finance-news`, `ai-creator` et `flightsim-news`.

## Version

<!-- whats-new:start -->
- **[v1.0.0: Première version de Beacon](../../CHANGELOG.md)**
<!-- whats-new:end -->

## Démarrage

Python 3.11.5 ou plus récent est requis.

```bash
uv sync
uv run beacon-wizard
uv run beacon --hours 24
```

Les briefings sont enregistrés dans `data/summaries/`. Voir le [guide de configuration](../configuration.md).

L'assistant utilise le fichier local `data/presets.json`. Il n'interroge un catalogue distant que si `BEACON_API_URL` est défini.

## Documentation

- [Configuration](../configuration.md)
- [Profils](../profiles.md)
- [Notation](../scoring.md)
- [Collecteurs](../scrapers.md)
- [MCP](../../src/mcp/README.md)

## Origine et licence

Beacon est adapté du projet Horizon, publié sous licence MIT. La mention de copyright d'origine est conservée dans [LICENSE](../../LICENSE). Le nom, les commandes, les points d'entrée de configuration et la documentation ont été mis à jour pour Beacon.

Licence [MIT](../../LICENSE).
