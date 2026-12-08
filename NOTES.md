# Notes
- Fixed experience parsing to use the lowest year value.
- Fixed city normalization and duplicate detection to ignore case.
- Added search() with city and job-title filters.
- Added fresher-only filtering, enabled by default.
- Sorted results by posted_on, newest first.
- Added Flask GET /jobs endpoint.
- Added city and q query parameters.
- API returns matching jobs as JSON.
- Used Flask for the HTTP server.
