<p align="center">
  <img src="assets/logo.png" alt="AKZ Team logo" width="180">
</p>

<h1 align="center">Aozora Kenzu</h1>

<p align="center"><strong>Portable Windows developer tools — zero-install, zero WebView2.</strong></p>

<p align="center">
  <a href="https://botsec.dev"><img src="https://badges.botsec.dev/badge/botsec.dev-0D1117?style=flat-square&logo=googlechrome&logoColor=white" alt="Website"></a>
  <a href="https://github.com/aozora-kenzu?tab=followers"><img src="https://badges.botsec.dev/github/followers/aozora-kenzu?style=flat-square&label=Followers" alt="Followers"></a>
  <a href="https://github.com/aozora-kenzu"><img src="https://badges.botsec.dev/badge/Kolaka%2C%20Indonesia-0D1117?style=flat-square&logo=googlemaps&logoColor=white" alt="Location"></a>
</p>

I'm Aozora Kenzu (**AKZ Team**). I build small, fast desktop utilities for Windows developers: runtime and package managers, local dev stacks, MCP/tunnel tooling, and file utilities. Most apps ship as a single portable `.exe` — download, run, done. No installer, no admin rights, no leftover clutter.

## Featured projects

| Project | What it does |
| --- | --- |
| [UniDevUI-Portable](https://github.com/aozora-kenzu/UniDevUI-Portable) | Portable developer runtime & multi-ecosystem package manager (Winget, Scoop, Chocolatey) with User PATH management — .NET 10 + Avalonia, zero WebView2 |
| [EnvStackUI_v2](https://github.com/aozora-kenzu/EnvStackUI_v2) | 100% portable local dev stack: Apache, Nginx, PHP, MariaDB, PostgreSQL, Redis, Mailpit — auto vhosts, local SSL, wildcard DNS |
| [MCPilotUI](https://github.com/aozora-kenzu/MCPilotUI) | Portable manager for a local MCP server with Cloudflare Tunnel + self-hosted frp tunnel (4 modes incl. fallback hot standby) |
| [DomaiNation](https://github.com/aozora-kenzu/DomaiNation) | Centralized Cloudflare multi-account manager: DNS, SSL/TLS, WAF, redirects & Zero Trust tunnels |
| [ZedCopy](https://github.com/aozora-kenzu/ZedCopy) | Multi-threaded Robocopy GUI (/MT:1–128), safe recursive delete & native internet speed test |
| [Terminal-Beautifier](https://github.com/aozora-kenzu/Terminal-Beautifier) | 1-click Windows terminal beautifier: Starship presets, IoskeleyMono Nerd Font, eza, Clink & portable backup/restore |

More tools: [WideGit](https://github.com/aozora-kenzu/WideGit) · [QuickFind](https://github.com/aozora-kenzu/QuickFind) · [IP-Threats-Collections](https://github.com/aozora-kenzu/IP-Threats-Collections) · [Free-IPDB](https://github.com/aozora-kenzu/Free-IPDB) · [All repositories](https://github.com/aozora-kenzu?tab=repositories)

## How I build

- **Portable first** — single-file executables, settings stored next to the app, nothing written to the registry unless the feature is the registry (PATH manager)
- **Native UI, no WebView2** — Avalonia UI on .NET 10, frameless custom headers, in-app toasts instead of native dialogs
- **One font everywhere** — IoskeleyMono for UI and code, GitHub Dark palette with a zed.dev-inspired layout
- **Safe by default** — exact-match scanning, quarantine + backups before deletes, checksum-verified downloads

## Stack

![C#](https://badges.botsec.dev/badge/C%23-239120?style=flat-square&logo=csharp&logoColor=white)
![.NET 10](https://badges.botsec.dev/badge/.NET-10-512BD4?style=flat-square&logo=dotnet&logoColor=white)
![Avalonia](https://badges.botsec.dev/badge/Avalonia-12-8B5CF6?style=flat-square&logo=avaloniaui&logoColor=white)
![Rust](https://badges.botsec.dev/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Go](https://badges.botsec.dev/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white)
![TypeScript](https://badges.botsec.dev/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![PHP](https://badges.botsec.dev/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white)
![Node.js](https://badges.botsec.dev/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![Windows](https://badges.botsec.dev/badge/Windows-10%20%2F%2011-0078D6?style=flat-square)
