# FollowSifter

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PyScript](https://img.shields.io/badge/PyScript-7C3AED?style=flat-square)
![Open Source](https://img.shields.io/badge/Open_Source-22C55E?style=flat-square)
![Status](https://img.shields.io/badge/Status-In_Development-F59E0B?style=flat-square)
![Privacy](https://img.shields.io/badge/Privacy-Client_Side-0EA5E9?style=flat-square)

**Find out who doesn't follow you back on Instagram.**

A free, open-source Instagram following analyzer built with Python and PyScript. No Instagram login required.

---

## 🔎 Overview

FollowSifter compares your Instagram followers and following lists to identify accounts that don't follow you back.

Simply export your Instagram data, launch the application locally, and drag and drop your files directly into your browser.

## ✨ Features

- Drag-and-drop file loading
- No Instagram login or credentials required
- Client-side data processing
- Linear-time comparison algorithm
- Instagram profile links
- Free and open source

## 🚀 Getting Started

### Prerequisites

- Python installed on your computer
- A modern web browser
- An internet connection to load the PyScript runtime
- Instagram followers and following data exported in JSON format

### Installation

**1. Clone or download the repository.**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Export your Instagram data.**

Download your *Followers and Following* information from Instagram. Select **All time** as the date range and **JSON** as the format.

[Instagram's official export instructions](https://help.instagram.com/181231772500920/)

**3. Start the local server.**

Open a terminal in the project directory and run:

Windows:

```bash
py -m http.server 8000 --bind 127.0.0.1
```

macOS or Linux:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

**4. Launch FollowSifter.**

Open the following address in your browser:

[http://127.0.0.1:8000/](http://127.0.0.1:8000/)

**5. Drag and drop your files.**

- Drop `followers_1.json` into the Followers field.
- Drop `following.json` into the Following field.

The application automatically processes your data and displays the results once both files have been loaded.

### 🎬 Video Walkthrough

![Work In Progress](https://img.shields.io/badge/Video_Tutorial-Work_in_Progress-F59E0B?style=flat-square)

*The installation and usage walkthrough is currently in production. Coming soon!*

---

## ⚙️ How It Works

1. **Listen** — Event listeners detect files dropped into either input field.
2. **Read** — Asynchronously reads and parses the exported Instagram JSON files.
3. **Compare** — Uses Python dictionary lookups to identify non-mutual follows.
4. **Display** — Shows matching usernames and their Instagram profile links.

The comparison algorithm runs in linear time, **O(n + m)**, where *n* and *m* represent the sizes of your following and followers lists.

## 🔒 Privacy

Your Instagram data is processed directly within your browser using PyScript.

- No Instagram credentials required.
- No personal data uploaded to a backend.
- No database storing your Instagram information.
- No need to place personal JSON files inside the repository.

## 📌 Important Notes

- Results may include deactivated or renamed accounts due to outdated information in Instagram's exports.
- Results reflect your exported data, not your live Instagram following activity.
- The current implementation supports one followers file and one following file.
- Never commit your personal Instagram JSON files to a public repository.

---

**Built with Python, PyScript, and a little curiosity.**