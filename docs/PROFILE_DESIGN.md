# Profile design

The profile implements the approved Precision Core / Editorial Futures / Signal Architecture hybrid.

The hero retains the original graphite sculpture, copper and champagne lighting, condensed display name and editorial slogan. Body copy uses GitHub's native type and wraps for accessibility. Three project visuals combine real portfolio screenshots with illustrative workflow summaries. Each actual source/demo/documentation link is separate HTML or Markdown.

Theme and width selection uses picture/source. Desktop and mobile artwork are separate compositions; mobile layouts are selected at 700 viewport pixels. The light theme has an ivory/bronze composition; its desktop hero intentionally preserves the dark photography panel. No scripts, remote fonts or external widget APIs are required to view the profile. Artwork is static so the first frame is complete.

SVG text is outlined; all artwork has an accessible alternative in README.md. Essential explanations also remain native text. The browser controls the body layout and theme.

Generators:
- scripts/build-assets.py (Python 3, fontTools; font sources listed in the file)
- scripts/build-readme.py (Python 3 standard library)
- art-source/ contains optimized source JPEGs. No private resume or phone number is included.

The older assets are preserved for historical revisions. Image treatments and text layout differ from a standalone website because GitHub strips page styling. The approved concept's long screenshot is not used as the README itself.
