# YouTube Super Thanks Calculator

A 100% standalone, no-backend HTML application that deeply scans any YouTube video and accurately tabulates all Super Thanks donations from the comments section natively in your browser.

## Features

*   **Zero Backend Required**: Runs entirely from a single `youtube_donations.html` file. 
*   **InnerTube API Hijacking**: Bypasses the limitations of standard HTML scraping by directly interfacing with YouTube's hidden InnerTube API (`/youtubei/v1/next`) via `POST` requests.
*   **Deep Tree Pagination**: Forces YouTube to serve "Newest First" comments (bypassing the default "Top Comments" trap that hides 80% of Super Thanks) and recursively scans every nested JSON continuation array.
*   **Reply Thread Resolution**: Safely identifies Super Thanks granted on comment replies, ignoring YouTube's dummy "Tap the comment to view replies" placeholder to perfectly map the donation to the real user.
*   **Live Global Currency Conversion**: Parses 15+ international currencies (including EUR, GBP, JPY, AUD, MYR, PHP, SGD) using Regex and automatically converts them to up-to-the-minute USD valuations via the Open Exchange Rates API.
*   **Modern UI**: Built with HTML/Vanilla CSS featuring a responsive, 60fps dark-mode glassmorphism aesthetic.

## 🚀 How to Use

1. **Open the App**: Simply double-click `youtube_donations.html` to open it in any modern web browser.
2. **Unlock the Proxy**: Because browsers block background YouTube data fetches due to CORS security policies, this app uses a secure `cors-anywhere` bridge. Click the **"1. Unlock Proxy"** button once per session and click the "Request temporary access" button on the window that opens.
3. **Analyze**: Paste any YouTube Video URL into the search bar and click **"2. Analyze"**.
4. **View Results**: The app will recursively pull down every single Super Thanks chip hidden in the video's comment history, chart them in a scrollable list, and display the final accurate USD sum natively in the browser!

## 🛠️ Technical Architecture

This application perfectly replicates the behavior of dedicated Python API scrapers (like `youtube_comment_downloader`) entirely within client-side JavaScript. 

It accomplishes this by proxying the initial video fetch to bootstrap the `INNERTUBE_API_KEY` and session context tokens, then rapidly firing iterative `POST` requests to grab the raw JSON payloads. It utilizes a custom recursive `searchDictAll` object traversal algorithm to deeply search 500kb JSON chunks for `pdgCommentChipRenderer` price nodes and cleanly maps them back to their `commentEntityPayload` Authors.

## Files
*   `youtube_donations.html`: The core standalone calculator application.
*   `analyze_comments.py` / `parse_superthanks.py`: Reference Python scripts used during development for validation testing against raw `.json` comment dumps.
