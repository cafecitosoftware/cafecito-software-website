# Cafecito Software - Hugo Template

A starter Hugo website template for Cafecito Software, developed inside a VS Code Dev Container.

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
