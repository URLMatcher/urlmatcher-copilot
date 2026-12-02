# URLMatcher for Microsoft Copilot

Audit technical SEO, check page titles and headings, find broken links and internal link opportunities, analyze Google Search Console performance, and review redirects and site migrations.

**Copilot status: awaiting a live tenant test.** The Microsoft 365 package builds locally. End-user sign-in and a project lookup in Copilot Studio have not yet been verified. URLMatcher is not listed in the public Microsoft catalog.

[Setup for Microsoft Copilot](#setup) · [URLMatcher guide](https://urlmatcher.com/features/microsoft-copilot)

## Questions to try

| Task | Prompt |
| --- | --- |
| Review on-page issues | Which pages have a missing title or H1 in my latest crawl? Show their URLs. |
| Fix broken links | Which URLs returned a 404, and which pages link to them? |
| Improve internal links | Find a page with few inlinks and show a relevant source passage where I could add a link. |
| Investigate search performance | Compare this page’s clicks, impressions and average position over the last two complete months. |
| Check a migration | Show the affected URLs and redirect findings from my saved migration check. |

Crawl questions use a completed URLMatcher crawl. For search performance, connect the site's Google Search Console property in URLMatcher. A new crawl or link analysis may use your account allowances.

## Setup

### Connect a Copilot Studio agent

1. In the agent, open **Tools → Add a tool → New tool → Model Context Protocol**.
2. Set the name to **URLMatcher** and the URL to `https://api.urlmatcher.com/functions/v1/mcp`. Use the description “Audit technical SEO, check page titles and headings, find broken links and internal link opportunities, analyze Google Search Console performance, and review redirects and site migrations.”
3. Select **OAuth 2.0 → Dynamic discovery**. Create a connection with **end-user credentials** and complete URLMatcher consent. Verify the signed-in account in the test pane. The remote server advertises its tools at runtime, including operations that can start work or change saved decisions.
4. Ask “Which projects do I own?” and then “Which pages returned a 404 in my latest completed crawl?” Check the project and run dates against the URLMatcher app. If the Microsoft host omits the required PKCE challenge, use the Microsoft 365 route below with PKCE enabled.

For environments using Power Apps custom connectors, import [apiDefinition.swagger.json](apiDefinition.swagger.json). It declares the Streamable HTTP operation and the provider's OAuth endpoints. Configure the OAuth client for the exact callback shown by your environment. The imported definition alone does not provision an OAuth client.

[Microsoft's Copilot Studio setup guide](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent)

### Build a Microsoft 365 package

Register a confidential URLMatcher OAuth client with the redirect URI shown by Teams Developer Portal (Microsoft documents `https://teams.microsoft.com/api/platform/v1.0/oAuthRedirect`). Create its OAuth connection in **Developer Portal → Tools → OAuth client registration**. Enable **PKCE**. Use **openid offline_access** for sign-in and refresh. Obtain the authorization and token URLs from [URLMatcher's OAuth discovery document](https://api.urlmatcher.com/auth/v1/.well-known/oauth-authorization-server) and use the token endpoint for refresh. Store the client secret in the registration. Copy its **registration ID** into this build command, run from the repository root.

```sh
python3 package_microsoft.py --oauth-registration-id YOUR_REGISTRATION_ID
```

Upload `dist/urlmatcher-microsoft.zip` using your organization's supported app upload process. The package uses the assigned OAuth registration and lists the selected crawl, linking, redirect, search performance and migration tools in [mcptools.json](mcptools.json). Each tool sends its request to the same URLMatcher endpoint. Account permissions continue to apply on the server.

[Microsoft OAuth registration](https://learn.microsoft.com/microsoft-365/copilot/connectors/set-up-custom-federated-connectors) · [Remote MCP package specification](https://learn.microsoft.com/en-us/plugins/configure-plugin-mcp-servers)

### Directory publication

Microsoft reviews public submissions through its verified publisher program. To assemble the certification variant, pass `--certification-vault https://YOUR-VAULT.vault.azure.net/` instead of the OAuth registration option. It includes the public instructions and a Key Vault reference. Supply the publisher registration and test account through Microsoft's private process.

The current certification preview documents a PKCE limitation. URLMatcher requires PKCE. Confirm a supported certification flow with Microsoft before submitting. A successful tenant installation and a public listing are separate milestones.

Before distribution, test sign-in, token refresh, one owned project, and denial for a project owned by a second test account. Test a completed crawl, an internal link analysis, a Search Console comparison and a saved migration check in the target agent. New analyses may consume credits.

[Microsoft certification requirements](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-certification) · [URLMatcher support](https://urlmatcher.com/contact)

[URLMatcher](https://urlmatcher.com/) · [Open your projects](https://app.urlmatcher.com) · [Support](https://urlmatcher.com/contact) · [Privacy](https://urlmatcher.com/privacy) · [Terms](https://urlmatcher.com/terms)
