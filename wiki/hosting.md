# Hosting and domain

Where the site runs and who holds the domain. Related: [deploy.md](deploy.md), [business.md](business.md).

## Hosting
- WordPress on **Kinsta**. The child theme is deployed over SFTP (see [deploy.md](deploy.md)).
- `SITE_URL` in `.env` reaches the Kinsta site: the 2026-12-11 deploy test file was served from it.

## Domain: roofing-bloomingtonil.com (owner, 2026-12-11)
Source: Verisign RDAP, https://rdap.verisign.com/com/v1/domain/roofing-bloomingtonil.com, and public DNS, read 2026-12-11.
- **Bought by the owner at Namecheap** on 2026-12-11. **Expires:** 2027-12-11. Owner to turn on auto-renew.
- Status "client transfer prohibited" (the normal transfer lock).
- **Nameservers:** dns1/dns2.registrar-servers.com (Namecheap's default DNS). Points at 192.64.119.181, Namecheap's default; **not yet at Kinsta**. Pointing it at Kinsta happens at the ship step: records set at Namecheap, then the domain made primary in MyKinsta with HTTPS forced.
- Hyphenated, like roofing-harrisburgpa.com.

## The other spelling: roofingbloomingtonil.com (not ours)
- Registered 2026-05-20 at Namecheap by someone else (owner did not hold it; bought the hyphenated name instead). Points at 199.34.228.68. Never link to it or use it.
- Why WordPress said "taken": WordPress.com's domain search reports any registered domain as taken. Kinsta does not sell domains; adding one in MyKinsta only tells Kinsta to serve it.
