# Navigation repair: limitation and mitigation

**Observed screenshot:** The source homepage displays two buttons that appear not to respond.

**Inspected source:** Both existing anchors have valid relative links (`notation_editor.html` and `translation_lab.html`). The previous QA checks verified link presence, but did not click through a real deployed site. We cannot confirm whether the missing response reflects a 404, incomplete upload, browser issue, or another deployment configuration from this screenshot alone.

**Fix:** Buttons use same-document hash destinations `#notation-editor-inline` and `#translator-inline`. Each destination includes its own independent `iframe srcdoc` containing the complete corresponding HTML and the required JavaScript inlined, eliminating the dependencies on separate deployed pages. Original standalone assets and URLs are retained as secondary links. This preserves all other site features.

The homepage is now larger because it embeds two complete source pages. A future cleanup can switch the fallback to a shared source bundle after the deployment source has been verified.
