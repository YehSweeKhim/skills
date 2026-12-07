# Photos → slide sequence

`scores.json` gives, per photo: `sharpness` (0–1), `exposure` (0–1; 1 = well spread, nothing crushed or blown), `brightness`, and `duplicate_of` (a near-identical earlier photo).

## Rules
- **Shortlist:** sharpness ≥ 0.5 and exposure ≥ 0.5; for each duplicate group, keep the stronger of the pair.
- **View:** symlink the shortlist into `analysis/shortlist/` (HEIC converted to JPEG with `sips -s format jpeg`), then view it as contact sheets:
  `ffmpeg -pattern_type glob -i 'analysis/shortlist/*.jpg' -vf "scale=240:240:force_original_aspect_ratio=decrease,pad=240:240:(ow-iw)/2:(oh-ih)/2,tile=4x4" analysis/shortlist-%02d.png`
- **Choose in slide order:**
  - **cover:** the most scroll-stopping image, readable at thumbnail size, with calm space for a headline when the post is text-led;
  - **middle:** variety in subject and scale, colour flowing from slide to slide, a story order when there is one;
  - **last:** the payoff or the most save-worthy image.
- **Count:** the slide count in `context.md`, or the reference's count.

## `selection.json`
```json
{
  "slides": [
    { "slide": 1, "photo": "media/IMG_0412.jpg", "role": "cover",
      "reason": "strongest subject, clean sky for headline; sharpness 0.91",
      "text_area": "top third" }
  ]
}
```

**Done when** every slide has a photo, a role, a reason, and (for text-led posts) a `text_area` where the image is calm enough for text.
