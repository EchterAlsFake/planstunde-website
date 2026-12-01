# Hosting Planstunde

The planned public address is **planstunde.echteralsfake.me**. The first implementation builds a local design preview. The server will eventually serve the generated static pages directly. Jinja and uv are build tools.

## Where the pieces live

| Project | Responsibility |
| --- | --- |
| Planstunde website | Product pages, localized legal notices, preview build and public hosting overview |
| Planstunde app | Client code, school data access and release packages |
| Server | Porn Fetch application services, including APIs, checkout and licensing |
| API_Docs | Technical project documentation |
| pornfetch-infrastructure | Host configuration, ingress, DNS, access and deployment procedures |

The preferred public route is **Privex → WireGuard → Acer Caddy**. Privex is the public network edge and forwards the site’s traffic to the Acer, where Caddy would terminate HTTPS and serve the generated directory. The Pixel continues to host Porn Fetch services. The [Caddy static file server documentation](https://caddyserver.com/docs/caddyfile/directives/file_server) covers the origin’s serving role.

## Before launch

1. Confirm the route and TLS forwarding settings after the infrastructure changes. Make the live configuration and rollout changes through the infrastructure repository.
2. Confirm the imprint details and review both versions of the legal pages. Document the hosting and mail providers, processing locations, recipients, whether and where logs are kept, and the actual retention periods. Update the privacy notice and resolve the remaining draft wording against those facts.
3. Review any future downloads and their signing or checksum information before adding links. Verify a download on each platform you plan to list.
4. Remove the preview’s search-indexing directive when the approved site is ready. Test HTTPS, both languages, the legal links, response headers, network requests and transport across the public edge.

Runtime credentials belong in the infrastructure credential store. The website preview builds with only its public source and its locked build dependencies.
