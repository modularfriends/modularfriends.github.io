# MODULAR FRIENDS website workflow

Preserve current repository content and other Work sessions' changes. Use current main and a compare-and-swap branch update.

Every website change must include its mobile presentation. A desktop-only implementation or screenshot is not completion. Before reporting a change as verified:

- Inspect the affected public page at 320, 375, 390 and 430 CSS pixels, and check a tablet width (768) and desktop (1280).
- Use /tests/responsive.html for real, same-origin iframe viewports when the browser has no resize API. The preview changes the actual embedded page viewport; do not substitute a narrow screenshot of a desktop page or alter production DOM through the console.
- Check horizontal overflow, readable text, original image proportions, consistent spacing and touch targets. Confirm menu opening, every primary destination being available, closing on selection, and ability to open the menu again after navigation.
- Keep available learning products above the activity archive at all widths. Preserve verified historical information, original media, existing URLs and calendar subscription handling.
- Record what was actually checked. If a mobile check is blocked, state the limitation and do not label it verified. Do not send newsletters or modify social schedules as part of layout work.

The responsive QA page is an unlisted, noindex development helper, not a visitor-facing product or menu item.
