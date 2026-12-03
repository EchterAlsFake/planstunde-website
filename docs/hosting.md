# Hosting Planstunde

The public website is served from **planstunde.echteralsfake.me**. The build renders plain HTML and local assets. Jinja and uv run only at build time.

## Where the pieces live

| Project | Responsibility |
| --- | --- |
| Planstunde website | Product pages, localized legal notices, static build and public hosting overview |
| Planstunde app | Client code, school data access and release packages |
| Server | Porn Fetch application services, including APIs, checkout and licensing |
| API_Docs | Technical project documentation |
| pornfetch-infrastructure | Host configuration, ingress, DNS, access and deployment procedures |

Privex forwards the TLS connection at Layer 4 from Sweden through WireGuard to the Acer in Germany. Caddy on the Acer terminates HTTPS. The website shares its hostname with diagnostics, a health check and signed desktop update feeds; each has its own route.

Build with `uv run --locked python build.py`. Publish the contents of `dist/` as one release and point the static document root at it. Verify the German and English pages, legal links, assets, `robots.txt` and `sitemap.xml` as well as the existing health, diagnostics and update endpoints. The infrastructure repository holds the serving configuration and pinned website revision.
