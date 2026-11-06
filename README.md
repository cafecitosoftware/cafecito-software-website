# Cafecito Software - Hugo Template

A starter Hugo website template for Cafecito Software, developed inside a VS Code Dev Container.

## Site structure

The `alpha` theme contains reusable layouts and assets. Site-specific content, configuration, and layout overrides live at the project root (`content/`, `hugo.toml`, and `layouts/`).

## Requirements

- Docker Desktop (or another Docker-compatible runtime)
- Visual Studio Code
- VS Code **Dev Containers** extension
- Git

## Open the project

1. Clone this repository.
2. Open the folder in VS Code.
3. When prompted, select **Reopen in Container**. Or open the Command Palette and run **Dev Containers: Reopen in Container**.
4. Start Hugo:
   ```bash
   hugo server --bind 0.0.0.0
   ```
5. Open http://localhost:1313.

## Create a production build

```bash
hugo --minify
```

The generated site is written to `public/`.

## Deployment

The GitHub Actions workflow builds the site on pull requests and deploys it to GitHub Pages when changes are pushed to `main`. In the repository settings, set **Pages → Build and deployment → Source** to **GitHub Actions**.

## Privacy

The site does not include analytics, advertising pixels, or tracking cookies.
The Privacy Policy is linked in the main navigation and footer.
