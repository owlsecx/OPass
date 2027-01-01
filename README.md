<h1 align="center">🦉 OPass</h1>

<p align="center"><b>Owl KeyForge Password Generator</b><br/>
Secure passwords · passphrases · PINs · pronounceable · patterns · strength scoring · bulk · history · export</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000" alt="Platform Linux"/>
  <img src="https://img.shields.io/badge/Category-OUtility-0a0a0a?style=flat-square&labelColor=b30000" alt="Category OUtility"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0--only-0a0a0a?style=flat-square&labelColor=b30000" alt="License GPL-3.0-only"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000" alt="Python 3.8+"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000" alt="OwlSec Toolkit"/>
  <img src="https://img.shields.io/badge/Version-2.0.0-0a0a0a?style=flat-square&labelColor=b30000" alt="Version 2.0.0"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OPass/releases/tag/v2.0.0"><b>⬇️ Download v2.0.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED USE ONLY.** Generate credentials only for accounts and systems
> you own or are permitted to manage.

## 📌 Overview

> 🔓 Fully open source (GNU GPL-3.0) · standard library only — no dependencies.

OPass is a **cryptographically secure** password toolkit built on Python's
`secrets` CSPRNG. It generates **passwords** with custom charsets and guaranteed
category coverage, diceware-style **passphrases** from a built-in word list,
numeric **PINs**, and large **bulk batches** exported to CSV. Every result is
scored for **entropy-based strength**, with pattern penalties for repeats,
sequences and known-bad passwords. It keeps a **session history**, remembers
your **defaults**, and can copy a single result to the **clipboard**. Runs as an
interactive menu or a non-interactive CLI.

## 💭 Why I built this

Password quality is only as good as the randomness behind it, and most quick
generators lean on `random` instead of a CSPRNG, skip charset-coverage
guarantees, or give you no honest strength estimate. I wanted one offline tool
that uses `secrets` properly, guarantees at least one character from each enabled
class, scores entropy with real pattern penalties, and still does the everyday
things — passphrases, PINs, bulk export — without pulling in a single dependency.

## ✨ Features

- **Passwords** — custom length and L/U/D/S charset, easy-read and hex modes
- **Passphrases** — diceware-style from a built-in word list, custom separator
- **PINs** — secure numeric PINs (4–32 digits)
- **Pronounceable** — easy-to-say passwords from alternating syllables (CSPRNG)
- **Pattern templates** — generate from a template (`A`/`a` letters, `#`/`d` digit, `!`/`s` symbol, `c`/`v` consonant/vowel, `x`/`X` hex)
- **Bulk** generation → CSV with per-password strength columns
- **Strength scoring** — entropy bits + penalties, visual bar, advice
- **Session history** (view / export / copy) and persistent **settings**
- Optional **clipboard** copy (xclip / xsel / wl-copy)
- Interactive menu TUI and a non-interactive CLI

## ⚙️ Requirements

- **OS:** Linux (Debian / Owl OS / Ubuntu / Kali / Arch)
- **Python:** 3.8+
- **Dependencies:** Python standard library only (no external pip packages required)

## 📥 Install

```bash
git clone https://github.com/owlsecx/OPass.git
cd OPass
pip install .        # stdlib only, no dependencies
# or: python3 -m opass
```

## 🚀 Usage

```bash
OPass                           # interactive menu
OPass --gen -n 5 -l 20          # 5 passwords, length 20
OPass --gen --no-symbols -l 24  # exclude symbols
OPass --passphrase -w 5         # a 5-word passphrase
OPass --pin -l 8                # an 8-digit PIN
OPass --pronounce -n 3          # 3 pronounceable passwords
OPass --pattern 'Aaaa####!'     # build from a template
OPass --check 'Tr0ub4dour&3'    # score a password
```

## 🗂️ Project layout

A Python package (`opass/`): `colours`, `clipboard`, `banner_help`, `ui`,
`config` (settings + session history), `core` (charsets & generators),
`scoring`, `output_helpers`, `modules` (interactive modes), `menu`,
`signal_handler`, `cli` and `entry_point`.

## 🤝 Feedback and security

Report suspected vulnerabilities privately to **team@owlsec.org**. See the [security policy](https://github.com/owlsecx/owl-os/blob/main/SECURITY.md).

For non-security bugs and suggestions, [open an issue](https://github.com/owlsecx/OPass/issues).

See [TRUST.md](https://github.com/owlsecx/owl-os/blob/main/TRUST.md) for release verification and licensing information.

## 📦 Part of OwlSec Toolkit

This tool is part of the [OwlSec collection](https://github.com/owlsecx/owl-os#tools) of 313 open-source tools. [Owl OS 1.0 Security Core](https://owlsec.org) includes 275+ original tools and 100+ industry-standard tools.

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC — [GNU General Public License v3.0 only](LICENSE) (SPDX: `GPL-3.0-only`).
