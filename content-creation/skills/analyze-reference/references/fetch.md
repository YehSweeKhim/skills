# Fetching references

- **TikTok video, and most video sites:**
  `yt-dlp --write-info-json -o "refs/%(id)s.%(ext)s" "<url>"`
  The info JSON carries the post caption, hashtags, and sound name.
- **When TikTok refuses**, try in order: update yt-dlp (`brew upgrade yt-dlp` on Mac, `winget upgrade yt-dlp.yt-dlp` on Windows); then add `--cookies-from-browser chrome`; then `--impersonate chrome` (needs `pip install curl_cffi`).
- **TikTok photo carousel:** try `yt-dlp` first. If it returns no images, try `gallery-dl "<url>"` (`pip install gallery-dl`) and check its output folder. If both fail, ask the user for screenshots of every slide plus the caption text.
- **Local files:** copy them into `refs/` unchanged.
- **Other web pages:** read the page; ask for screenshots when the visuals are what matters.
