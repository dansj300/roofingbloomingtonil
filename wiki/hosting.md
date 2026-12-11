# Hosting and domain

Where the site runs and who holds the domain. Related: [deploy.md](deploy.md), [business.md](business.md).

## Hosting
- WordPress on **Kinsta**. The child theme is deployed over SFTP (see [deploy.md](deploy.md)).
- `SITE_URL` in `.env` reaches the Kinsta site: the 2026-12-11 deploy test file was served from it.

## Domain: roofingbloomingtonil.com (public registry lookup, 2026-12-11)
Source: Verisign RDAP, https://rdap.verisign.com/com/v1/domain/roofingbloomingtonil.com, and public DNS.
- **Registered:** 2026-05-20. **Expires:** 2027-05-20.
- **Registrar:** NameCheap, Inc. Status "client transfer prohibited" (the normal transfer lock).
- **Nameservers:** dns1/dns2.registrar-servers.com (Namecheap's default DNS).
- Points at 199.34.228.68, not at Kinsta. Plain http answers "409 Conflict".
- Owner name is hidden by privacy, as usual. **Open question:** is it in the owner's Namecheap account? The sister domains were bought through WordPress.com, and this one predates the project by about six months.

## Why WordPress said "taken" (2026-12-11)
- WordPress.com's domain search reports any registered domain as taken, including one the owner already holds elsewhere.
- Kinsta does not sell domains. Adding a domain in MyKinsta tells Kinsta to serve it; it does not buy or register it.

## Owner check
Log in at namecheap.com → Domain List. If roofingbloomingtonil.com is listed, the owner holds it. If not, check every account and email used for domain purchases. If it is in none of them, someone else holds it, and the owner must choose another domain or try to buy this one.
